"""Validate this instruction-only plugin and build its reproducible OpenAI plugin, Claude plugin and skill packages.

Development dependencies: PyYAML, jsonschema. Not run by plugin recipients.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import tempfile
import zipfile
import shutil
import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "career-optimizer"


def validate(root):
    errors = []
    manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8-sig"))
    schema = json.loads((ROOT / "tests" / "plugin.schema.json").read_text(encoding="utf-8-sig"))
    errors.extend(str(e.message) for e in Draft202012Validator(schema).iter_errors(manifest))
    if manifest.get("name") != "career-optimizer":
        errors.append("Unexpected plugin identity")
    interface = manifest.get("extensions", {}).get("com.openai", {}).get("interface", {})
    for key in ("displayName", "shortDescription", "developerName", "category"):
        if not isinstance(interface.get(key), str) or not interface[key].strip():
            errors.append(f"Missing interface field: {key}")
    skill = root / "skills" / "career-optimizer" / "SKILL.md"
    content = skill.read_text(encoding="utf-8")
    front = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", content, re.S)
    if not front:
        errors.append("Missing skill frontmatter")
    else:
        meta = yaml.safe_load(front.group(1))
        if meta.get("name") != skill.parent.name:
            errors.append("Invalid skill name")
        description = meta.get("description")
        if not isinstance(description, str) or not 1 <= len(description.strip()) <= 200:
            errors.append("Invalid skill description")
        if meta.get("metadata", {}).get("version") != manifest.get("version"):
            errors.append("Version mismatch")
    ui = yaml.safe_load((skill.parent / "agents" / "openai.yaml").read_text(encoding="utf-8"))
    claude = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    for key in ("name", "version", "description"):
        if claude.get(key) != manifest.get(key):
            errors.append(f"Plugin manifests disagree on {key}")
    title = interface.get("displayName")
    if claude.get("displayName") != title or ui["interface"].get("display_name") != title or f"\n# {title}\n" not in content:
        errors.append("Display titles differ across hosts")
    if front and meta.get("description") != manifest.get("description"):
        errors.append("Skill and plugin descriptions differ")
    if "$career-optimizer" not in ui["interface"]["default_prompt"]:
        errors.append("Default prompt does not invoke skill")
    if not 25 <= len(ui["interface"]["short_description"]) <= 64:
        errors.append("Skill short description length invalid")
    for path in root.rglob("*"):
        if path.is_symlink():
            errors.append(f"Symlink not allowed: {path.name}")
        if not path.is_file():
            continue
        if path.suffix not in (".md", ".txt", ".json", ".yaml"):
            errors.append(f"Unexpected runtime file: {path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        # Generic schema/template field placeholders are intentional; user data is not.
        if re.search(r"[A-Z]:[\\/]Users[\\/]|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{25,}|-----BEGIN .*PRIVATE KEY", text):
            errors.append(f"Possible private data: {path.name}")
        if path.suffix == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as error:
                errors.append(f"Invalid JSON in {path.name}: {error}")
        if path.suffix == ".md":
            for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
                if re.match(r"(?:https?://|#|mailto:)", link):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                if not target.is_relative_to(skill.parent.resolve()) or not target.is_file():
                    errors.append(f"Broken or escaping reference: {path.name}: {link}")
    template = json.loads((skill.parent / "assets/career-hq.json").read_text(encoding="utf-8"))
    if not isinstance(template, dict):
        errors.append("Local HQ template must be an object")
    else:
        for key in ("setup", "profile", "schedule"):
            if not isinstance(template.get(key), dict):
                errors.append(f"Local HQ template requires an object for {key}")
        if isinstance(template.get("profile"), dict):
            preferences = template["profile"].get("writing_preferences")
            empty_document_preferences = {"design": {}, "wording": {}, "template_key": None}
            for kind in ("cv", "letter"):
                if not isinstance(preferences, dict) or preferences.get(kind) != empty_document_preferences:
                    errors.append(f"Local HQ template requires blank {kind} design, wording and template choice")
        for key in ("experience", "opportunities", "activities", "documents", "runs"):
            if template.get(key) != []:
                errors.append(f"Local HQ template requires an empty {key} collection")
        if template.get("schema_version") != 2 or template.get("revision") != 0:
            errors.append("Local HQ template requires schema version 2 and an initial revision of zero")
        if isinstance(template.get("schedule"), dict) and template["schedule"].get("state") != "off":
            errors.append("Local HQ template must start with scheduling off")
    if errors:
        raise ValueError("\n".join(errors))
    return manifest


def negative_tests():
    def populate_template_choice(candidate):
        path = candidate / "skills/career-optimizer/assets/career-hq.json"
        template = json.loads(path.read_text(encoding="utf-8"))
        template["profile"]["writing_preferences"]["letter"]["template_key"] = "example-letter"
        path.write_text(json.dumps(template), encoding="utf-8")

    def oversize_description(candidate):
        description = "a" * 201
        for path in (candidate / "plugin.json", candidate / ".claude-plugin/plugin.json"):
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["description"] = description
            path.write_text(json.dumps(manifest), encoding="utf-8")
        skill = candidate / "skills/career-optimizer/SKILL.md"
        skill.write_text(re.sub(r"^description: .*$", "description: " + description,
                                skill.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")

    mutations = [
        lambda p: (p / "plugin.json").write_text('{"name":"INVALID"}', encoding="utf-8"),
        lambda p: (p / "skills/career-optimizer/references/onboarding.md").unlink(),
        lambda p: (p / "skills/career-optimizer/private.txt").write_text("C:/Users/Test/secret", encoding="utf-8"),
        lambda p: (p / "skills/career-optimizer/references/onboarding.md").write_text(
            "[Outside skill](../../../plugin.json)", encoding="utf-8"
        ),
        lambda p: (p / "skills/career-optimizer/assets/career-hq.json").write_text("{", encoding="utf-8"),
        lambda p: (p / "skills/career-optimizer/assets/career-hq.json").write_text("{}", encoding="utf-8"),
        populate_template_choice,
        lambda p: (p / ".claude-plugin/plugin.json").unlink(),
        oversize_description,
    ]
    for i, mutate in enumerate(mutations):
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp) / "plugin"
            shutil.copytree(PLUGIN, candidate)
            mutate(candidate)
            try:
                validate(candidate)
            except (ValueError, KeyError, FileNotFoundError):
                continue
            raise AssertionError(f"Invalid fixture {i} was accepted")
    print("Negative checks passed: malformed manifest, missing reference, private local path, cross-package link, invalid JSON, incomplete local template, preselected document template, missing Claude manifest, oversized description")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--negative-tests", action="store_true")
    args = parser.parse_args()
    manifest = validate(PLUGIN)
    marketplace = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
    entry = marketplace["plugins"][0]
    assert (ROOT / entry["source"]["path"]).resolve() == PLUGIN.resolve()
    assert entry["name"] == manifest["name"]
    claude_market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    claude_entry = claude_market["plugins"][0]
    assert (ROOT / claude_entry["source"]).resolve() == PLUGIN.resolve()
    assert claude_market["name"] == marketplace["name"]
    assert claude_entry["name"] == manifest["name"] and claude_entry["description"] == manifest["description"]
    print("PASS: manifest schema, skill YAML, local links, runtime allowlist, marketplace path")
    if args.negative_tests:
        negative_tests()
    if not args.output:
        return
    args.output.mkdir(parents=True, exist_ok=True)
    version = manifest["version"]
    skill = PLUGIN / "skills" / manifest["name"]
    # Both packages read the same canonical skill directory.
    with tempfile.TemporaryDirectory(dir=args.output) as staging:
        staged = Path(staging)
        plugin_zip = staged / f"Career-Optimizer-{version}.zip"
        skill_zip = staged / f"career-optimizer-skill-{version}.zip"
        skill_files = sorted(p for p in skill.rglob("*") if p.is_file())
        claude_plugin = staged / f"career-optimizer-claude-{version}.plugin"
        write_archive(plugin_zip, [PLUGIN / "plugin.json", *skill_files], PLUGIN, "plugin.json")
        write_archive(claude_plugin, [PLUGIN / ".claude-plugin/plugin.json", *skill_files], PLUGIN, ".claude-plugin/plugin.json")
        write_archive(skill_zip, skill_files, skill.parent, f"{skill.name}/SKILL.md")
        guide = staged / "Career-Optimizer-Start-Here.md"
        shutil.copyfile(ROOT / "docs" / "START-HERE.md", guide)
        assets = (plugin_zip, claude_plugin, skill_zip, guide)
        checksums = staged / "SHA256SUMS.txt"
        checksums.write_text("".join(
            f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n"
            for path in assets
        ), encoding="utf-8")
        for path in (*assets, checksums):
            path.replace(args.output / path.name)
    print((args.output / "SHA256SUMS.txt").read_text(encoding="utf-8").rstrip())


def write_archive(dest, files, archive_root, entrypoint):
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            info = zipfile.ZipInfo(path.relative_to(archive_root).as_posix(), (2026, 10, 14, 0, 0, 0))
            info.create_system = 3  # Use Unix metadata on every build host.
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(dest) as archive:
        assert archive.testzip() is None
        assert entrypoint in archive.namelist()
        assert len(archive.namelist()) == len(files)
        for path in files:
            assert archive.read(path.relative_to(archive_root).as_posix()) == path.read_bytes()


if __name__ == "__main__":
    main()
