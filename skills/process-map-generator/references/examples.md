---
name: process-map-generator-examples
description: Worked examples of capture, layout, navigation and corrections.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.13"
  update_summary: "Link filename examples to the export rules"
  updated_at: "Tue 15 Dec 2026 at 09:48:56 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Worked Examples

Use the matching section when a diagram needs clarification. The example wording, routes and conditions belong to those maps alone. Column positions start at zero.

- [Incomplete Capture](#incomplete-capture)
- [Complete Output File](#complete-output-file)
- [Horizontal Paper Map to Vertical Diagram](#horizontal-paper-map-to-vertical-diagram)
- [One Choice and Alternative Outcomes](#one-choice-and-alternative-outcomes)
- [Choose Any Across Three Columns](#choose-any-across-three-columns)
- [One Route and an Exception](#one-route-and-an-exception)
- [Selected Routes and Required Routes](#selected-routes-and-required-routes)
- [Parallel Paths with Supplied Conditions](#parallel-paths-with-supplied-conditions)
- [Three-Digit References and a Single Active Route](#three-digit-references-and-a-single-active-route)
- [Unspecified Criteria and a Direct Connection](#unspecified-criteria-and-a-direct-connection)
- [Unequal Paths](#unequal-paths)
- [First Response](#first-response)
- [Nested Decisions](#nested-decisions)
- [Loop and Exit](#loop-and-exit)
- [Independent Nested Groups](#independent-nested-groups)
- [Shortening a Label and Recalculating Shared Columns](#shortening-a-label-and-recalculating-shared-columns)
- [Renumbering After an Insertion](#renumbering-after-an-insertion)
- [Joining Overlapping Photographs](#joining-overlapping-photographs)
- [Offset Outcomes](#offset-outcomes)

## Incomplete Capture

For example, a participant supplies a photograph and dictates the next step. One handwritten label is illegible and part of the dictated label is unclear.

> ## What I Captured
>
> - **Process Name:** Customer Enquiries
> - **Process State:** Current State
>
> I've combined your photo and dictation into five steps. I've marked the handwriting I couldn't read in STEP 03 and the word I couldn't hear in STEP 04.
>
> ## Draft Process Map

```text
🟩 01 Customer enquiry received
↓
🟨 02 Review customer details
↓
🟨 03 [UNREADABLE TEXT]
↓
🟪 04 Generate [UNRECOGNISED AUDIO] email
↓
🟩 05 Customer notified
```

> ## Diagram Key
>
> - 🟩 **Green** – Trigger or outcome
> - 🟨 **Yellow** – Human or manual action
> - 🟪 **Purple** – AI action
> - **[UNREADABLE TEXT]** – Handwriting I couldn't read
> - **[UNRECOGNISED AUDIO]** – Speech I couldn't hear clearly
>
> ---
>
> ## Clarification 1 of 2
>
> ### Q1. What Does the Yellow Note at STEP 03 Say?
>
> You can type the missing words, say them again or send a photo.

Wait for the answer. If STEP 04 still needs clarification, show the full updated handoff. Describe the correction under What I Updated, remove [UNREADABLE TEXT] from the key once resolved and retain [UNRECOGNISED AUDIO]. After the divider, ask:

> ## Clarification 2 of 2
>
> ### Q2. Which Word Is Missing in STEP 04?
>
> I heard "Generate … email".

If the first reply supplies both labels, include this line under What I Updated at the wording step:

> **Clarification 2 of 2 Resolved** – STEP 04 now reads "Generate welcome email".

## Complete Output File

Use the [export filename rules](drawing.md#export-filenames) to derive the filename from the process name, such as `customer-enquiry-process-map.md`, `employee-onboarding-process-map.md` or `invoice-approval-process-map.md`. Keep independent processes in separate files and preserve unrelated existing files.

For an approved file, include exactly four elements in the participant's document, in order – the process name as the title, the selected state as a single bullet under Process State, the workshop colour legend and the numbered diagram. The example below uses two triggers and two resulting outcomes. The parent identifier field is four characters wide, so the first child starts at column 8.

> # Employee Onboarding
>
> ## Process State
>
> - Future state
>
> ## Sticky Note Colour Legend
>
> - 🟩 Green – Trigger or outcome
> - 🟨 Yellow – Human or manual action
> - 🟦 Blue – Decision or judgement
> - 🟧 Orange – Exception, failure or rework
> - 🟪 Purple – AI action
> - ⬜ White – Digital structural marker only, no additional activity
>
> ## Process Map
>
> ```text
> 🟩 01-A Contract signed on paper           🟩 01-B Contract signed online
> │                                          │
> ├──── MULTIPLE INPUTS ─────────────────────┘
> ↓
> 🟨 02   Confirm commencement date
> │
> └───────┬──── PARALLEL PATHS (RUN ALL) ────┐
>         ↓                                  ↓
>         🟨 03-A Order laptop               🟨 03-B Create email account
>         ↓                                  ↓
>         🟨 04-A Configure laptop           🟨 04-B Assign system access
>         │                                  │
>         └──→ GO TO STEP 05                 └──→ GO TO STEP 05
>
> ┌──── WAIT FOR ALL PATHS ────┤
> ↓
> 🟨 05   Conduct induction
> │
> ├──── MULTIPLE OUTPUTS ────────────────────┐
> ↓                                          ↓
> 🟩 06-A Employee onboarded                 🟩 06-B Training record created
> ```

## Horizontal Paper Map to Vertical Diagram

The participant's paper reads from left to right.

```text
🟩 Email received → 🟨 Read email → 🟨 Send reply → 🟩 Enquiry closed
```

Preserve the four notes in sequence. No decision, condition or heading is needed.

```text
🟩 01 Email received
↓
🟨 02 Read email
↓
🟨 03 Send reply
↓
🟩 04 Enquiry closed
```

## One Choice and Alternative Outcomes

The participant specifies exactly one result. The decision supplies the criterion and the output heading makes the alternatives explicit.

```text
🟦 01   Is the application approved?
│
└───────┬──── DECISION (CHOOSE ONE) ────┐
        │                               │
        [YES]                           [NO]
        ↓                               ↓
        🟨 02-A Send approval           🟨 02-B Send decline
        │                               │
        └──→ GO TO STEP 03              └──→ GO TO STEP 03

┌──── SHARED DESTINATION ────┤
↓
🟨 03   Record result
│
├──── ALTERNATIVE OUTPUTS ──────────────┐
│                                       │
[APPROVED]                              [DECLINED]
↓                                       ↓
🟩 04-A Application approved            🟩 04-B Application declined
```

## Choose Any Across Three Columns

The participant selects the formats the client requested. The map gives no waiting rule. Each selected route ends independently. The heading spans 33 columns, from the print junction at column 6 through the audio junction at 38. The space, four strokes and junction after the closing parenthesis occupy columns 33–38. The digital path starts at 61.

```text
🟦 01 Which formats did the client request?
│
└─────┬──── DECISION (CHOOSE ANY) ────┬──────────────────────┐
      │                               │                      │
      [PRINT]                         [AUDIO]                [DIGITAL]
      ↓                               ↓                      ↓
      🟩 02-A Print copy ready        🟩 02-B Audio ready    🟩 02-C PDF ready
```

## One Route and an Exception

The participant uses a single route to process an address. The exception returns to the earlier check without defining a repeating loop.

```text
🟨 01 Check address
│
└─────┬──── PATHS (RUN ONE) ──────┐
      │                           │
      [VALID]                     [INCOMPLETE]
      ↓                           ↓
      🟩 02-A Address verified    🟧 02-B Correct address
                                  │
                                  └──→ RETURN TO STEP 01
```

## Selected Routes and Required Routes

The participant runs the applicable checks and then performs every filing activity. Both groups share the second column, even though the first group's left path is wider. Neither group specifies concurrency.

```text
🟨 01 Review submission
│
└─────┬──── PATHS (RUN ANY) ─────────────┐
      │                                  │
      [NEW CUSTOMER]                     [ON CREDIT]
      ↓                                  ↓
      🟨 02-A Verify customer details    🟨 02-B Check credit
      │                                  │
      └──→ GO TO STEP 03                 └──→ GO TO STEP 03

┌──── WAIT FOR ALL PATHS ────┤
↓
🟨 03 Confirm checks
│
└─────┬──── PATHS (RUN ALL) ─────────────┐
      ↓                                  ↓
      🟨 04-A File record                🟨 04-B Save receipt
      │                                  │
      └──→ GO TO STEP 05                 └──→ GO TO STEP 05

┌──── WAIT FOR ALL PATHS ────┤
↓
🟩 05 Filing complete
```

## Parallel Paths with Supplied Conditions

The participant runs the required reviews concurrently. Each bracketed criterion identifies when that route applies.

```text
🟨 01 Prepare campaign
│
└─────┬──── PARALLEL PATHS (RUN ANY) ────┬─────────────────────────┐
      │                                  │                         │
      [COPY CHANGED]                     [ARTWORK CHANGED]         [PRICE CHANGED]
      ↓                                  ↓                         ↓
      🟨 02-A Review copy                🟨 02-B Review artwork    🟨 02-C Check price
      │                                  │                         │
      └──→ GO TO STEP 03                 └──→ GO TO STEP 03        └──→ GO TO STEP 03

┌──── WAIT FOR ALL PATHS ────┤
↓
🟩 03 Reviews complete
```

## Three-Digit References and a Single Active Route

This excerpt begins at STEP 098. The participant specified one active supplier route. The shared destination brings the whole map to three digits, including earlier identifiers such as `001` and `010`.

```text
🟨 098 Prepare quote request
│
└──────┬──── PARALLEL PATHS (RUN ONE) ────┐
       │                                  │
       [SUPPLIER A PREFERRED]             [SUPPLIER B PREFERRED]
       ↓                                  ↓
       🟨 099-A Contact supplier A        🟨 099-B Contact supplier B
       │                                  │
       └──→ GO TO STEP 100                └──→ GO TO STEP 100

┌──── SHARED DESTINATION ────┤
↓
🟨 100 Record request
```

## Unspecified Criteria and a Direct Connection

The participant drew a decision and two routes to STEP 04. They supplied no criteria, selection rule or waiting condition. Keep the direct route visible as STEP 03-B without inventing a description.

```text
🟨 01 Open enquiry
↓
🟦 02 Review required?
│
└─────┬──── DECISION ─────────┐
      ↓                       ↓
      🟨 03-A Review draft    ⬜ 03-B
      │                       │
      └──→ GO TO STEP 04      └──→ GO TO STEP 04

┌──── SHARED DESTINATION ────┤
↓
🟨 04 Send reply
```

## Unequal Paths

STEP 02-B points straight to STEP 05. Its connector ends there, while the other path continues to STEP 04-A. The participant specified that both paths must finish.

The left path continues through three rows between STEP 02-A and STEP 03-A. The middle row carries `GO TO STEP 05` on the right, so it needs a separator above and below. After the right path ends, only `↓` separates STEP 03-A and STEP 04-A.

```text
🟩 01 Order received
│
└─────┬──── PARALLEL PATHS (RUN ALL) ────┐
      ↓                                  ↓
      🟨 02-A Pick items                 🟪 02-B Generate invoice
      │                                  │
      │                                  └──→ GO TO STEP 05
      ↓
      🟨 03-A Pack order
      ↓
      🟨 04-A Attach label
      │
      └──→ GO TO STEP 05

┌──── WAIT FOR ALL PATHS ────┤
↓
🟨 05 Dispatch order
↓
🟩 06 Order dispatched
```

## First Response

The participant contacts both suppliers and reviews the first quote received. The map leaves the other supplier's response unspecified.

```text
🟩 01 Purchase request received
↓
🟨 02 Prepare quote request
│
└─────┬──── PARALLEL PATHS (RUN ALL) ──────────┐
      ↓                                        ↓
      🟨 03-A Request quote from supplier A    🟨 03-B Request quote from supplier B
      ↓                                        ↓
      🟨 04-A Receive quote from supplier A    🟨 04-B Receive quote from supplier B
      │                                        │
      └──→ GO TO STEP 05                       └──→ GO TO STEP 05

┌──── WAIT FOR ANY PATH ────┤
↓
🟨 05 Review first available quote
```

## Nested Decisions

Measure the inner split first. The nested paths start at columns 14 and 46. STEP 04-A-B ends at column 67, leaving columns 68–71 empty before the outer sibling at column 72. This leaves room for the nested group even though the right-hand path ends before the inner split.

```text
🟩 01 Order received
↓
🟦 02 Is delivery required?
│
└─────┬──── DECISION (CHOOSE ONE) ──────────────────────────────────────┐
      │                                                                 │
      [YES]                                                             [NO]
      ↓                                                                 ↓
      🟦 03-A Local delivery?                                           🟩 03-B Pickup arranged
      │
      └───────┬──── DECISION (CHOOSE ONE) ────┐
              │                               │
              [YES]                           [NO]
              ↓                               ↓
              🟩 04-A-A Courier booked        🟩 04-A-B Order posted
```

## Loop and Exit

The participant calls the exit state "Approved". STEP 05-A marks that state without adding an activity. The other path returns to STEP 02.

```text
🟩 01 Proposal requested
↓
🟪 02 Draft proposal
↓
🟨 03 Review proposal
↓
🟦 04 Is the proposal approved?
│
└─────┬──── LOOP CONDITION ─────────────┐
      │                                 │
      [YES]                             [NO]
      ↓                                 ↓
      ⬜ 05-A Approved                  🟨 05-B Provide feedback
      │                                 │
      └──→ EXIT LOOP + GO TO STEP 06    └──→ LOOP BACK TO STEP 02

🟨 06 Send approved proposal
↓
🟩 07 Proposal delivered
```

## Independent Nested Groups

Both paths contain a decision. Measure each inner split relative to its own parent. The delivery and pickup columns each start their children eight columns in. Their second children have different offsets because the pickup outcome is longer. The delivery children start at columns 14 and 46. The full delivery group ends at column 68, so pickup starts at 73. Its children start at 81 and 121.

```text
🟦 01 How will the customer receive the order?
│
└─────┬──── DECISION (CHOOSE ONE) ───────────────────────────────────────┐
      │                                                                  │
      [DELIVERY]                                                         [PICKUP]
      ↓                                                                  ↓
      🟦 02-A Local delivery?                                            🟦 02-B Paid?
      │                                                                  │
      └───────┬──── DECISION (CHOOSE ONE) ────┐                          └───────┬──── DECISION (CHOOSE ONE) ────────────┐
              │                               │                                  │                                       │
              [YES]                           [NO]                               [YES]                                   [NO]
              ↓                               ↓                                  ↓                                       ↓
              🟩 03-A-A Courier booked        🟩 03-A-B Parcel posted            🟩 03-B-A Order released to customer    🟩 03-B-B Order held
```

## Shortening a Label and Recalculating Shared Columns

STEP 02-A has 51 characters of text. During review, show the original and suggest "Confirm start date with new employee". The participant can keep the original. In that case, both groups keep their second column at 69.

```text
🟩 01 Offer accepted
│
└─────┬──── PATHS (RUN ALL) ─────────────────────────────────────────┐
      ↓                                                              ↓
      🟨 02-A Confirm the commencement date with the new employee    🟨 02-B Check address
      │                                                              │
      └──→ GO TO STEP 03                                             └──→ GO TO STEP 03

┌──── SHARED DESTINATION ────┤
↓
🟨 03 Start onboarding
│
└─────┬──── PATHS (RUN ALL) ─────────────────────────────────────────┐
      ↓                                                              ↓
      🟨 04-A Arrange equipment delivery                             🟨 04-B Set up email
      │                                                              │
      └──→ GO TO STEP 05                                             └──→ GO TO STEP 05

┌──── SHARED DESTINATION ────┤
↓
🟩 05 Setup complete
```

The participant approves the 36-character label. The first group's minimum falls from 69 to 54. The other group's minimum is 44, so both second columns move to 54. Restoring the original wording would expand both to 69 again.

```text
🟩 01 Offer accepted
│
└─────┬──── PATHS (RUN ALL) ──────────────────────────┐
      ↓                                               ↓
      🟨 02-A Confirm start date with new employee    🟨 02-B Check address
      │                                               │
      └──→ GO TO STEP 03                              └──→ GO TO STEP 03

┌──── SHARED DESTINATION ────┤
↓
🟨 03 Start onboarding
│
└─────┬──── PATHS (RUN ALL) ──────────────────────────┐
      ↓                                               ↓
      🟨 04-A Arrange equipment delivery              🟨 04-B Set up email
      │                                               │
      └──→ GO TO STEP 05                              └──→ GO TO STEP 05

┌──── SHARED DESTINATION ────┤
↓
🟩 05 Setup complete
```

## Renumbering After an Insertion

The participant's original paths both lead to STEP 04.

```text
🟩 01 Claim received
↓
🟦 02 Receipt attached?
│
└─────┬──── DECISION (CHOOSE ONE) ────┐
      │                               │
      [YES]                           [NO]
      ↓                               ↓
      🟨 03-A Check receipt           ⬜ 03-B No receipt
      │                               │
      └──→ GO TO STEP 04              └──→ GO TO STEP 04

┌──── SHARED DESTINATION ────┤
↓
🟩 04 Claim logged
```

The participant adds "Record amount" after STEP 03-A. The new step becomes STEP 04-A. The common outcome moves to STEP 05 and both references change, including the reference from the unchanged No path. The No path ends immediately. As in [Unequal Paths](#unequal-paths), the Yes path continues alongside the No path's `GO TO STEP 05`. Keep `│` above and beside that instruction in the Yes path, then use `↓` below it before STEP 04-A.

```text
🟩 01 Claim received
↓
🟦 02 Receipt attached?
│
└─────┬──── DECISION (CHOOSE ONE) ────┐
      │                               │
      [YES]                           [NO]
      ↓                               ↓
      🟨 03-A Check receipt           ⬜ 03-B No receipt
      │                               │
      │                               └──→ GO TO STEP 05
      ↓
      🟨 04-A Record amount
      │
      └──→ GO TO STEP 05

┌──── SHARED DESTINATION ────┤
↓
🟩 05 Claim logged
```

## Joining Overlapping Photographs

Two close-ups arrive without an overview. The participant confirms that two people review the same invoice at different points. No additional activities or role labels appear on the paper.

| Photograph | What the agent can see |
|---|---|
| Left | A green "Invoice received" note leads to a yellow "Review invoice" note with a folded corner. A curved arrow leads from it to a purple "Extract details" note. |
| Right | The same folded note, curved arrow and purple note appear on the left edge. The purple note leads to a flat yellow "Review invoice" note, followed by a green "Invoice approved" note. |

Match the folded corner, arrow and neighbouring purple note across both views. Count those two overlapping notes once each. Keep the second yellow note because its position and connections are different despite the identical wording.

```text
🟩 01 Invoice received
↓
🟨 02 Review invoice
↓
🟪 03 Extract details
↓
🟨 04 Review invoice
↓
🟩 05 Invoice approved
```

## Offset Outcomes

In this example, eight handwritten notes form one continuous row without arrows between neighbours. Three green notes sit below the row. The participant confirms that each booking is a separate outcome. A distant note has no visible connection. The name and state are illustrative.

> ## What I Captured
>
> - **Process Name:** Outbound follow-up
> - **Process State:** Current State
>
> I've treated the top row as one sequence and indented the three "Call booked" outcomes. The green note at the bottom left is still unplaced.
>
> ## Draft Process Map

```text
🟩 01 Outbound call N.A.
↓
🟪 02 S.M.S 1 & email sent 1
↓
🟨 03 Client responds or books
│
├─────┐
│     ↓
│     🟩 04-A Call booked
↓
🟨 05 Attempt outbound call
↓
🟪 06 If N.A SMS 2 email 2.
↓
🟨 07 Client replies. Or books
│
├─────┐
│     ↓
│     🟩 08-A Call booked
↓
🟪 09 If N.A SMS 3 & email 3.
↓
🟨 10 Replies or books
│
└─────┐
      ↓
      🟩 11-A Call booked

==========================

───── UNPLACED NOTES ─────

🟩 12 [UNREADABLE TEXT] sent
```

> ## Diagram Key
>
> - 🟩 **Green** – Trigger or outcome
> - 🟨 **Yellow** – Human or manual action
> - 🟪 **Purple** – AI action
> - **[UNREADABLE TEXT]** – Handwriting I couldn't read
> - **Unplaced Notes** – Notes whose connection to the map is unclear
>
> ---
>
> ## Clarification 1 of 1
>
> ### Q. Where Does STEP 12 Belong?
>
> - **A. Connect It** – Tell me where it fits.
> - **B. Keep It Separate** – Leave it below the divider.
> - **C. Remove It** – Leave it out of this map.

If the participant keeps the note, ask for the missing word as Clarification 2 of 2 only if still unknown. If they remove it, remove the note and its divider. Skip only the clarification about the missing word on that note. Once all remaining clarifications are resolved, offer the wording choice for the whole map unless the participant has already decided.

### One Reply Resolves Several Decisions

Suppose all three bookings have an uncertain destination and there is also an isolated note. Count two decisions. Ask once where the bookings lead. If the reply also removes the isolated note, summarise that resolution under What I Updated. For several additional answers, group the numbers under one heading, such as **Clarifications 2–4 of 4 Resolved**. Never require individual confirmations.

If a row instead wraps because the paper ran out, follow the continuation in the main column. If an arrow leaves a booking but its destination is hidden, retain `[DESTINATION UNCLEAR]` on that path and clarify the connection before the label.
