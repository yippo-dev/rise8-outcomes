# Regression cards vs spec.md

Working list, kept until every difference is decided. Source: the product team's manual regression cards, last updated 14 Sep 2026 (Download CSV: 2 Sep). Compared with spec.md and backlog.md on 21 Oct 2026.

Each difference has what the card shows, what the spec says, what we need to know, and a proposed change. Fill in **Decision** as we go. Real site and system names from the calculator cards, and the internal link on *Layout Group Accuracy*, stay out of the repo.

---

## A. Card and spec disagree

### D1 — Dismissed drafts are shown, in a Dismissed tab
- **Card** (*Dismiss Report*): the reports panel has *Unreported*, *Reported* and *Dismissed* tabs. A dismissed report appears in *Dismissed*, newest dismissal first. *Status* and *Reported Status* stay the same.
- **Spec**: Epic 7 and the glossary (*Draft*) say a dismissed draft "is never shown or published". The glossary's *Published dataset* also lists *dismissed* as a published report state, so the spec contradicts itself.
- **Need to know**: Is a dismissed draft published, with report state *dismissed*? Who sees the Dismissed tab?
- **Proposed**: If the product is right, rewrite Epic 7's Output and case 7.7, and the *Draft* glossary entry, and add a case for the Dismissed tab. If the product is wrong, add a delivery item to stop showing or publishing it.
- **Decision** (21 Oct 2026): The product is right. Reporters see dismissed drafts on the Dismissed tab. Watch officers never see them. This refines the product owner's answer to Item 5 ("kept but not shown"), so the spec follows the product and needs no delivery item.
- **Settled** (21 Oct 2026): A dismissed draft is never published. The published report state has three values: initial, submitted and submitted quick report. **Done**: Epic 7's Output, the *Draft* glossary entry, case 7.7 and a new case 7.8 (the Dismissed tab's order), plus the *Published dataset* entry, case 1.8, Epic 34 and Items 109 and 77, all changed from four values to three.

### D2 — Dismissing records a reason and a classification
- **Card** (*Dismiss Report*): the dismiss form has *Dismissal Reason*, *Revert Status after Dismissal?* (defaults to No) and *Classification*.
- **Spec**: Dismissing is a soft delete with no fields.
- **Need to know**: Is the reason required? Does the classification follow Epic 9's rules for a report's classification (no higher than the reporter may see)?
- **Proposed**: Add the fields to Epic 7's Output, with a Failure case for a missing required field.
- **Decision** (21 Oct 2026): The reason is required. The classification is required, starts unmarked, is set by the reporter and can be no higher than they may see. The Dismissed tab shows Classification, Name, Status, Time of Incident, Dismissal Reason, Dismissed At and Dismissed By. **Done** in Epic 7's Output, the *Draft* and *Classification* glossary entries, cases 7.7 and 7.8, and new cases 7.9 (missing reason or classification) and 7.10 (allied reporter's ceiling). Committed as 6aa7180.
- **New question**: The form's first field reads *Name(s)*. Can several drafts be dismissed at once? If so, it goes in Epic 28.

