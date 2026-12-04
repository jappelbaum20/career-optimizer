# Job searches and scheduled follow-through

## Run a manual scan

Read the current Profile, its employer watchlist and avoid list, and relevant Opportunities from the selected [Notion HQ](notion-schema.md) or [local Career HQ](local-storage.md). Use the user's latest explicit preferences. If essentials are missing in an interactive scan, ask one focused question. In an unattended scan use the confirmed configuration and flag unknowns. An explicit “scan now” authorizes one interactive scan even when recurring searches are off, paused or pending. It requires no scheduled task or occurrence ID. Leave scheduler state and any unresolved activation receipt intact. A manual one-off can use facts from the conversation if the user has deferred storage.

1. Build a bounded search plan from target roles, countries, work arrangements, industries, and company preferences. Include watched employers' career pages and independent sources that can surface unfamiliar employers, within the agreed scope. By default screen up to 20 plausible postings and return up to five matches. Adapt these limits to the user.
2. Open current postings where accessible, preferring the employer's original. Record source, date checked, location/remote restrictions, explicit requirements and stated deadline. A snippet is unverified. A blocked page does not establish closure. Leave unstated pay, sponsorship, posting dates and eligibility unknown.
3. Apply explicit hard constraints, including employer exclusions, first. Separate unknowns from conflicts. Use Strong / Possible / Stretch / Excluded / Unknown for the evidence-based role fit. Within eligible results, prioritize the user's confirmed role preferences and watched companies. Include strong matches at unfamiliar employers. A watched company is worth checking for other openings even when a particular vacancy is a poor fit. Do not fill the shortlist with unsuitable roles from favorites.
4. Dedupe against Opportunities by employer + requisition ID, otherwise canonical URL preserving identity-bearing parameters, then company/title/location with review for uncertain matches. Omit a passed or explicitly declined posting, a role already in the application process, a concluded application, and a previously surfaced unchanged posting from new matches. Honor existing decline notes and statuses in imported trackers even when the new Role interest field is blank. A prior employer rejection says nothing about the person’s interest in other jobs there. Report material changes to tracked roles separately when relevant to an agreed follow-up. Check reposts for duplicates before surfacing them.
5. Within the agreed save scope, create new postings as Discovered, update source evidence/Last Checked/Availability, and retain a short posting summary. Preserve existing interest decisions, notes and application Status. Keep a mapping from displayed card IDs to stable Opportunity keys and digest date in the run receipt, including for manual scans if saved.
6. Return one card per reported posting using the format below, the most useful next action and any limits to source coverage. Zero matches is a valid result. If the user wants to explore an employer with no suitable vacancy, offer its careers link or a watchlist entry without creating a fictional opportunity.

### Cards and feedback

Show a short ID on each card so the user can respond by number or name. For unfamiliar employers include a sourced sentence about what the company does where available. Link the company source if it differs from the posting. Clearly separate role fit from the user's own interests.

> **1 · Employer — Role** · Location/remote eligibility · [posting link]
>
> **Company** — What they do. **Role fit** — Possible. One concrete match, one material gap or unknown. Deadline if stated.
>
> **Your take** — Company: Interested / Neutral / Avoid / Unsure · Role: Interested / Neutral / Pass / Unsure.

Show previously confirmed choices when present. Leave either axis unrated until the user answers. Invite one short reply per digest, for example “1 — I like the company, pass on the job. 2 — interested in both.” A reason is optional. Accept natural language, voice-transcribed replies, answers on just one axis, or no feedback. An unattended task delivers the digest without waiting for a reply.

When a reply arrives, resolve the card against its digest or posting link. If “2” could refer to several digests, ask which posting they mean. Record each explicit decision at the scope the user intended.

- **Company interest** belongs to the employer across openings. Interested adds or retains a watchlist preference. An explicit employer-wide Avoid excludes future openings until changed. Clarify scope if “pass” could mean either employer or role. An unfamiliar employer starts unrated. Keep a snapshot of the company choice on the reviewed Opportunity.
- **Role interest** belongs to this posting. Interested prioritizes it for follow-up. Pass suppresses this posting while keeping other jobs at the company eligible unless the employer is also excluded. Neither choice changes application Status. Neutral is an expressed middle ground, Unsure is expressed uncertainty, and no reply leaves the existing value alone.
- Save the explicit reason for each rated axis if provided, the date and the stable employer/Opportunity identity. A mixed reply updates both scopes independently. A later correction supersedes the targeted decision and retains dated history. Patch existing records, re-read and verify before reporting a save. On an uncertain write, reconcile by key before retrying. If only one update succeeded, identify precisely which is pending.
- When the person likes the work but wants to avoid the employer, retain both choices and honor the employer exclusion. If they say “find me similar work elsewhere,” ask which aspect matters if unclear, then use that confirmed role preference across other employers. A role-only Interested vote still applies just to that posting until the user broadens its scope.
- Re-read current preferences before the next scan. Explain a ranking change concretely when useful, e.g. “You liked this employer last week, and this new vacancy fits your preferred location.” Repeated feedback can justify asking whether the user wants less travel across all future recommendations. Apply that preference once confirmed. Never infer an exclusion from silence, a single role pass, or application outcomes. On request show, correct, or remove the active preference according to its scope.
- With no durable store, apply feedback within this conversation and return a compact handover the user can save. With a downloadable local HQ, return the updated file for the user to retain. Claim durable synchronization only after verifying a write to the chosen store. A scheduled task with read-only access can show proposed updates for the next interactive session.

