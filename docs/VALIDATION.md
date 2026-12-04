# Career Optimizer validation

## 3.2.1 · December 4, 2026

The v3.2.0 standalone skill description was 403 characters. The revised 184-character description fits Anthropic’s published custom-skill limit. The package builder now rejects a 201-character description even if the skill and both plugin manifests agree. A second regression check rejects a missing native Claude manifest.

| Tested artifact | Method and observed result |
|---|---|
| Portable skill ZIP | Extracted the distribution ZIP and ran the Agent Skills reference CLI against its single `career-optimizer/` folder. It reported a valid skill. [Reference implementation tested](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) |
| Claude plugin | Claude Code 2.1.336 strictly validated the marketplace and the extracted plugin manifest. Installed the extracted package from a local marketplace into a fresh CLI profile. Its inventory showed **Career Optimizer — Job Search & Applications**, version 3.2.1, and one skill named `career-optimizer`. |
| OpenAI plugin ZIP | Validated the root manifest against the Agent Plugins schema. Installed the extracted package through a local marketplace in an isolated Codex CLI 0.172.0-alpha.2 profile. The CLI reported version 3.2.1 installed and enabled. |
| Archives | Rebuilt all three archives in separate directories, compared each skill member with the source files, and verified the checksum list. All nine negative fixtures were rejected. |

The CLI tests covered discovery and installation. Hosted uploads in ChatGPT, Claude chat and Cowork, account-specific scanning and public directory submission were outside the test. The Claude validator checks public catalog eligibility separately. Its catalog report flags a missing license and listing icon. Direct installation succeeded. [Vendor documentation and public implementation comparisons](COMPATIBILITY.md)

## 3.2.0 · December 4, 2026

**Intake review.** A separate agent traced five fictional entry points against the skill instructions. They covered a quick shortlist without documents, a full spoken intake, a returning user with a paused schedule, an urgent letter with no save, and a CV layout accompanied by an old letter used for tone. The review led to explicit quick paths for a CV-only user or an exploratory search, optional work/study/volunteering examples, and an immediately usable starting layout when no template is supplied. The questions, decision rules and remaining usability questions are in the [intake walkthrough](INTAKE-WALKTHROUGH.md). These are instruction walkthroughs. They do not measure how long setup takes real users.

**Documents and preferences.** A reviewer used four fictional Word source files: a past CV, a past letter, a completed CV master and a letter template. They inspected the examples for facts and voice, recorded separate CV and letter defaults and versioned template references in a local Career HQ, and filled copies for two fictional applications.

| Executed check | Result |
|---|---|
| Editable masters | Reopened six generated DOCX files (two paired versions for one application and a pair for the next application). Inspected a CV table and header, a token spanning multiple formatted runs, and repeated fields including a footer. Verified the hashes of all four original files after generation. |
| Evidence and voice | CVs used a verb-led, confirmed achievement. Letters used a complete first-person sentence and tied the evidence to the current role. Checks covered prior addressees, unsupported metrics and qualifications, remaining tokens and private document properties. |
| One-off and standing preferences | Applied a rust accent and Liberation Serif to one CV. Reloaded the saved local HQ in a fresh process for the second application. It reused the original navy and DejaVu Sans CV design. Letter preferences remained separate. |
| Layout | Rendered all six documents with LibreOffice and inspected the pages. An initial preview exposed a theme-linked title divider that retained its old color. After repair, the reviewer checked the dividers, fonts, text bounds and page count. |
| Packages | Validated the manifest, skill links and separate blank CV/letter settings. Seven negative fixtures were rejected. Built both archives twice, compared the results and checked the release files against SHA-256 digests. |

The fixtures exercised actual file editing, rendering and local save/reload. They did not exercise recipient-account imports, live Notion writes, a microphone, or unattended scheduling. Document editing and font availability depend on the host. The setup guide explains when an editable original must be reattached.

## 3.1.0 · December 4, 2026

Four reviewers examined intake and storage, search and scheduling, application writing, and packaging. A separate reviewer exercised the workflow with fictional recipient data. The scenarios below distinguish checks that touched actual files or public sources from simulated host operations.