### D3 — Dismissing can revert the status
- **Card** (*Status Reversion*): answering Yes to *Revert Status after Dismissal?* changes the card's colour to match the reported status.
- **Spec**: Nothing. The glossary keeps a status change's own status apart from its reported status, but never says one can return to the other.
- **Need to know**: What exactly reverts: the unit page's status, the published reportables, or both? Is anything published?
- **Proposed**: Add it to Epic 7, with a Reverted case that shows the status left after dismissal.
- **Tooltip**: "Note: If multiple status changes happen on the same object, there may be discrepancies."
- **Thinking so far** (21 Oct 2026): Nobody knows the use case for No. It leaves the reportable at a status nothing reported, and the reporter must record another status change to fix it. That is like invalidating a draft but leaving it in a bad state. Possible direction: always revert, and have invalidation (Epic 11) revert too. Both would be product changes needing delivery items. Waiting on the test below, and on a question to the product owner about why No exists.
- **Test**: scenarios R1 to R6, run on one reportable on the test squad or the NIPR copy. Start each from a reported status of FMC, with no drafts. After each step, note the card's *Status* and *Reported Status*, the status change history in the side panel, and the reportable's status in the published reportables.
  - **R1 · Yes, one change.** Record NMC, then dismiss it with Yes. *Correct result:* Status returns to FMC. The published reportables stay FMC. Also note whether the history shows a new status change back to FMC, or only the dismissed one.
  - **R2 · No, one change.** Record NMC, then dismiss it with No. *Expected per the card:* Status stays NMC while Reported Status stays FMC.
  - **R3 · Two changes, dismiss the older first.** Record NMC, then PMC. Dismiss the NMC draft with Yes. *Correct result:* Status stays PMC. Then dismiss the PMC draft with Yes. *Correct result:* FMC. Watch for it going back to NMC, the dismissed change.
  - **R4 · Two changes, dismiss the newer first.** Record NMC, then PMC. Dismiss the PMC draft with Yes. Does Status go to NMC (the change still waiting) or to FMC (the reported status)? Then dismiss NMC with Yes. *Correct result:* FMC.
  - **R5 · After a report.** Record NMC and submit it, so Reported Status is NMC. Record FMC, then dismiss it with Yes. *Correct result:* NMC.
  - **R6 · Several at once.** With two drafts waiting, select both and dismiss them. Does *Name(s)* list both, and does one reason and one classification apply to each?
- **Results** (21 Oct 2026, Status / Reported Status):
  - R1: FMC / FMC. Correct.
  - R2: NMC / FMC. As the card says.
  - R3: FMC / FMC after dismissing NMC, while the PMC draft still waits. Should be PMC. Then FMC / FMC after dismissing PMC. Correct.
  - R4: FMC / FMC after dismissing PMC, while the NMC draft still waits. Should be NMC. Then FMC / FMC after dismissing NMC. Correct.
  - R5: NMC / NMC. Correct.
  - R6: several drafts can be dismissed at once. One reason and one classification apply to each.
- **Reading**: Yes always sets Status to the reported status, and ignores drafts still waiting. That is the tooltip's "discrepancy". It is wrong whenever another draft for the same reportable waits.
- **Use case for No** (Yi Liu): correcting a Status that has become wrong, such as after several dismissals, without sending a report. Record the right status, then dismiss it with No.
- **Decision** (21 Oct 2026):
  - Two named statuses, with deliberately different names. **Reported status** (the card's *Reported Status*) comes from the valid report with the latest time of incident. **Working status** (the card's *Status*) comes from the status change with the latest time of incident, draft or submitted, unless it was dismissed with a revert. For both, a tie goes to the status change recorded later. The glossary's *Current status* was renamed to *Reported status* throughout spec.md and backlog.md. A61's name keeps "current status".
  - Keep the No option, as the way to repair a working status.
  - Several drafts can be dismissed at once, with one reason, one classification and one revert choice for each.
  - Invalidation also stops the invalidated report's status change counting toward the working status (Epic 11, case 11.11, built by Item 103).
  - **Done**: the glossary entries *Status change*, *Reported status*, *Working status* and *Invalidation*; Epic 7's Output and cases 7.11 to 7.15; Epic 44's Output; Epic 11's Output and case 11.11; Item 103. New defect **Item 118**, *Get the right working status back when I dismiss a draft with a revert*, covers case 7.13 (the R3 and R4 failures).
- **Still open**: Does a wrong working status give a wrong calculated status for a job aid? Item 118's *Done when* checks this.

### D4 — The status email has a Threat Determination line
- **Card** (*Draft Email*): the email's order is Overall Report Classification, Threat Determination (if filled), Situation, Cause, Action, Impact, ETRO.
- **Spec**: Epic 43's format has no Threat Determination line.
- **Need to know**: Is the line left out when the field is empty?
- **Proposed**: Add the line to Epic 43's format and case 43.1, with a case for an empty Threat Determination. Check the code does what the card says.
- **Test** (21 Oct 2026, test squad): status emails drafted from three reports of one reportable.
  - E1 · NMC, Threat Determination filled: the line reads `Threat Determination: <text>`, right after the classification line.
  - E2 · NMC, Threat Determination empty: no Threat Determination line.
  - E3 · FMC: the email ends with `ETRO: undefined`. A defect.
