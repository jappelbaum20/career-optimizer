# Host compatibility

Career Optimizer 3.1.0 ships the same workflow in two packages. Both include onboarding, local and Notion storage instructions, job feedback, scheduling prompts and application writing guidance. Choose the package for your install surface.

| Surface | Package and installation |
|---|---|
| ChatGPT Skills | Upload `career-optimizer-skill-3.1.0.zip` from **Plugins → Skills → Add → Upload from your computer**. Skill uploads depend on workspace settings. [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Claude Skills | Upload `career-optimizer-skill-3.1.0.zip` from **Customize → Skills → + → Create skill → Upload a skill** and enable it. The workspace needs Skills and code execution/file creation enabled. [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Claude Code | Extract the skill ZIP into the project's `.claude/skills/` directory. Its entrypoint will be `.claude/skills/career-optimizer/SKILL.md`. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| ChatGPT/Codex plugin | Use `Career-Optimizer-3.1.0.zip` on a surface that accepts a plugin ZIP. In Codex, the repository marketplace remains available. The plugin has a root `plugin.json` and the skill in `skills/career-optimizer/`. [Plugin format](https://developers.openai.com/plugins/build/plugins) |

## Tools and persistence

For Notion, connect the recipient's account in the host and check access to the intended career page. A connected Notion workspace in one host needs a separate connection in the other. For a local record, use a filesystem-enabled host with a durable user-selected file. In hosted chat, download the updated record and supply the latest copy to resume.

Live discovery uses the host's web tools. Unattended searches also need a scheduler and access to the approved search criteria at run time. A hosted task typically cannot read a file on the recipient's computer. The skill checks capabilities where the task will run and reports the scheduler's actual status. [ChatGPT automations](https://learn.chatgpt.com/docs/automations)

Users can dictate where voice or dictation is available, or type their answers. Document export and rendering depend on the available file tools. The workflow uses the model selected in the host.

The packaging checks inspect archive layout, references and source parity. Live acceptance procedures and their execution status are recorded in the [validation guide](VALIDATION.md).