| Area | Exercise and result |
|---|---|
| Local intake and resume | Copied the blank JSON, wrote a fictional profile and confirmed experience, reopened revision 1 in a fresh process, and recovered the last completed step. Revision 2 retained an unrecognized field and stable IDs. A hosted-file simulation generated a parseable revision 3 while preserving the input copy. |
| Company and role feedback | Marked a company Interested and posting TW-101 Pass. The employer stayed watched. A second opening, TW-118, remained eligible with no inherited role rating. Both application statuses and fit assessments survived the update. |
| CV and letter | Wrote and read back two separate text drafts for TW-118. Both referenced the same approved experience and opportunity. A review found a CV-style sentence fragment in the letter. The writing checklist now explicitly checks for complete sentences and a connection to the posting. |
| Live posting and evidence | A reviewer opened Aktos’s Product Implementation Specialist posting on its public ATS. The posting asked for multi-month implementation ownership and basic SQL and Excel. The fictional candidate had supported a four-month CRM migration, written a guide and trained six colleagues. The CV bullet used those facts. The letter connected them to onboarding. Ownership, SQL and Excel remained unconfirmed. The reviewer identified the CV as required and the letter as an optional practice draft. [Posting checked](https://job-boards.greenhouse.io/applytoaktos/jobs/5687849004) |
| Schedule prompt | Filled a first-Monday, 08:15 Europe/London prompt for a browser session with a local-file user. Review uncovered that the old template could skip an expressly requested manual scan while recurrence was off. The revised manual prompt contained no task ID or unfilled placeholders. A simulated manual run preserved the saved schedule state and recurring cutoff. |
| Existing Notion HQ | A synthetic schema-upgrade fixture retained renamed status and fit fields, Interview status, original notes, and page, database and data-source IDs. New feedback could be stored in the page body. The onboarding guide also maps the first two legacy setup steps by meaning. |
| Packaging | Validated the plugin manifest, skill metadata, local template, reference containment and marketplace target. Six deliberately invalid packages were rejected. The two ZIPs were read back against canonical source and compared across clean builds. |

Live recipient installation in ChatGPT and Claude, device microphone transcription, private Notion permissions, unattended scheduler delivery, and rendered PDF or DOCX layout still depend on the recipient environment. The review used typed synthetic transcripts, a public posting and local draft files. No personal workspace or live schedule was needed.

### Recipient checks

1. Install the matching asset in a fresh chat. Choose a private Notion parent or your local file and share one experience. Check the saved record, reopen it and ask where you left off.
2. Enter one hard constraint and one flexible preference. Run a scan, rate the employer and the job independently, then ask which preference will apply to another opening.
3. Select a card and request a tailored CV and cover letter. Check both against your original and inspect the actual exported files if requested.
4. If you want recurring searches, review the completed prompt, verify the actual task and its first unattended digest, then try changing or pausing it. A web-only local-file session should offer a manual run with the latest file.

---

## Historical validation record — 3.0.0

Date: 2026-10-14.

## Completed development checks

- Official skill-creator quick validator: passed with UTF-8 mode. The first Windows run used the system code page and failed decoding typographic punctuation; rerunning with `PYTHONUTF8=1` passed. No validator rules were weakened.
- Portable plugin manifest: validated against the published Agent Plugins 1.0.0 JSON schema.
- Local checks: YAML/frontmatter, version consistency, reference paths, marketplace target, instruction-only file allowlist and common secret/local-path patterns.
- Validator rejection checks: malformed manifest, missing linked reference and private local path all rejected.
- GPT-6.1 Sol development evaluation: six fictional scenarios produced responses/action plans after reading the candidate. New-user intake, schedule change with timeout, job deduplication/partial coverage, interrupted Notion setup, urgent letter with embedded malicious instructions, and an unrelated non-trigger question were exercised. [Raw simulation evidence](behavior-check.md).
- Evaluation found no blocking defect in those simulations. Its scheduler-timeout clarification was implemented and two targeted recovery simulations passed on the revised candidate: update timeout with successful readback, and initial creation with unavailable lookup. Fit vocabulary was aligned to the shared Notion schema.
- Release ZIP: deterministic construction, archive integrity and byte-for-byte comparison against all ten runtime files passed. The release includes its SHA-256 checksum.
- Hosted CI was not activated: the GitHub connection lacks the workflow scope required to publish Actions files. Local automated validation passed; `docs/validate-workflow.yml.example` is supplied for an owner to place at `.github/workflows/validate.yml` using a suitably authorized connection.

## What these checks do not prove

The evaluator used development context and fictional tool outcomes, not a fresh recipient account or live tool execution. This is not independent acceptance, automatic routing measurement, a benchmark against v2, or proof of performance across future models.

Live ChatGPT ZIP import, Notion creation/permissions, unattended job scans, scheduler execution/notification delivery and document rendering were not tested. No author's personal Notion records or schedules were changed during development. GitHub source publication and release-asset integrity are checked separately at release.

## Recipient acceptance

1. Install the release ZIP in a supported account and select Career Optimizer in a fresh chat.
2. Complete the first intake steps without a CV; verify a private HQ and actual returned resource links.
3. Save and read back one real authorized Experience record; resume the chat without restarting setup.
4. Run a manual search with the recipient's constraints. Verify sources, deduplication and unknown handling.
5. If requested, create a daily or weekly task and inspect its active state/next run. Review the first unattended result.
6. Change/pause the actual task and verify it. Keep the Notion data through plugin updates.

Never treat the existence of this checklist as evidence those recipient checks have passed.