## Configure recurring searches

A one-off scan does not authorize a recurring task. Offer Off, daily (every day or weekdays), weekly (which day), or another cadence the host supports. For a recurring search collect only missing details:

- Local time, IANA timezone and days. Use the host's timezone semantics across daylight-saving changes. Never infer a timezone from the job location.
- Search and digest scope, including the result limit, first-run lookback, and whether to include upcoming follow-ups.
- Notification preference, meaningful changes only or an every-run digest. Agree on a host-supported delivery destination and whether to invite feedback there or in the next chat.
- Selected HQ and permission to save results and run receipts there. An interactive session and an unattended task can have different access.

### Activate and verify

1. Discover the host's actual scheduler and its execution environment. Identify an existing search task by verified HQ locator and workflow purpose. Resolve ambiguous matches and update the matching task in place.
2. Run a manual scan with the agreed filters and show the cards. A recent equivalent scan can serve as the test. Verify source access and the selected store. For local storage, establish whether the scheduled runner can access that exact durable file with the requested permissions. A chat attachment, an expiring download, or a path on another computer is insufficient. Keep a private local HQ local unless the user explicitly asks to move it.
3. Fill [the task prompt](../assets/scheduled-job-search.txt) with the confirmed values, stable HQ locator, and host-supported skill invocation. Replace every placeholder, minimize personal information, and give the user the completed prompt or make it available alongside the schedule receipt. For a manual fallback select “one-off manual” mode, omit the scheduler task identity and occurrence entirely, and tell the user how to supply the latest HQ/export. Record any desired cadence as a preference only. Use a manual digest reference for feedback when saving, independent of recurring run keys and cutoffs. Do not embed a private CV or duplicate a profile in the prompt.
4. On the user's request, create or update the task with its real cadence and timezone. A suggestion waiting for activation is **proposed**. Read back task ID, state, timezone, next run when exposed and delivery destination. If an operation times out, look up the existing task by ID or HQ and purpose before retrying. If the outcome cannot be reconciled, leave it pending. Do not retry blind.
5. Save the task receipt in the selected HQ where authorized. If that write fails, report “task active, HQ receipt not saved,” retaining the task ID for recovery. Report how to view or pause the task and invite the user to check the first actual unattended result. Manual success does not verify unattended execution.

If scheduling, live search or unattended access to the selected HQ is unavailable, identify the missing capability and provide the filled prompt and cadence for manual use. For a new schedule that was never created, report **not scheduled**. If activation may have succeeded, keep **pending verification** until reconciled. Preserve the last verified state of any existing task and flag current uncertainty if lookup failed. Running the fallback prompt never creates, resumes, pauses, or repairs a task. If the user wants reminders instead, a reminder to run the scan manually is a different task and needs their agreement. A read-only digest is an option only with explicit acceptance and a readable latest Profile. Explain how cross-run deduplication, feedback saves and delivery history are limited.

## Each unattended run

- Re-read the selected HQ and current Profile including feedback. Respect paused/off state. Verify that the task matches this HQ. Report loss of required access distinctly from zero matches.
- Use a stable run key (task ID + scheduled occurrence/timezone). Check the ledger for running/completed runs and reconcile uncertain outcomes before retrying. Serialize writes, deferring when overlapping execution cannot be excluded. For read-only runs, disclose missing deduplication state.
- Search from the last fully completed cutoff with a small overlap to catch delayed postings, or use the agreed first-run lookback. Undated discoveries do not count as newly posted.
- Record coverage by source. On partial failure, keep verified matches, mark the run partial and retain the previous complete cutoff. Retry the failed coverage and dedupe next time.
- Deliver the same two-axis cards as a manual scan, with agreed upcoming actions. Log result keys and delivery state where writable. Mark Last Surfaced on confirmed delivery or record delivery as unconfirmed when preparing the host's final response without a receipt. Reconcile uncertain notifications before sending duplicates.
- Notify at the agreed cadence and threshold. If the user chose meaningful changes only, stay quiet on unchanged runs where supported. If the host emits a notification on every run, explain that behavior. Notify about actionable access failures. Never apply, contact recruiters, accept offers or send third-party outreach.

## Existing schedules after a skill upgrade

An existing host task may contain the older Notion-only prompt. When the user asks to use the new cards for an existing digest, fetch the actual task and preserve its identity, cadence, timezone, notification and delivery settings. Update its prompt from the current template with the verified destination and read back the task. An upgrade of installed files alone does not rewrite a host task. If it is paused, keep it paused unless the user asks to resume.

## Reminders, changes and stopping

Use actual Deadline, Next Action On and Due On dates. Ask for a missing due date only when necessary. Elapsed time can suggest a follow-up, never authorize one.

To pause, stop, change cadence or move timezone, locate and change the actual task, read it back, then update the HQ receipt. When scheduler access fails, give the manual control path and mark the request pending. Keep history. If the person accepts a job, ask whether they want the searches paused.
