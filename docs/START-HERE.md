# Set up Career Optimizer for ChatGPT or Claude

## Install in your app

Use the download links on the [v3.2.1 release](https://github.com/jappelbaum20/career-optimizer/releases/tag/v3.2.1). Choose one route.

| App | Steps |
|---|---|
| ChatGPT Skills | Download `career-optimizer-skill-3.2.1.zip`. Under Plugins → Skills, choose Add → Upload from your computer, select the ZIP, and enable the skill. |
| Claude Skills | Download the same skill ZIP. Enable code execution and file creation if your account requires it. Under Customize → Skills, choose + → Create skill → Upload a skill, select the ZIP and enable it. |
| ChatGPT plugin import | Download `Career-Optimizer-3.2.1.zip`. In Plugins, use the plugin ZIP import action where available. Enable Career Optimizer and select it in a new chat. |
| Claude plugin (chat or Cowork) | Upload `career-optimizer-claude-3.2.1.plugin` in Customize → Plugins where custom uploads are enabled. [Claude plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) |
| Claude Code plugin | Add the GitHub marketplace with `/plugin marketplace add jappelbaum20/career-optimizer`, then run `/plugin install career-optimizer@career-optimizer`. |
| Claude Code standalone skill | Extract the skill ZIP under `~/.claude/skills/` for personal use or `.claude/skills/` in the intended project. Invoke `/career-optimizer` in a session with skill access. |
| Codex | Use the repository marketplace command in the [README](https://github.com/jappelbaum20/career-optimizer/blob/v3.2.1/README.md) and install from that source. |

Custom uploads and interface labels depend on your account and workspace. Upload through the app’s skill or plugin settings. Attaching a ZIP to a message only shares the file with that conversation. [Compatibility and official guides](https://github.com/jappelbaum20/career-optimizer/blob/v3.2.1/docs/COMPATIBILITY.md)

After installation, start a new chat and ask **“Use Career Optimizer to tailor my CV and a cover letter for this posting.”** Select the skill or plugin explicitly if your host offers a picker. Its identifier is `career-optimizer`.

## Choose where to save

Start with **“Set up Career Optimizer one step at a time.”**

- **Notion.** Connect your own Notion account through your app and choose a private parent page, or supply your existing Career HQ link. The assistant creates or maps Profile, Experience, Opportunities and Activities. It verifies the links and reuses existing entries. Existing v3.0 users can bring the same HQ.
- **Local file.** Choose a private folder if your assistant can read and write there. In web chat, keep the updated `career-hq.json` download and supply the newest copy when you return, including if you switch assistants. A download is yours to save. The assistant can verify files it can read but cannot confirm that a browser download reached your device.
- **Decide later.** Start in chat with a single task. You can save chosen details when you are ready.

A user writing a letter today can say **“Draft the letter now and finish setup later.”** Sharing a CV or a file with a hosted assistant makes that information available to the host. Keep details you wish to keep private out of what you upload or dictate.

## Build your profile

Type, dictate, or use voice mode if your app offers it. For example, tell the story of one project and let the assistant extract the employer, dates, your contribution and what changed. Check names and figures before they enter your record. You can skip questions, correct facts, or ask **“Where did we leave off?”**

The assistant asks which roles, seniority levels, countries and industries interest you, what you would rule out, and where you are open to alternatives. Where you live, your eligibility to work remotely, and willingness to relocate are separate choices. Name companies to watch, companies to avoid, or say you would like to discover unfamiliar employers.

## Use past documents and your own templates

At the background and writing steps, you can share older CVs or cover letters. Say what each one is for. A past CV can help establish dates and achievements. A letter can show a voice you like or a phrase you want to avoid. The assistant checks uncertain facts and summarizes the preferences you want it to remember.

If you want it to fill your layout, supply an editable CV, a letter template, or both. An ordinary, already-filled document can serve as a template. Point out any section to keep fixed. If you supply a PDF or scan and the host cannot safely edit the layout, it can use it as a visual reference, give you text by section, or work from an editable original you supply.

> “Use this old CV for dates. Keep the CV template’s two-column layout and navy headings. Use my second letter as a voice sample. For letters, I prefer short paragraphs and a direct opening. Save those defaults.”

For the next application, give the posting and ask the assistant to fill copies of your selected templates. You can say **“Make this letter’s headings green just this once”** or **“Use a different font for all my letters from now on.”** It applies the change at the scope you name. It checks the resulting files when the host supports editing and rendering.

Your Career HQ records the agreed preferences, template versions and file references. Keep the originals at an accessible private location. In a fresh web chat you may need to attach the editable template again, even when the assistant can read the saved preferences. You can skip every upload and still request drafts.

For a step-by-step explanation with quick, full, returning and urgent examples, see the [intake walkthrough](https://github.com/jappelbaum20/career-optimizer/blob/v3.2.1/docs/INTAKE-WALKTHROUGH.md).

## Review the first scan

Each card links to a posting and separates the evidence for role fit from your opinion. Reply in your own words. For example:

> Card 1 — I like the company. Watch it, but pass on this vacancy because it requires frequent travel. Card 2 — interested in both. Tailor my CV and a letter for card 2.

The first decision applies to the employer and that specific opening independently. To make travel a general constraint, say so. The second decision can lead to drafts using confirmed experience. Tell the assistant when you actually submit an application.

## Choose a schedule

> Give me up to five matches every Monday at 09:00 Europe/Zurich. Include follow-ups that are due. Notify me about new matches or actions. Show me the prompt.

Choose your own days, time, timezone and notification preferences, or leave regular searches off. The assistant tests a scan, fills in the task prompt, and reports activation only after the scheduler confirms it. An unattended runner needs the skill, current job sources and access to the saved profile. A web task generally cannot open a file on your device. You can run the filled prompt manually with your latest file. You may choose a reminder if that suits you.

Upgrading from v3.0 with an existing task? Say **“Update my existing digest to use the new cards and keep my schedule.”** The assistant checks and updates that task in place.

To change or pause it, say **“Make the digest weekdays at 08:00”** or **“Pause my searches.”** Check the task status and its first unattended result in the host that owns the schedule.

## Resume or recover

| Situation | What to do |
|---|---|
| New chat or different assistant | Enable the skill and share the current HQ link or latest saved file. Ask for your last step and next action. |
| Notion setup stopped partway | Supply the same HQ link. The assistant checks the existing records and reports pending writes. |
| Two copies of the local file | Supply the latest revision. If both changed, keep both until the assistant reconciles changes with you. |
| Employer or job preference changed | Identify the company, card or posting and say what changed. You can ask which preferences are being used. |
| A scheduled task has uncertain status | Inspect the existing task in the host before retrying creation. |