- **Decision** (21 Oct 2026): The product is right about Threat Determination, so the spec follows it. At FMC the ETRO line is left out, by the same rule. **Done**: Threat Determination named as an optional field in the *Report fields* glossary entry; Epic 43's format and its rule for both lines; case 43.1; new cases 43.8 (no threat determination) and 43.9 (no ETRO at FMC). New defect **Item 119**, *Get a status email with no ETRO line when my report is at FMC*, covers 43.9.
- **For D10**: the report form also has *Projected Fix Actions*, which no card or the spec names, and no email line showed it. The ETRO field is a dropdown that offers *Unknown*, so ETRO isn't only a time.

### D5 — Where and how the status email opens
- **Card** (*Draft Email*): offered from the *Reported* tab of the reports panel. It opens a new Notepad, titled "New Notepad {Timestamp}", in a new browser tab, in the reporter's personal project.
- **Spec**: Epic 43 says it is offered "in its unit's history" and opens "in Notepad". The case names no title, tab or project.
- **Need to know**: Is the *Reported* tab the same thing as the history? Does the personal project matter, for example who else can see the email?
- **Proposed**: Align Epic 43's Output with where it is offered. Add "in the reporter's personal project" only if it changes who can see the email.
- **Decision** (21 Oct 2026): The *Reported* tab is the history. Its cards show the history's labels, newest submission first, and *Draft Email* acts on the selected report. The Notepad's Access panel shows no role grants and link sharing off, so only the reporter can see it. The title and the new browser tab stay out of the spec. **Done**: Epic 5's Output names the panel's three tabs, and new case 5.8 says the open tab is marked. Epic 43's Output says where *Draft Email* is and who can see the Notepad, and new case 43.10 covers this. New defect **Item 120**, *See which tab of my unit's reports I'm reading*, covers 5.8, because the panel marks no tab as open.

### D6 — The view-only banner points at the unit's administrators
- **Card** (*Squadron Page (View Only)*): the title reads "OSIT - [Sqdrn Abb] (View Only)". A banner says "You currently do not have permission to submit OPSCAP reports for this unit. To request access, please contact the unit's OSIT administrators." Without permission, the reportable events side panel is hidden and the metric cards can't be selected.
- **Spec**: Case 6.4 says the page explains how to request permission "from the identity service", and covers only a user with no unit permission at all. Cases 6.3 and 6.7 mention no banner.
- **Need to know**: Are "the unit's OSIT administrators" the people who manage the group's membership in the shared identity service (the [FS] Admin App)?
- **Proposed**: Rewrite 6.4 to match the banner, and add the banner to 6.3 and 6.7, which cover a user without permission for this one unit.
- **Decision** (21 Oct 2026): The product is right, so the spec follows it. The unit's administrators are members of the unit, usually government civilians or military members, who grant unit permission by managing their group's members in the identity service's self-service portal. Yi Liu confirmed the banner and "(View Only)" show on every unit the user lacks permission for, including after it is removed, and on none they have it for. **Done**: new glossary entry *Unit administrator*; Epic 6's Output; cases 6.2 (no banner), 6.3, 6.4 and 6.7; the copies of 6.3 in Item 115 and of 32.3 in Epic 32 and Item 90, and Item 90's We ship. No delivery item, because the product already does it.
- **Open**: The banner's wording could be clearer. It says "submit OPSCAP reports", though recording, dismissing and correcting are refused too, and "the unit's OSIT administrators" doesn't say who they are or that they are in the reader's own unit. A rewording would be a delivery item.

