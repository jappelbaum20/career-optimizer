# Development checks

Install PyYAML and jsonschema into a disposable environment and run the packager from the repository root.

```sh
python scripts/validate_and_package.py --negative-tests --output dist
(cd dist && sha256sum -c SHA256SUMS.txt)
```

The bundled [Agent Plugins manifest schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) was retrieved on 2026-10-14. The validator checks the manifest, OpenAI-specific fields, skill frontmatter, versions, the marketplace path, runtime file types and common credential and private-path patterns. Markdown references must resolve inside the portable skill. The local Career HQ template must parse, contain the expected collections, start at its initial revision and have scheduling off. New profiles must have separate, empty CV and cover-letter preferences for design, wording and template choice.

Negative fixtures exercise malformed manifests, missing and out-of-package references, private local paths, invalid JSON, incomplete local records a preselected cover-letter template, a missing Claude manifest and a 201-character cross-host description. The build opens each ZIP, verifies integrity, checks its entrypoint and compares every member with the canonical source. Fixed metadata and sorted member names make all three archives reproducible. The build also copies the installation guide into the release directory and writes checksums for the three packages and the guide.

The [validation record](../docs/VALIDATION.md) covers behavioral scenarios and recipient acceptance.
