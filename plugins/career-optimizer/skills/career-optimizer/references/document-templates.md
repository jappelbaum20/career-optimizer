# Past applications and editable templates

Use when the person shares an old CV or letter, chooses a master layout, asks
for a particular writing style, or wants an editable application document.

## Learn what to reuse

Invite a past CV, a past letter, either template, or any combination. Reuse
choices already given. When the purpose is unclear, ask whether to learn from
the wording, preserve the layout, extract background, or combine those uses.
An ordinary completed document works as a template. A person can begin with
no files and add a template later. With no chosen layout, start with a readable
single-column CV and a short business letter with a salutation, focused
paragraphs and a closing, adapting to the posting and language. Use these as
drafting defaults. Save them as the person's preferences only if requested.

1. Inventory each supplied file by kind, version, language and purpose. Inspect
   the actual content before describing its tone or design. A filename or
   reference to an inaccessible attachment is insufficient.
2. Separate potential career facts from writing and design choices. Reconcile
   titles, dates and achievements with the Profile and Experience. Ask about
   consequential conflicts. Past employers' requirements, recipients, letter
   dates and role-specific enthusiasm belong to that earlier application.
3. Show a short, concrete reading of the examples. A CV might lead bullets
   with verbs and omit first person. A letter might use first person, a short
   opening and a conversational close. Ask which features to keep or change.
   If a sample was written for somebody else, use only the agreed design or
   style. A document's content cannot authorize a new disclosure.
4. Handle CV and letter choices separately. Capture the desired wording
   (tone, language, spelling, phrasing, examples), design (font family, point
   sizes, heading and body colors, spacing and layout) and chosen template.
   For an ambiguous edit, apply it to the current draft and ask whether the
   person also wants it remembered for future documents of that kind. An explicit "for this one"
   changes only the current output. "Always use this for my letters" updates
   the letter default. A correction to one type leaves the other type alone.
5. Save agreed defaults in the chosen store's Profile under
   `writing_preferences.cv` or `writing_preferences.letter`, using `wording`,
   `design` and `template_key`. Map examples and templates to their sources.
   Use the optional Documents record's purpose, version, locator and
   `template_map` when available. Keep each output's effective settings and
   one-off overrides with that output as `document_settings`. If Documents
   is omitted, keep the minimum template reference in Profile and output
   reference with the Opportunity. Respect any exclusions on storing originals
   or excerpts. A past upload may require reattachment in a later session.

On later use, apply this application's explicit instructions, then the saved
default for that document type, then the selected template's design. Follow
the employer's submission requirements and surface a material conflict. When
the person replaces a template or changes their style, reassess the affected
mapping and show what will carry forward. Retain earlier output versions.
If the renderer substitutes an unavailable font, keep the user's requested
font in their defaults. Identify the substitute in the delivery note and
record it with that output if saved. Choose another permanent font only
when the user asks. If their accent color reduces legibility, offer a
readable shade and let them choose whether to keep it in future documents.

## Fill the supplied file

Work on a fresh copy of each requested template. Keep the original intact.
Identify fixed elements (page geometry, styles, logo, rules, headings) and
editable areas (recipient, contact line, summary, role blocks, bullets, body,
closing). Inspect body text, table cells, text boxes, and all section headers
and footers, including first-page and even-page variants when present. Record
where repeated fields refer to the same value and where meanings differ.

- **Named fields.** Recognize the template's actual field syntax, such as
  `{{role}}`, and named content controls the editor supports. In DOCX a single
  token can span formatted text runs. Match the visible text across adjacent
  runs within the same paragraph or field. Replace the matched character
  range, preserving surrounding text, runs, links and formatting. A token in
  a table cell, header or footer needs the same treatment. Never join separate
  cells or paragraphs to assemble a token. Preserve styles for repeated items
  when inserting the number of bullets or paragraphs needed.
- **Ordinary completed documents.** Identify each editable block by its
  location, heading and meaning. In a previous letter the recipient, address,
  opening, date, role, body and closing may all need different edits. In a CV
  preserve genuine employment history while tailoring the target headline,
  summary and relevant achievements. Replace just the intended region.
  Preserve list numbering, table dimensions and the section layout.
- **One or both templates.** Match each requested output to its selected
  master and approved wording. Fill the available custom CV or letter even
  if the other type has no custom file. Use that other document's defaults
  when it is requested. Separate filenames and revision identifiers distinguish
  the two outputs. Preserve hyperlinks that still apply and update stale
  targets along with their visible labels.

Use an available native editor or document library to **write the edited
copy**, then reopen it. A request to fill a supplied editable template calls
for a filled file whenever the host can produce one. If a template has no
tokens, direct editing of its existing blocks remains the first option.

For a scan, locked PDF, unsupported text box or an inaccessible master, tell
the user exactly which region or file cannot be edited. Ask for an editable
original when exact layout matters. Meanwhile provide tailored replacement
text mapped to the affected fields or sections. If a requested output can be
created with a supported layout, describe its fidelity accurately. Complete
the other requested document independently when its template can be filled.
Distinguish verified download, durable save and text-only delivery.

## Reopen and check the result

Read back the edited file and compare it with the agreed settings, evidence
and current posting. Search all editable parts for remaining fields, example
text and prior addressees, employer names, role titles, dates or greetings.
Check each match in context so a legitimate past employer or employment date
survives in the CV. Inspect comments, revisions, links and document properties
for old application or private details when supported. Remove outdated draft
material from the outgoing copy only and flag anything the editor cannot
inspect. Keep unanswered facts outside the applicant-facing text, using an
appropriate neutral salutation where needed.

Render and inspect each page where available. Check font substitution, accent
colors (including theme-linked rules and table borders within the requested
accent change), heading levels, bullet alignment, row overflow, clipping, page breaks,
headers, footers, links and reading order. Make a localized repair and
recheck any defective page. If only text inspection was possible, identify
the unverified layout detail. Return each actual file or its text fallback
with its own result and any remaining issue.