### D7 — Who can switch mode, and what the mode is called
- **Card** (*Switching Modes*): "Given user is a CC and in OPS mode, they can select … only Training / Evaluation Mode." A confirmation window opens ("You are about to enter TRAINING mode…"). Clicking outside it doesn't close it, and Cancel returns to operations mode.
- **Spec**: Epic 42 says "the reporter" switches, names only *training mode*, and has no confirmation step. Case 42.8 says no window is left open that the reporter can't close.
- **Need to know**: Is switching limited to crew commanders? Is "Evaluation" a third mode or another name for training? Does the confirmation window count as one "they can't close" under 42.8, given it has Cancel?
- **Proposed**: Update Epic 42's Output and the *Training mode* glossary entry. Add a Failure case for a user who may not switch, if there is one. Check Item 108 still matches.
- **Decision** (21 Oct 2026, Yi Liu): Any reporter can switch, whatever their role, so the card is wrong to say only a CC. Training / Evaluation is one mode. The confirmation window opens both ways, and Cancel always works, so it isn't the window 42.8 rules out. **Done**: the *Training mode* glossary entry names "Training / Evaluation"; Epic 42's Output adds the confirmation window; case 42.8 now confirms each change; new case 42.9 (Reverted) covers Cancel and clicking outside. Item 108 covers both and says the confirmation window is not its defect. No new delivery item, because the product already does it.

### D8 — The page shows which mode it is in
- **Card** (*Overview Page*): a tag reads "Mode: [Mode Name]". Hovering over it says "Only data input in OPERATIONS mode will be exposed for external consumption."
- **Spec**: Epic 42 doesn't say the page shows the mode.
- **Need to know**: Nothing. The card is clear.
- **Proposed**: Add it to Epic 42's Output and case 42.8 ("shows Unit A's page in it" becomes "and the mode tag names it").
- **Decision**:

### D9 — A system can be "grey"
- **Card** (2 NWS calculator cards): systems are set "to NMC or grey".
- **Spec**: Epic 44 says "every system always has a status, so the job aid always gives one".
- **Need to know**: Does grey mean no status, or a status level? What does the job aid give a reportable when one of its systems is grey?
- **Proposed**: If grey is no status, rewrite that line of Epic 44 and add a case for it. If it is a placeholder for a level, no change.
- **Decision**:

### D10 — Report fields: Threat Determination and ETRO Time
- **Card** (*Submit Report*, *Update Report*, *Multi Report Submission*): the fields in order are Name, Status, Status Reason, Mission Impact, Actions Taken, Threat Determination (optional), ETRO (required if not FMC), ETRO Time (if known), Classification.
- **Spec**: The glossary's *Report fields* names only the five required fields, and *ETRO* is defined as a time. Nothing explains a separate ETRO Time.
- **Need to know**: What is the difference between ETRO and ETRO Time? Is ETRO Time also hidden at FMC (case 1.7)?
- **Proposed**: Name both optional fields in the *Report fields* glossary entry, and correct the *ETRO* definition if ETRO is text.
- **Decision**:

### D11 — Where feedback is sent from, and its classification
- **Card** (*Submit App Feedback*, *Settings Icon Options*): Submit Feedback is in the settings menu. Feedback is multi-line, required, and has a classification. It is viewable in the [OSIT] Feedback object.
- **Spec**: The glossary's *Feedback tool* says it is offered on every unit page through a "Report Issue" option, and names no classification.
- **Need to know**: Is "Report Issue" an option inside Submit Feedback? Does the classification limit who in the product team can read the feedback?
- **Proposed**: Correct the *Feedback tool* glossary entry. Check Epic 24 and Items 51 and 52 still read true.
- **Decision**:

---

## B. Cards that will go stale when pending items ship

No spec change. Note each in its item's *Done when* so the card is updated with it.

### D12 — Duplicate Time of Incident: last submitted vs last recorded
- **Card**: the last *submitted* status is reflected on the resource card.
- **Spec**: case 8.10 says the last *recorded* wins. Item 102 builds it.
- **Proposed**: Add "update the *Duplicate Time of Incident* regression card" to Item 102's *Done when*.
- **Decision**:

### D13 — View History: old labels
- **Card** (*View History*, *Scoped View History*): *Reported Status*, *Status Changed Due To*, *Created By*, *Updated By*.
- **Spec**: cases 5.7 and 12.6 forbid those labels. Item 85 renames them.
- **Proposed**: Add the two cards to Item 85's *Done when*.
- **Decision**:

