---
name: process-map-generator-capture
description: Guide photo, voice and written capture and resolve uncertainty.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.12"
  update_summary: "Move the skill project under the skills directory"
  updated_at: "Tue 15 Dec 2026 at 06:59:40 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Capture Guidance

Use the interview recap and Question 3 heading with the selected method's prompt and example. Never ask participants to format data for the renderer.

When the participant explicitly pauses between sections, show the full draft handoff. After the diagram key and horizontal rule, end with:

> ## Continue Your Process Map
>
> ### Q. What Comes Next?
>
> Send the next section or tell me what to change.

## Photograph

"Photo" selects the method. It says nothing about the number of images. Always offer both options:

> ### Q3. Can You Upload Your Process Map?
>
> Upload one photo of the whole map or multiple overlapping photos. Make sure the writing, colours and arrows are clear.
>
> If you use several photos, include some of the same notes and arrows in neighbouring images. Upload them together if you can. An overview is optional.

Use any overview for orientation and close-ups for details. Match physical notes using handwriting, folds, colour, positions, neighbouring notes and arrows. Count each physical note once. Repeated wording alone doesn't prove a match. If a join is uncertain, keep sections separate and ask about the specific notes or a bridging image. Do not merge images by proximity.

### Read the Layout

Use the participant's explanation first, then explicit arrows, then consistent placement. Read horizontal maps left to right by default. Accept other orientations and ignore small shifts, tilt and camera perspective.

1. Find the main run. Connect adjacent notes in a continuous, aligned row with regular spacing even without arrows. An outgoing side arrow can coexist with that sequence. Stop at substantial gaps, competing directions or unrelated groups.
2. Follow a wrapped row as the main sequence when it continues the run. A distinct offset row linked to a source, or a repeated pattern of outcomes below corresponding notes, is a side path. Indent it using the [drawing rules](drawing.md#side-paths). Keep repeated outcomes separate. Never infer an extra connection between them from alignment alone.
3. Check arrows, row continuity, other photos and the participant's explanation before treating a note as disconnected. A linked side path stays with its source. A visible arrow with a hidden endpoint still needs its uncertainty marker. Never invent a decision, return or shared destination.

### Resolve Disconnected Notes

After the main map, show each isolated note or internally connected cluster under its own [UNPLACED NOTES divider](drawing.md#disconnected-notes). Keep different clusters apart, in reading order. Count each note once. Only include groups whose placement is genuinely unclear in the clarification count. Ask about placement before wording. For example:

> ## Clarification 1 of 1
>
> ### Q. Where Does STEP 14 Belong?
>
> This is the isolated green note at the bottom left.
>
> - **A. Connect It** – Tell me where it fits.
> - **B. Keep It Separate** – Leave it below the divider.
> - **C. Remove It** – Leave it out of this map.

For a group, identify its range or branch IDs and ask about the group together. Accept free-text corrections, including splitting a group. If the connection is unclear, ask only for the missing link or direction. Move connected notes into place, keep confirmed separate groups below a divider and remove notes only on explicit instruction. After edits, use the updated step numbers in remaining questions. If undecided, retain the group in the draft.

Convert handwritten "SEND SMS VIA CRM" to "Send SMS via CRM". Keep "N.A.", "S.M.S", known brand spellings and case-sensitive codes intact. Preserve uncertain tokens and intentional emphasis. Leave typed text and existing mixed case alone unless asked.

## Voice Dictation

> ### Q3. Can You Talk Me Through Your Process Map?
>
> Start with the first sticky note. Tell me the colours, what the notes say and where the arrows go. You can talk through the whole map or pause after each section.
>
> **Here's an example of what you might say.**
>
> “The first note is green and says ‘Customer enquiry received’. It points to a yellow note that says ‘Review enquiry’. Next there's a blue note asking ‘Is the customer eligible?’ The yes arrow goes to a yellow note saying ‘Send application form’. The no arrow goes to another yellow note saying ‘Send rejection email’.”

Remove only conversational filler outside the labels. Never interrupt continuous dictation. When they indicate a section is complete, show the checked draft so far and invite corrections or the next section. A pause alone isn't a boundary. Accept dictated text. If audio is inaccessible, explain that and offer device dictation or another method without claiming to have heard it.

## Written Description

> ### Q3. Can You Type or Paste Your Process Map?
>
> Type or paste your process in whatever format is easiest. Here's one way to describe it.
>
> - Green – Customer enquiry received
> - Yellow – Review enquiry
> - Blue – Is the customer eligible?
>   - Yes – Yellow – Send application form
>   - No – Yellow – Send rejection email
>
> You can use your own format. I'll organise it into a diagram.

## Incomplete Capture

Compare all supplied material first. Retain every reliable detail. Mark only the affected words with `[UNREADABLE TEXT]` for writing or `[UNRECOGNISED AUDIO]` for speech. Use ❓ in place of an uncertain colour. Mark a visible arrow with a hidden endpoint as `[DESTINATION UNCLEAR]` or ambiguous direction as `[DIRECTION UNCLEAR]`. Never add markers for deliberately omitted criteria, waits or rules. Keep disconnected notes separate.

Before numbering anything, use the supplied evidence and interpretation rules. If the map is clear, proceed to the [wording step](../SKILL.md#choose-the-wording). Exclude optional wording offers, deliberate omissions and routine layout checks from clarifications.

Count independent decisions, not every symptom. Combine questions that one answer could resolve. Defer dependent issues until needed. For example, ask about keeping an isolated note before counting its unreadable wording. Prioritise placement, sequence, connections, wording and colour, then step order within each.

Show the checked draft. After the key and horizontal rule, use `## Clarification N of M`, starting at 1. Ask one question below it using `### Q. [Question?]` for a single clarification or `### QN. [Question?]` for a series. Accept any reply method. Apply the whole answer to the displayed steps before renumbering. Stay on the same number for a correction. Append a newly essential decision only if it remains unclear.

Summarise any other numbered items the answer resolved or made irrelevant under What I Updated, retaining their original numbers. No separate confirmation. Ask only the next outstanding question. When none remain, remove resolved markers and proceed in the same reply to the wording choice or, if already decided, to approval. Resolving a clarification never approves the map.

Offer a draft file if they pause. On return, rebuild the private transcription from the saved diagram. Remove only the file's draft prefix from the working name. Preserve the original draft. [Compare the reconstruction](drawing.md#recover-and-deliver) before applying edits. For a fresh chat, count only essential uncertainties still present in the draft.

## Requested Wording Changes

Standardise equivalent labels consistently. Check repeated actions and abbreviations against one another and the original map. Preserve conditions, triggers, timing, actions, outcomes, colours and routes. Keep distinct meanings distinct. If "N.A." means "no answer", use that expansion consistently in the same context. Never change one occurrence to "no reply" just for variety. Keep an ambiguous term unchanged rather than guessing. Show the revised map for approval.
