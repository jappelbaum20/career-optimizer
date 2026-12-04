# Career Optimizer — Job Search & Applications

A skill and plugin for ChatGPT and Claude. Find jobs, track the companies and roles you like, and tailor CVs and cover letters using your own templates. Start with a private Notion page or a career file you keep locally. You can try it in chat before choosing.

[Download v3.2.1](https://github.com/jappelbaum20/career-optimizer/releases/tag/v3.2.1) · [Setup guide](docs/START-HERE.md)

## Install

| Where you use it | What to install |
|---|---|
| ChatGPT Skills or Claude Skills | Download `career-optimizer-skill-3.2.1.zip` from the release and upload it in your app’s Skills settings. |
| ChatGPT with plugin ZIP import | Download `Career-Optimizer-3.2.1.zip` and use the plugin import flow. |
| Claude plugin (chat or Cowork) | Download `career-optimizer-claude-3.2.1.plugin` and upload it under Customize → Plugins where custom uploads are available. |
| Claude Code plugin | Run `/plugin marketplace add jappelbaum20/career-optimizer`, then `/plugin install career-optimizer@career-optimizer`. |
| Claude Code standalone skill | Extract the skill ZIP into your personal or project skills directory so it contains `career-optimizer/SKILL.md`. |
| Codex repository marketplace | Run `codex plugin marketplace add jappelbaum20/career-optimizer --ref v3.2.1` and install Career Optimizer from that source. |

Use the named download links in the release notes. GitHub’s automatic source archives contain the whole development repository. Host controls and permissions vary by account. [Installation details and official guides](docs/COMPATIBILITY.md)

## Start here

> Set up Career Optimizer one step at a time. Help me choose where to save my profile, then find a first role to review.

- **Tell your story.** Type or use voice input where available. Start with one project, what you personally did and what changed. A CV is optional. You can pause and resume.
- **Set search boundaries.** Name target or excluded countries, industries and companies. Record where you can work remotely, whether you would relocate, and which preferences are flexible.
- **Review the company and the job independently.** Say “Watch this company, pass on this role.” Its next suitable opening can still appear. You can correct either choice later.
- **Bring your own documents.** Share past CVs and letters to supply career facts, show how you write, or choose a layout. You can upload a CV template, a letter template, both, or neither. Save separate fonts, colors, layouts and wording preferences for each. For example, “Use my blue CV template and my plain black letter. Make only today’s CV headings green.”
- **Tailor an application.** Pick a posting and ask for a CV and cover letter together. Both draw from the same confirmed experience and disclosure choices. You decide when to apply.
- **Choose a rhythm.** Try a scan, then choose off, daily, weekdays, weekly or another supported schedule. The skill gives you the completed search prompt and verifies a task when your host can run it.

See the [intake walkthrough](docs/INTAKE-WALKTHROUGH.md) for the questions, sample paths and decisions behind them.

## Where your information goes

Notion users connect their own account and select a private destination. File users can work in an authorized durable folder, or download the updated `career-hq.json` and supply it next time. Opening a local record in a hosted assistant shares its contents with that host. Automatic searches need live sources and a scheduler that can access the selected record at run time. A hosted task that cannot read your file falls back to a manual prompt.

The skill contains instructions and a blank template. Installing it creates no personal records or schedules. Your profile and applications stay in your chosen destination through upgrades. [Release notes](CHANGELOG.md) · [Validation record](docs/VALIDATION.md)
