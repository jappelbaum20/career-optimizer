# Host compatibility

Career Optimizer 3.2.1 ships the same workflow as a portable skill ZIP, an OpenAI plugin ZIP and a Claude plugin file. All three include onboarding, local and Notion storage instructions, job feedback, scheduling prompts and application writing guidance. Choose the package for your install surface.

| Surface | Package and installation |
|---|---|
| ChatGPT Skills | Upload `career-optimizer-skill-3.2.1.zip` from **Plugins → Skills → Add → Upload from your computer**. Skill uploads depend on workspace settings. [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Claude Skills | Upload `career-optimizer-skill-3.2.1.zip` from **Customize → Skills → + → Create skill → Upload a skill** and enable it. The workspace needs Skills and code execution/file creation enabled. [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Claude plugin (chat or Cowork) | Upload `career-optimizer-claude-3.2.1.plugin` in Customize → Plugins where custom uploads are enabled. [Claude plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) |
| Claude Code plugin | Add the GitHub marketplace with `/plugin marketplace add jappelbaum20/career-optimizer`, then run `/plugin install career-optimizer@career-optimizer`. |
| Claude Code standalone skill | Extract the skill ZIP into the project's `.claude/skills/` directory. Its entrypoint will be `.claude/skills/career-optimizer/SKILL.md`. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| ChatGPT/Codex plugin | Use `Career-Optimizer-3.2.1.zip` on a surface that accepts a plugin ZIP. In Codex, the repository marketplace remains available. The plugin has a root `plugin.json` and the skill in `skills/career-optimizer/`. [Plugin format](https://developers.openai.com/plugins/build/plugins) |

## Tools and persistence

For Notion, connect the recipient's account in the host and check access to the intended career page. A connected Notion workspace in one host needs a separate connection in the other. For a local record, use a filesystem-enabled host with a durable user-selected file. In hosted chat, download the updated record and supply the latest copy to resume.

Live discovery uses the host's web tools. Unattended searches also need a scheduler and access to the approved search criteria at run time. A hosted task typically cannot read a file on the recipient's computer. The skill checks capabilities where the task will run and reports the scheduler's actual status. [ChatGPT automations](https://learn.chatgpt.com/docs/automations)

Users can dictate where the host offers voice input or type their answers. The workflow uses the model selected in the host.

## CV and letter files

The plugin and skill archives contain the same document workflow. Add past CVs or letters in the chat where you want to work on them. To reuse two templates, identify the CV master and letter master separately. Where file editing is available, a DOCX master lets the assistant reuse paragraph styles, fonts and colors. Installed fonts, page settings and the host’s rendering tools can affect line breaks and pagination. A PDF or scan can guide visual choices. Recreating its layout requires an editable master or a newly laid-out document.

The career record can store the wording and design choices you approve and point to your own templates. A new chat or host needs access to those original files to apply the templates again. The [setup guide](START-HERE.md) explains the intake and storage choices.

The packaging checks inspect archive layout, references and source parity. Live acceptance procedures and their execution status are recorded in the [validation guide](VALIDATION.md).

## Package evidence for 3.2.1

The visible plugin title is **Career Optimizer — Job Search & Applications**. The stable skill name and plugin identifier are `career-optimizer`. The 184-character skill description fits Claude’s published custom-skill limit of 200 characters. The folder name matches the YAML name, and the skill ZIP opens directly to that folder. ChatGPT exposes skill upload under its Skills tab. [Anthropic skill authoring](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [OpenAI skill uploads](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

The OpenAI plugin ZIP has a root `plugin.json`. The Claude plugin is a ZIP-format archive with a `.plugin` extension and a root `.claude-plugin/plugin.json`. Both place the identical skill under `skills/career-optimizer/`. Each marketplace points to the same canonical plugin directory in the repository. [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) · [OpenAI plugin uploads](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Anthropic manifest](https://code.claude.com/docs/en/plugins/manifest-reference) · [Anthropic Cowork packager instructions](https://github.com/anthropics/knowledge-work-plugins/blob/main/cowork-plugin-management/skills/create-cowork-plugin/SKILL.md)

Two public implementations provided independent layout comparisons. Expo’s experimental plugin places both vendor manifests beside one skills tree in a repository subdirectory. Superpowers publishes separate Claude and Codex marketplaces and uses a shared skills tree at its plugin root. Career Optimizer follows Expo’s subdirectory layout. The comparisons concern file structure. The product-specific upload guidance comes from each vendor. [Expo plugin tree](https://github.com/expo/skills/tree/1223b9b2e3e2081f6728369472601990515d9c58/plugins/expo-experiments) · [Superpowers repository](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7)