### D14 — Switching Modes: the window that can't be closed
- **Card**: *Switching Modes*.
- **Spec**: Item 108 fixes the defect.
- **Proposed**: Add the card to Item 108's *Done when*, after D7 is settled.
- **Decision** (21 Oct 2026): **Done**. Item 108's *Done when* now says the *Switching Modes* card matches cases 42.8 and 42.9 and no longer limits switching to a CC.

---

## C. Features in the product with no epic

### D15 — Notes on a status change
- **Card** (*Submit Note*): from a resource card's side panel, the reporter picks a status change in its history, adds a note and selects a classification marking. The note shows in the history with its date and time.
- **Spec**: Nothing. The *View History* card also shows *Notes (Optional)* on status changes.
- **Need to know**: Is a note published? Who may add one (unit permission)? Can it be edited or removed? Does its classification follow Epic 9?
- **Proposed**: A new delivered epic in spec.md, likely under *Looking back*, with Epic 9's classification rules applied. Needs all seven parts and automated tests citing its cases.
- **Decision**:

### D16 — View MSD
- **Card** (*View MSD*): on 4 SOPS's page, a "View MSD 1" button opens the MSD-1 PDF in a new tab.
- **Spec**: Nothing.
- **Need to know**: What is an MSD, which units have one, and who uses it?
- **Proposed**: A new epic if it has its own user and outcome, or a line in Epic 44's Output if it is the unit's job aid as a document.
- **Decision**:

### D17 — Download CSV
- **Card** (*Download CSV OSIT*): open the app, go to the table view, click Download CSV.
- **Spec**: Nothing. *What subscribers build* says subscribers build their own exports.
- **Need to know**: Where is the table view, what does the CSV hold, and who downloads it?
- **Proposed**: A new epic if reporters use it. If it duplicates what subscribers build, raise with the product owner whether it should stay.
- **Decision**:

### D18 — Default squadron
- **Card** (*Setting Default View*, *Settings Icon Options*): in the settings menu, Select Default Sqdrn sets the squadron the user returns to on refresh, and it can be cleared.
- **Spec**: Nothing.
- **Proposed**: Leave out. It moves no part of the vision. Borderline.
- **Decision**:

### D19 — Multi-select within a section
- **Card** (*Multi Object Status Updates*, *Multi Select: Select All / Deselect All*, *Quick Report*): a Default View and a Multi Select View. Shift-click selects or deselects a range within one section or group, never across sections. Quick Report is disabled until something is selected.
- **Spec**: Epic 28 says the reporter "may select several reportables". It names no views and no sections. Case 28.6 already covers nothing selected.
- **Proposed**: Add range selection within a section to Epic 28's Output, with a Failure case for selecting across sections. Leave the view names out.
- **Decision**:

### D20 — Smaller UI details
- **Cards**: the welcome window and squadron picker (*Onboarding*), the squadron dropdown (*Navigating to Squadron*), the app version in settings, metric cards showing status colour and reported status text.
- **Proposed**: Leave out. They move no part of the vision, and the spec doesn't describe navigation.
- **Decision**:

---

## D. Not spec material, but worth noting

### D21 — Release and setup cards
- **Cards**: *SIPR Staging Communication*, *Release includes migration*, *Release: Lessons Learned*, *Post Release: SIPR Prod*, *Release includes a new project installation*, *Release includes new inputs*, *Layout Group Accuracy*, *Testing Set Up*.
- **Why not spec**: the product team's own process. Developers aren't users in the spec.
- **Worth noting**:
  - *Release includes migration* says copying and pasting can add hidden characters that break the JWICS pipeline. That is Epic 31's two-month outage, guarded by a manual check today.
  - The suite has about 50 cards, some with 16 steps, still tested by hand. That supports Epic 34's problem for the workflows the end-to-end tests don't cover: dismissing, permissions, classification, modes and the job aid calculator. It may justify an upkeep item to extend that coverage.
- **Decision**:
