# Test cases

This file holds the test cases of every epic: the checks that the output each epic builds works. It is for engineers and the product team. Each case gives the inputs under *Given*, what the user does under *When*, and the result they see under *Then*. It covers the success, failure, empty and in-progress states, and the reverted state when something can be undone. The epics themselves are elsewhere. A delivered epic is in spec.md, and an epic not yet delivered is in backlog.md under *Roadmap epics*. Each epic's *Test cases* part points here.

Epics are listed in number order, each under its own heading with its title, so a number missing here belongs to an epic that was deleted or merged. A case keeps its ID for life, and its title is unique, so search for either one. A delivery item in backlog.md copies the cases it covers, word for word, so an engineer needs nothing else.

---

## Epic 1 — Report once, reach every subscriber

**1.1 · Success · A submitted report appears in the published dataset once**
- **Given** A draft for a status change of System 1 of Unit A to NMC, with every required report field filled in
- **When** The reporter submits
- **Then** The report appears in the published dataset once, with the reportable, status and time of incident from the status change, its report fields and the submission time

**1.2 · Success · A report reaches TOP SECRET subscribers through the diode**
- **Given** Unit A has submitted a report
- **When** A subscriber on the TOP SECRET network reads the dataset
- **Then** The report arrives through the diode with the same content as on SECRET

**1.3 · Failure · Submission blocked while a required field is missing**
- **Given** A draft for a status change to NMC is missing the status reason, mission impact, actions taken, ETRO or classification (one case each)
- **When** The reporter submits
- **Then** Submission is blocked and the missing field is named. Nothing is published

**1.4 · In progress · Only the submitted draft is published**
- **Given** Unit A has drafts for System 1 and System 2
- **When** The reporter submits only the System 1 draft
- **Then** Only the System 1 report is published. The System 2 draft stays unpublished

**1.5 · Empty · No drafts to submit**
- **Given** Unit A has no drafts
- **When** The reporter opens Unit A's page
- **Then** The page says there are no drafts, and nothing can be submitted

**1.6 · Success · An optional field may be left empty**
- **Given** A draft has every required report field filled in and an optional report field left empty
- **When** The reporter submits
- **Then** The report is published with the optional field empty

**1.7 · Success · No ETRO field at FMC**
- **Given** A draft for a status change of System 1 to FMC, with every required report field filled in
- **When** The reporter opens the draft, then submits it
- **Then** No ETRO field is shown, and the report is published with the ETRO empty

**1.8 · Success · Each published version carries one of three report states**
- **Given** Unit A has submitted one draft, submitted several drafts at once, recorded and submitted several status changes in one go, and corrected a published report (one case each)
- **When** A subscriber reads the published reports
- **Then** Each version's report state is initial, submitted or submitted quick report, and no other value

---

## Epic 5 — Look back at what was reported

**5.1 · Success · History lists every report, newest first**
- **Given** Unit A has submitted several reports
- **When** The reporter opens Unit A's history
- **Then** Every report is listed newest submission first, with reportable, status, time of incident, report fields, reporter and submission time

**5.2 · Success · A corrected report shows once, at its latest version**
- **Given** A reporter has corrected an earlier report
- **When** The history is viewed
- **Then** The report is listed once, showing its latest version, in the place its submission time gives it

**5.3 · Empty · History of a unit that never reported**
- **Given** Unit B has never reported
- **When** Its history is opened
- **Then** The page says there are no reports for Unit B

**5.4 · Failure · History that cannot load says so**
- **Given** Unit A's history cannot be loaded
- **When** The reporter opens it
- **Then** They are told it could not be loaded. Nothing is shown as if it were the full history

**5.5 · In progress · History shown as loading while it loads**
- **Given** Unit A's history is still loading
- **When** The reporter is waiting
- **Then** It is shown as loading, not as having no reports

**5.6 · Success · An invalidated report stays in the history, marked invalid**
- **Given** A reporter has invalidated one of Unit A's reports
- **When** The reporter opens Unit A's history
- **Then** The report is still listed, marked invalid

**5.7 · Success · History uses the same field labels as the published dataset**
- **Given** User 1 recorded a status change of System 1 of Unit A. User 2 submitted its report with a status reason, and User 3 later corrected it
- **When** The reporter opens Unit A's history
- **Then** The status reason shows under *Status Reason* and User 1 under *Status Changed By*, the same as in the published dataset. User 3 shows under *Submitted By*, the correction's submission time under *Updated At*, and User 2's under *Originally Submitted At*. The report's status shows under *Status*. No label reads *Status Changed Due To*, *Current As Of*, *Report Submitted By* or *Reported Status*

**5.8 · Success · The open history tab is marked**
- **Given** The reporter has Unit A's page open
- **When** They open the *Unreported*, *Reported* and *Dismissed* tabs in turn
- **Then** Each time, the tab they opened is marked as open and the other two are not

---

## Epic 6 — Change only the units I have permission for

**6.1 · Success · Each allowed change is recorded with the user and when**
- **Given** The user has unit permission for Unit A and is on Unit A's page
- **When** They record a status change, dismiss a draft, submit or correct a published report (one case each)
- **Then** The action is allowed, and recorded with the user who made it and when they made it

**6.2 · Success · Every permitted unit offers the UI to change data**
- **Given** The user has unit permission for Units A and B
- **When** They open each unit's page
- **Then** Both pages offer the UI to change data. Neither page's title ends "(View Only)", and neither shows the view-only banner

**6.3 · Failure · Changes to a unit without permission are hidden and refused**
- **Given** The user has unit permission for Unit A only
- **When** They open Unit B's page, then send each change to Unit B's data anyway, without the page's UI (one case each)
- **Then** Unit B's page offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit B's data and that Unit B's unit administrators can give them unit permission. The product checks unit permission when each change is made and refuses it. Unit B's data is unchanged but still readable

**6.4 · Empty · A user with no unit permission sees only view-only pages**
- **Given** The user has no unit permission for any unit
- **When** They open any unit page
- **Then** The page is read-only and offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change the unit's data and that its unit administrators can give them unit permission

**6.5 · Failure · Refused while the identity service is unreachable**
- **Given** The identity service cannot be reached
- **When** The user tries to submit on Unit A's page
- **Then** The submission is refused with a message that permissions cannot be checked, and the refusal is recorded with Unit A, the user and the time. The draft is kept, and the data is still readable

**6.6 · In progress · Submission refused after permission is removed mid-draft**
- **Given** The user's unit permission for Unit A is removed while they have a draft open on Unit A's page
- **When** They submit
- **Then** The submission is refused. The draft is kept and nothing is published

**6.7 · Reverted · A unit becomes view-only once permission is removed**
- **Given** The user had unit permission for Unit A, and it has been removed
- **When** They open Unit A's page again
- **Then** The page is read-only and offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit A's data and that Unit A's unit administrators can give them unit permission

---

## Epic 7 — Hold a status change until it's confirmed

**7.1 · Success · Recording a status change makes a draft, not a report**
- **Given** Unit A, System 1 at FMC
- **When** The reporter records a status change of System 1 to NMC
- **Then** A draft holds the change with its reportable, status and time of incident. Nothing is published

**7.2 · Reverted · A dismissed draft is never published**
- **Given** A draft sets System 1 to NMC, and System 1 recovers before the draft is submitted
- **When** The reporter dismisses the draft
- **Then** Nothing is published, and no subscriber ever sees the change

**7.3 · In progress · A draft survives leaving the page**
- **Given** A draft is waiting to be submitted
- **When** The reporter leaves the page and comes back
- **Then** The draft is still there and unpublished

**7.4 · In progress · A second status change makes a second draft**
- **Given** A draft for System 1 is waiting
- **When** The reporter records a status change for System 2
- **Then** A second draft is made. Each is submitted or dismissed on its own

**7.5 · Failure · A draft's reportable, status and time of incident are locked**
- **Given** A draft for a status change of System 1 to NMC
- **When** The reporter tries to change its reportable, status or time of incident (one case each)
- **Then** The field cannot be edited

**7.6 · Empty · No drafts waiting**
- **Given** Every draft of Unit A has been submitted or dismissed
- **When** The reporter opens Unit A's page
- **Then** The page says no drafts are waiting

**7.7 · Success · A dismissed draft moves to the Dismissed tab**
- **Given** A draft sets System 1 of Unit A to NMC
- **When** The reporter dismisses it with a dismissal reason and a classification
- **Then** The draft stays in the private dataset as it was, marked dismissed. It moves from Unit A's drafts to its Dismissed tab, and nothing is published

**7.8 · Success · The Dismissed tab lists dismissed drafts, newest first**
- **Given** The reporter dismissed a draft for System 1 of Unit A, then a draft for System 2
- **When** They open Unit A's Dismissed tab
- **Then** Both drafts are listed, System 2's first. Each shows its classification, reportable, status, time of incident, dismissal reason, when it was dismissed and who dismissed it. Neither is in the published dataset

**7.9 · Failure · Dismissing refused without a reason or classification**
- **Given** A draft for System 1 of Unit A
- **When** The reporter dismisses it with the dismissal reason empty, or with the classification left unmarked (one case each)
- **Then** Dismissing is refused, and the draft stays in Unit A's drafts, not on its Dismissed tab

**7.10 · Failure · An allied reporter's dismissal classification is capped at REL TO FVEY**
- **Given** A reporter from an allied stakeholder is cleared for REL TO FVEY only and has unit permission for Unit A. Unit A's System 1 is SECRET with the REL TO FVEY caveat, and has a draft
- **When** They dismiss the draft
- **Then** The dismissal's classification can be set no higher than SECRET with the REL TO FVEY caveat

**7.11 · Reverted · Dismissing with a revert restores the working status**
- **Given** System 1 of Unit A has a reported status of FMC, and a draft sets it to NMC, so its working status is NMC
- **When** The reporter dismisses the draft with a revert
- **Then** System 1's working status and reported status are both FMC

**7.12 · Success · Dismissing without a revert keeps the working status**
- **Given** System 1 of Unit A has a reported status of FMC, and a draft sets it to NMC, so its working status is NMC
- **When** The reporter dismisses the draft without a revert
- **Then** System 1's working status stays NMC and its reported status stays FMC. Nothing is published

**7.13 · Reverted · Reverting one of two waiting drafts leaves the other's status**
- **Given** System 1 of Unit A has a reported status of FMC. The reporter records a status change to NMC, then one to PMC with a later time of incident, and both drafts wait
- **When** The reporter dismisses the NMC draft or the PMC draft with a revert (one case each)
- **Then** System 1's working status is that of the draft still waiting: PMC, or NMC. Its reported status stays FMC

**7.14 · Reverted · Reverting a recovery draft keeps the reported NMC**
- **Given** System 1 of Unit A has a reported status of NMC, and a draft sets it to FMC
- **When** The reporter dismisses the draft with a revert
- **Then** System 1's working status and reported status are both NMC

**7.15 · Success · Several drafts dismissed at once**
- **Given** Unit A has drafts for System 1 and System 2
- **When** The reporter selects both and dismisses them with one dismissal reason and one classification
- **Then** Both drafts move to the Dismissed tab, each with that dismissal reason and classification

---

## Epic 8 — Correct a report I got wrong

**8.1 · Success · A correction publishes a new version and keeps the old**
- **Given** Unit A published a report for System 1 with the wrong mission impact
- **When** The reporter edits the mission impact and submits
- **Then** A new version is published with the right mission impact. The earlier version is kept, both are attached to System 1's status change, and subscribers see the new version as the latest

**8.2 · Failure · A correction blocked while a required field is cleared**
- **Given** The reporter clears a required report field while correcting a published report
- **When** They submit
- **Then** Submission is blocked and the missing field is named. No new version is published

**8.3 · Success · Every version of a twice-corrected report is kept**
- **Given** A report has been corrected twice
- **When** Its versions are viewed
- **Then** All three versions are kept in order under the same status change, and subscribers see the latest

**8.4 · Empty · No published report to correct**
- **Given** Unit A has no published reports
- **When** The reporter opens Unit A's page
- **Then** There is no published report to correct

**8.5 · In progress · Subscribers see the last submitted version during a correction**
- **Given** The reporter has started correcting a published report but not submitted
- **When** A subscriber reads the published dataset
- **Then** They still see the latest submitted version

**8.6 · Reverted · A cancelled correction saves nothing**
- **Given** The reporter has started correcting a published report
- **When** They cancel
- **Then** No new version is saved, and the report is unchanged

**8.7 · Failure · A correction cannot change the reportable, status or time of incident**
- **Given** The reporter is correcting a published report
- **When** They try to change its reportable, status or time of incident (one case each)
- **Then** The field cannot be edited

**8.9 · Success · A late-submitted earlier report doesn't change the reported status**
- **Given** System 1's latest report is FMC. A report of NMC with an earlier time of incident is submitted after it
- **When** The reported status is worked out
- **Then** System 1's reported status stays FMC, because the FMC report has the later time of incident

**8.10 · Success · The status change recorded later gives the reported status**
- **Given** The reporter recorded a status change of System 1 of Unit A to FMC, then a second one to PMC with the same time of incident
- **When** They submit both reports, in the order recorded, in the reverse order, or together (one case each)
- **Then** System 1's reported status is PMC, on Unit A's page and in the published reportables. Both reports stay in the published reports

**8.11 · Success · The OPSCAP dashboard lists a corrected report once, at its latest version**
- **Given** Unit A published a report for System 1, and the reporter has corrected it twice
- **When** A reader opens the OPSCAP dashboard on Warp Core Secret or Warp Core Top Secret (one case each)
- **Then** Its list of reports shows the report once, at its third version, the latest

---

## Epic 9 — Show each reportable only to people cleared for it

**9.1 · Success · A user cleared for a reportable's classification sees it**
- **Given** System 3 of Unit A has a more restricted classification, and the user is allowed to see it
- **When** They open Unit A's page or Unit A's history
- **Then** System 3 and its reports are shown

**9.2 · Failure · A reportable above the user's clearance is hidden everywhere**
- **Given** The user is not allowed to see System 3's classification, and System 3's reports have its classification
- **When** They open Unit A's page or Unit A's history, or read the published dataset (one case each)
- **Then** System 3, its status changes and its reports are not shown

**9.3 · Success · A lower-classified report shows its fields but not its reportable**
- **Given** A draft for System 3 has a report classification lower than System 3's
- **When** The reporter submits, and a user allowed to see only the report's classification reads the published dataset
- **Then** The report is published. The user sees its report fields but not System 3 or its status change

**9.4 · Failure · A reportable's classification cannot be edited on a draft**
- **Given** A draft for System 3
- **When** The reporter tries to change the classification of System 3 or of its status change
- **Then** It cannot be edited

**9.5 · Empty · A unit with nothing the user may see says so**
- **Given** The user is not allowed to see the classification of any of Unit A's reportables
- **When** They open Unit A's page
- **Then** The page says there is nothing on Unit A they are allowed to see

**9.6 · In progress · A draft above the user's clearance is hidden**
- **Given** A draft for System 3 is waiting, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When** They open Unit A's page
- **Then** The System 3 draft is not shown to them

**9.7 · Reverted · A reportable is hidden once clearance is removed**
- **Given** The user was allowed to see System 3's classification, and that has been removed
- **When** They open Unit A's page again
- **Then** System 3 and its reports are no longer shown

**9.8 · Success · An allied reporter publishes a REL TO FVEY report**
- **Given** A reporter from an allied stakeholder is cleared for REL TO FVEY only and has unit permission for Unit A. Unit A's System 1 is SECRET with the REL TO FVEY caveat
- **When** They record a status change of System 1, fill in every required report field and submit
- **Then** The report's classification can be set no higher than SECRET with the REL TO FVEY caveat. The report is published, and another user cleared for REL TO FVEY only sees its report fields, System 1 and its status change

---

## Epic 10 — Record a status change

**10.1 · Success · Record a status change in the past**
- **Given** Unit A, System 1 at FMC
- **When** The reporter selects System 1, chooses NMC and a time of incident in the past, and records the status change
- **Then** The status change is recorded with System 1's classification, and a draft is made

**10.2 · Failure · A time of incident in the future is refused**
- **Given** The time of incident is later than now
- **When** The reporter records the status change
- **Then** Recording is refused with a message that the time of incident cannot be in the future. No draft is made

**10.3 · Empty · A unit with no reportables offers nothing to record**
- **Given** Unit A has no reportables
- **When** The reporter opens Unit A's page
- **Then** No reportables are listed, and no status change can be recorded

**10.4 · In progress · Only the reportable's allowed status levels are offered**
- **Given** System 2 allows FMC and NMC but no PMC, and the reporter has selected System 2
- **When** They choose the status
- **Then** Only FMC and NMC are presented

**10.5 · Success · An earlier time of incident is accepted without interruption**
- **Given** System 1 of Unit A has a published report at NMC with a time of incident of 10:00
- **When** The reporter records System 1 at PMC with a time of incident of 09:00 and submits its report, on its own or in one go (one case each)
- **Then** Nothing interrupts recording or submitting. The PMC report is published, and System 1's reported status stays NMC

**10.6 · In progress · The form explains that the latest time of incident wins**
- **Given** The reporter has opened the form to record a status change, to submit a draft's report, or to record and submit in one go (one case each)
- **When** The form is shown
- **Then** "Commands see the status with the latest time of incident. Earlier reports are kept as history." shows under the time of incident. On the form to submit a draft's report, the reportable, status and time of incident show read-only, and none of them is marked as required

---

## Epic 11 — Invalidate a report whose status change was wrong

**11.1 · Success · Invalidate a report made against the wrong system**
- **Given** Unit A published System 1 at NMC, but it was System 2 that changed. System 1's previous report was FMC
- **When** The reporter invalidates the System 1 report, then records and submits a status change of System 2 to NMC
- **Then** System 1's reported status is FMC again and System 2's is NMC. The invalidated report stays on the unit page, marked invalid, and is gone from the published reports

**11.2 · Success · Invalidate a report with the wrong time of incident**
- **Given** Unit A published System 1 at NMC with a time of incident later than the real one
- **When** The reporter invalidates it, then records and submits a status change of System 1 to NMC with the right time of incident
- **Then** System 1's reported status comes from the new report, although its time of incident is earlier than the invalidated one's

**11.3 · Success · Invalidate a report with the wrong status**
- **Given** Unit A published System 1 at NMC, but it was really at PMC
- **When** The reporter invalidates it, then records and submits a status change of System 1 to PMC with the same time of incident
- **Then** System 1's reported status is PMC. The NMC report stays on the unit page, marked invalid, and is gone from the published reports

**11.4 · Reverted · A cancelled invalidation saves nothing**
- **Given** The reporter has chosen to invalidate a report but not confirmed
- **When** They cancel
- **Then** Nothing is saved or published, and the report still counts toward reported status

**11.5 · Failure · An invalidated report cannot be corrected or invalidated again**
- **Given** A report has been invalidated
- **When** The reporter tries to correct it or invalidate it again (one case each)
- **Then** Neither is offered, and the report is unchanged

**11.6 · Empty · A reportable whose only report is invalidated returns to FMC**
- **Given** System 1's only report, at NMC, has been invalidated
- **When** Its reported status is worked out
- **Then** System 1's reported status is FMC, and nothing shows the invalidated NMC as current

**11.7 · In progress · Subscribers never see an invalidated report's versions**
- **Given** The reporter has invalidated a report but not yet submitted the right status change
- **When** A subscriber reads the published dataset
- **Then** No version of the invalidated report is there, and the reportable's reported status comes from its remaining valid reports

**11.8 · Success · The OPSCAP dashboard drops an invalidated report**
- **Given** Unit A published System 1 at FMC, then at NMC, and the NMC report has been invalidated
- **When** A reader opens the OPSCAP dashboard
- **Then** It shows System 1 at FMC, and does not show the NMC report

**11.9 · Success · An invalidation is recorded with the user and when**
- **Given** The user has unit permission for Unit A, and Unit A has a published report
- **When** They invalidate it on Unit A's page
- **Then** The invalidation is allowed, and recorded with the user who made it and when they made it

**11.10 · Failure · Invalidation refused without unit permission**
- **Given** The user has unit permission for Unit A only, and Unit B has a published report
- **When** They open Unit B's page, then send an invalidation of that report anyway, without the page's UI
- **Then** Unit B's page offers no option to invalidate. The product checks unit permission when the invalidation is made and refuses it. The report is unchanged and still counts toward reported status

**11.11 · Success · Invalidating restores the working status**
- **Given** Unit A published System 1 at FMC, then at NMC, so its working status and reported status are both NMC
- **When** The reporter invalidates the NMC report
- **Then** System 1's working status and reported status are both FMC

**11.12 · Success · Invalidated with a replacement in one step**
- **Given** Unit A published System 1 at FMC, then at NMC with a time of incident of 09:00, but System 1 was really at PMC
- **When** The reporter invalidates the NMC report and, in the same step, records System 1 at PMC with the same time of incident and submits its report
- **Then** The invalid version and the PMC report are published together. System 1's reported status goes from NMC to PMC without ever being FMC, and its working status is PMC

**11.13 · Success · Invalidate and report the right system in one step**
- **Given** Unit A published System 1 at NMC, but it was System 2 that changed. System 1's previous report was FMC
- **When** The reporter invalidates the System 1 report and, in the same step, records System 2 at NMC and submits its report
- **Then** Both are published together. System 1's reported status is FMC and System 2's is NMC

**11.14 · Failure · A replacement that fails leaves the report valid**
- **Given** Unit A has a published report of System 1 at NMC
- **When** The reporter invalidates it with a replacement whose status reason is empty, whose time of incident is in the future, or as a user without unit permission for Unit A (one case each)
- **Then** Nothing is saved or published. The NMC report is not invalidated and still counts toward reported status

**11.15 · Reverted · A cancelled replacement saves nothing**
- **Given** The reporter has chosen to invalidate a report with a replacement and filled in the replacement, but not confirmed
- **When** They cancel
- **Then** Nothing is saved or published, and the report still counts toward reported status

**11.16 · In progress · Subscribers see the old report while a replacement is filled in**
- **Given** The reporter is filling in a replacement for a report of System 1 at NMC and has not confirmed
- **When** A subscriber reads the published dataset
- **Then** The NMC report is still valid and gives System 1's reported status. Nothing about the replacement is published

**11.17 · Success · A replacement starts with the wrong report's values**
- **Given** Unit A published System 1 at NMC with a time of incident of 09:00, a status reason, a mission impact, actions taken, an ETRO and a classification
- **When** The reporter chooses to invalidate it with a replacement
- **Then** The replacement shows System 1, NMC, 09:00 and each of the report's field values, ready to change

**11.18 · Success · A replacement at FMC drops the ETRO**
- **Given** Unit A published System 1 at NMC with an ETRO, but System 1 was really at FMC
- **When** The reporter invalidates it with a replacement, changes only the status to FMC, and confirms
- **Then** The replacement is published at FMC with no ETRO, and every other report field keeps the wrong report's value

---

## Epic 12 — See every version of a report

**12.1 · Success · A report's versions are listed newest first**
- **Given** A report in Unit A's history has been corrected twice
- **When** The reporter selects it
- **Then** Three versions are listed newest submission first, each with its report fields, reporter and submission time, and the latest is marked as the one subscribers see

**12.2 · Success · The invalidation is listed as the latest version**
- **Given** A report in Unit A's history has been invalidated
- **When** The reporter selects it
- **Then** The invalidation is listed first, as the latest version, with every earlier version below it

**12.3 · Empty · An uncorrected report has one version**
- **Given** A report has never been corrected
- **When** The reporter selects it
- **Then** One version is listed, and the report says it has not been corrected

**12.4 · Failure · Versions that cannot load say so**
- **Given** A report's versions cannot be loaded
- **When** The reporter selects it
- **Then** They are told the versions could not be loaded. Nothing is shown as if the report had only one version

**12.5 · In progress · Versions shown as loading while they load**
- **Given** A report's versions are still loading
- **When** The reporter is waiting
- **Then** They are shown as loading

**12.6 · Success · Versions use the same field labels as the published dataset**
- **Given** User 2 submitted a report in Unit A's history, and User 3 later corrected it
- **When** The reporter selects it
- **Then** The correction shows User 3 under *Submitted By* and the first version shows User 2, each with its own submission time under *Updated At*. The report shows its status under *Status*, and the status change shows its own status, also under *Status*, and the user who recorded it under *Status Changed By*. No label reads *Created By*, *Updated By* or *Reported Status*

---

## Epic 17 — See how long a draft has been waiting

**17.1 · Success · A draft shows the time since its time of incident**
- **Given** A draft has a time of incident in the past
- **When** The reporter opens it
- **Then** It shows the time elapsed since the time of incident

**17.2 · In progress · The elapsed time counts up without a reload**
- **Given** The reporter has a draft open
- **When** Time passes
- **Then** The elapsed time goes up without a page reload

**17.3 · Failure · The elapsed time uses the product's clock**
- **Given** The reporter's device clock is wrong
- **When** The reporter opens a draft
- **Then** The elapsed time is worked out from the product's clock, not the device's

**17.4 · Empty · No elapsed time without drafts**
- **Given** Unit A has no drafts
- **When** The reporter opens Unit A's page
- **Then** No elapsed time is shown

---

## Epic 18 — Show me how to fix a wrong status change on a draft

**18.1 · Success · Changing a locked draft field points to dismiss and re-record**
- **Given** A draft for a status change of System 1 to NMC
- **When** The reporter tries to change its reportable, status or time of incident (one case each)
- **Then** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with Unit A and the time

**18.2 · In progress · Warned that report fields won't carry over**
- **Given** The reporter has filled in some report fields on the draft
- **When** They choose to dismiss it from the guidance
- **Then** They are warned that the report fields won't carry over before the draft is dismissed

**18.3 · Reverted · Closing the guidance leaves the draft unchanged**
- **Given** The guidance is showing
- **When** The reporter closes it
- **Then** The draft is unchanged

**18.4 · Failure · No guidance without unit permission**
- **Given** The user has no unit permission for Unit A
- **When** They view one of Unit A's drafts
- **Then** No guidance or UI to change data is offered (see Epic 6, *Change only the units I have permission for*)

**18.5 · Empty · No guidance when editing report fields**
- **Given** The reporter changes only report fields on the draft
- **When** They edit them
- **Then** No guidance is shown

---

## Epic 19 — Link a status change to the change that caused it

**19.1 · Success · An OPSCAP report links to the SYSCAP change that caused it**
- **Given** Unit A has submitted a report of System 1 at NMC, and its OPSCAP reportable drops to PMC because of it
- **When** The reporter records the OPSCAP change with System 1's change as its cause, and submits its report
- **Then** The OPSCAP report is published with a link to System 1's status change

**19.2 · Failure · Only the unit's own status changes are offered as a cause**
- **Given** Unit A and Unit B both have submitted reports
- **When** The reporter chooses a cause for a status change of Unit A
- **Then** Only Unit A's status changes are offered

**19.3 · In progress · A draft status change isn't offered as a cause**
- **Given** System 1's status change is still a draft
- **When** The reporter chooses a cause for the OPSCAP change
- **Then** System 1's change is not offered until its report is submitted

**19.4 · Reverted · Removing a cause keeps the report fields**
- **Given** The reporter has chosen System 1's change as the cause of the OPSCAP change, before submitting
- **When** They remove the cause
- **Then** The OPSCAP draft has no cause and keeps its report fields

**19.5 · Empty · No cause offered without submitted reports**
- **Given** Unit A has no submitted reports
- **When** The reporter records a status change
- **Then** No cause is offered, and the change is recorded without one

---

## Epic 20 — Get a draft from a system's own status

**20.1 · Success · A system's own status change makes a draft**
- **Given** System 1 of Unit A reports its own status, and goes from FMC to NMC
- **When** The product receives the change
- **Then** A draft for System 1 at NMC is made, with the time of incident System 1 reported. Nothing is published

**20.6 · Success · The system's fault description fills in the status reason**
- **Given** System 1's own data holds a description of its fault, which the product owner has matched to the status reason
- **When** The product receives a change from FMC to NMC, and the reporter opens its draft
- **Then** The status reason is filled in with the fault description, and the reporter may change it. Every other report field is empty

**20.7 · Success · A system's change also drafts the job aid's calculated status**
- **Given** System 1 of Unit A reports its own status, and Unit A's job aid gives System 3 NMC when System 1 is NMC
- **When** The product receives System 1's change from FMC to NMC
- **Then** A draft for System 1 at NMC is made, and a draft for System 3 at its calculated status, NMC. Nothing is published until the reporter submits each

**20.2 · Failure · A status the system doesn't allow makes no draft**
- **Given** System 1 reports a status it does not allow
- **When** The product receives it
- **Then** No draft is made, and the product team is notified

**20.3 · In progress · A second system-reported change makes a second draft**
- **Given** A draft from System 1 is waiting
- **When** System 1 reports another change
- **Then** A second draft is made. Each is submitted or dismissed on its own

**20.4 · Reverted · A false positive from a system is dismissed**
- **Given** A draft from System 1 is waiting, and the change was a false positive
- **When** The reporter dismisses it
- **Then** Nothing is published, and System 1's reported status is unchanged

**20.5 · Empty · A system that doesn't report itself is recorded by hand**
- **Given** System 2 does not report its own status
- **When** Its status changes
- **Then** No draft is made. The reporter records the change by hand (see Epic 10, *Record a status change*)

---

## Epic 21 — Say why I invalidated a report

**21.1 · Success · An invalidation is published with its reason**
- **Given** Unit A published System 1 at NMC, but it was System 2 that changed
- **When** The reporter invalidates the report with the reason "Reported against the wrong system" and confirms
- **Then** The invalid version is published with the reason

**21.2 · Failure · Invalidation blocked without a reason**
- **Given** The reporter has chosen to invalidate a report and left the reason empty
- **When** They confirm
- **Then** Invalidation is blocked and the reason is asked for. Nothing is published

**21.3 · In progress · An unconfirmed reason isn't published**
- **Given** The reporter has typed a reason but not confirmed
- **When** A subscriber reads the published dataset
- **Then** The report still counts toward reported status, and no reason is shown

**21.4 · Reverted · A cancelled reason saves nothing**
- **Given** The reporter has typed a reason
- **When** They cancel
- **Then** Nothing is saved or published, and the report still counts toward reported status

**21.5 · Empty · A report never invalidated has no reason**
- **Given** A report has never been invalidated
- **When** A subscriber reads it
- **Then** It has no invalidation reason

---

## Epic 23 — Keep each unit's list of systems as data, not code

**23.1 · Success · A system added as data is offered without code**
- **Given** Unit A gains System 4, which allows FMC and NMC
- **When** The product team adds System 4 to Unit A, with its status levels and classification, in the data, releases the change, and the reporter then records a status change
- **Then** System 4 is offered, with only FMC and NMC, and no code was changed

**23.2 · Success · A status level removed in the data is no longer offered**
- **Given** System 1 no longer allows PMC
- **When** The product team removes PMC from System 1 in the data
- **Then** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**23.3 · Failure · A reportable saved without status levels or classification is refused**
- **Given** A reportable for Unit C without status levels or a classification (one case each)
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.4 · Failure · Only the product team may change reportables**
- **Given** A user who is not on the product team
- **When** They try to change Unit C's reportables in the data
- **Then** The change is refused, and Unit C's page is unchanged

**23.5 · In progress · Adding a system leaves waiting drafts unchanged**
- **Given** The reporter has a draft for System 1 waiting
- **When** The product team adds System 4 to Unit A
- **Then** The draft is unchanged, and System 4 is offered for the next status change

**23.6 · Reverted · A retired system keeps its reports**
- **Given** System 4 has published reports
- **When** The product team retires it
- **Then** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**23.7 · Empty · A unit with no reportables in the data**
- **Given** Unit B has no reportables
- **When** The product team opens Unit B in the data
- **Then** Unit B holds no reportables, and its page lists none

**23.9 · Success · The unit page lists reportables in their order**
- **Given** Unit C's page lists System 5 above System 6, and the reporter has a draft for System 5 waiting
- **When** The product team moves System 6 above System 5 in the data, and releases the change
- **Then** Unit C's page lists System 6 above System 5. The draft and every report are unchanged, and nothing in the published dataset changes

**23.8 · Success · A unit added as data gets a generated page**
- **Given** Unit C is added in the data with System 5, which allows FMC and NMC, and the change is released
- **When** A reporter with unit permission for Unit C opens the product
- **Then** Unit C has a unit page, generated from its data, listing System 5, and they can record a status change of it

**23.10 · Success · A unit moved from code into data keeps its page and reports**
- **Given** Unit A is in the product's code, with a page built for it listing System 1 above System 2, a draft for System 1 waiting, and published reports
- **When** The product team moves Unit A into the data, and releases the change
- **Then** Unit A's page is generated from its data, and lists System 1 above System 2, with the status levels each allowed before. The draft, the history and every report are unchanged, and nothing in the published dataset changes

**23.11 · Success · A reclassified system reclassifies its status changes, not its reports**
- **Given** System 1 is classified SECRET with the NOFORN caveat, and has earlier status changes and published reports, one of them classified lower than System 1
- **When** The product team changes System 1's classification to SECRET with the REL TO FVEY caveat in the data, and releases the change
- **Then** System 1 and each of its earlier status changes show SECRET with the REL TO FVEY caveat. Each report keeps the classification its reporter gave it

**23.12 · Success · OPSCAP defaults to Function and SYSCAP to System**
- **Given** The product team enters Capability 1 for Unit C as OPSCAP and System 5 as SYSCAP, and gives neither a type
- **When** They save them in the data
- **Then** Capability 1 is a Function and System 5 is a System

**23.13 · Success · The unit page splits OPSCAP above SYSCAP**
- **Given** Unit C has Mission 1 and Function 1, which are OPSCAP, and System 5 and Subsystem 1, which are SYSCAP, and the change is released
- **When** A reporter with unit permission for Unit C opens its page
- **Then** The top half, labelled OPSCAP, lists Mission 1 and Function 1. The bottom half, labelled SYSCAP, lists System 5 and Subsystem 1. Each half lists its reportables in the order the data gives, and the reporter can record a status change of each

**23.14 · Failure · A reportable that is neither OPSCAP nor SYSCAP is refused**
- **Given** A reportable for Unit C that is neither OPSCAP nor SYSCAP
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.15 · Empty · An empty OPSCAP or SYSCAP half says the unit has none**
- **Given** Unit C has SYSCAP reportables but no OPSCAP reportable, or OPSCAP reportables but no SYSCAP reportable (one case each)
- **When** A reporter with unit permission for Unit C opens its page
- **Then** The empty half says Unit C has none, and the other half lists its reportables

**23.16 · In progress · Changing a system's type keeps its place and drafts**
- **Given** The reporter has a draft for System 5 waiting
- **When** The product team changes System 5 from a System to a Subsystem, and releases the change
- **Then** System 5 is still listed in the bottom half, at its place. The draft and every report are unchanged

**23.17 · Reverted · A system's type changed back keeps its reports**
- **Given** The product team changed System 5 from a System to a Subsystem, and System 5 has published reports
- **When** They change it back to a System, and release the change
- **Then** System 5 is a System again, in the bottom half at its place. Its reports are unchanged

---

## Epic 24 — Tell the team that runs the product when something is wrong

**24.1 · Success · A problem recorded with its unit and page**
- **Given** The reporter is on Unit A's page, and System 4 is missing
- **When** They report the problem "System 4 is missing"
- **Then** The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified

**24.3 · Failure · A problem without a description is refused**
- **Given** The reporter has left the description empty
- **When** They send the problem
- **Then** Sending is refused and the description is asked for. Nothing is recorded

**24.7 · Success · Any signed-in reporter can send a problem**
- **Given** A signed-in reporter, whatever groups they hold in the shared identity service
- **When** They send the problem "System 4 is missing" from Unit A's page
- **Then** The problem is recorded and the product team is notified. No message says "The values for these parameters are invalid: Group"

**24.8 · In progress · A problem closed unsent records nothing**
- **Given** The reporter has typed "System 4 is missing" into "Report Issue" on Unit A's page, and not sent it
- **When** They close the form
- **Then** Nothing is recorded, and the product team is not notified

**24.9 · Empty · No problems waiting**
- **Given** No reporter has sent a problem
- **When** The product team opens its notifications
- **Then** No problem is waiting

---

## Epic 26 — Get the problems I report fixed after handoff

**26.1 · Success · The product team fixes a missing system from the triage guide**
- **Given** After handoff, a reporter reports "System 4 is missing"
- **When** The product team follows the triage guide from the notification
- **Then** They add System 4 as data, with Warp Core's own data tools (see Epic 23, *Keep each unit's list of systems as data, not code*), and mark the problem fixed, without Rise8. The reporter sees it fixed

**26.2 · Failure · The triage guide passes identity problems to their owners**
- **Given** A reported problem is a permission the shared identity service refuses
- **When** The product team looks it up in the triage guide
- **Then** The guide names the identity service's owners to pass it to, and the problem stays open until they fix it

**26.3 · Failure · The triage guide gives a safe fix instead of editing published data**
- **Given** The quickest fix for a problem would change a submitted version or a field of the published dataset
- **When** The product team checks the triage guide
- **Then** The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field

**26.4 · In progress · Fixes during the handover are recorded**
- **Given** During the handover period, a reporter reports a problem
- **When** Rise8 and the product team fix it together
- **Then** The fix is recorded with when it was fixed and whether the product team could have made it alone, and the triage guide gains an entry if it had none

**26.5 · Reverted · A broken fix is undone from Warp Core's change history**
- **Given** The product team's fix breaks Unit A's page
- **When** They undo it from the change history in Warp Core
- **Then** Unit A's page is as it was before the fix, and the problem shows as open again

**26.6 · Empty · The triage guide names who takes unknown problems**
- **Given** A problem of a kind the triage guide has no entry for
- **When** The product team looks it up
- **Then** The guide names who to pass unknown problems to, and the team adds an entry once it is fixed

**26.7 · Success · The map names the Warp Core resource behind each part of the page**
- **Given** Unit A's page shows its reportables, its drafts and the feedback tool
- **When** The product team looks each of them up in the map
- **Then** Each has an entry naming the Warp Core resource behind it and what that resource does

**26.8 · Success · The new team can edit, see and get notified before handoff**
- **Given** The product owner has named Team B to take over the product, and Team B is cleared for every classification of Unit A's reportables
- **When** Before handoff, each member of Team B opens Unit A's page, and a reporter sends a problem and a submission fails
- **Then** Each member can edit the product, sees every reportable of Unit A, and receives the problem notification and the failed-submission notification

**26.9 · Failure · The triage guide names who fixes problems that need code**
- **Given** A reported problem whose fix needs code
- **When** The product team looks it up in the triage guide
- **Then** The guide says the fix needs code and names the owner of that part from the escalation list, and the problem stays open until they fix it

**26.10 · Success · The app directory links to every copy of an app**
- **Given** The directory lists App 1, with copies in Dev, Staging and Prod on NIPR and on SIPR
- **When** A member of the product team who didn't build App 1 looks in the directory for its copy in SIPR Staging
- **Then** The directory links to that copy, and to each of App 1's other copies

---

## Epic 27 — See the drafts I left waiting

Unless a case says otherwise, the user is in the feature flag's group.

**27.1 · Success · A stale draft is shown above the list**
- **Given** Unit A has a stale draft for System 1 and a newer draft for System 2
- **When** The reporter opens Unit A's page
- **Then** The System 1 draft is shown above the list as stale, and the list still shows System 2 first

**27.2 · Success · The collapsed list counts stale drafts**
- **Given** Unit A has three stale drafts, and its list of drafts is collapsed
- **When** The reporter opens Unit A's page
- **Then** The collapsed list says three drafts are stale

**27.3 · In progress · A draft not yet stale stays in the list**
- **Given** A draft for System 1 has not yet waited long enough to be stale
- **When** The reporter opens Unit A's page
- **Then** It is shown only in the list, not as stale

**27.4 · Failure · A stale draft above the user's clearance is neither shown nor counted**
- **Given** Unit A has a stale draft for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When** They open Unit A's page
- **Then** The System 3 draft is neither shown nor counted

**27.5 · Success · A submitted stale draft stops showing as stale**
- **Given** Unit A has a stale draft for System 1
- **When** The reporter submits it
- **Then** The report is published, and the draft is no longer shown or counted as stale

**27.6 · Reverted · A dismissed stale draft stops showing as stale**
- **Given** Unit A has a stale draft for System 1
- **When** The reporter dismisses it
- **Then** Nothing is published, and the draft is no longer shown or counted as stale

**27.7 · Empty · No stale drafts shown when none are stale**
- **Given** Unit A has drafts, none of them stale
- **When** The reporter opens Unit A's page
- **Then** Nothing is shown above the list, and the collapsed list shows no stale count

**27.8 · Success · Units outside the feature flag see no stale drafts**
- **Given** Unit C has a stale draft for System 1, and its reporter is not in the feature flag's group
- **When** The reporter opens Unit C's page
- **Then** Nothing is shown above the list, the collapsed list shows no stale count, and the list shows the draft as today

**27.9 · Failure · The page falls back quietly when the feature flag can't be checked**
- **Given** Unit A has a stale draft for System 1, and the product cannot check whether its reporter is in the feature flag's group
- **When** The reporter opens Unit A's page
- **Then** The page shows as it does for a user outside the group, with no error

**27.10 · Success · Every unit sees stale drafts once the feature flag is removed**
- **Given** The feature flag has been removed, and Unit C has a stale draft for System 1. Its reporter was never in the flag's group
- **When** The reporter opens Unit C's page
- **Then** The System 1 draft is shown above the list as stale, and counted while the list is collapsed

**27.11 · Success · The stale-draft dashboard shows each unit's typical time to submit**
- **Given** In one week, Unit A's reporters first submitted three reports 2, 4 and 30 minutes after recording their status changes. Unit A is in the feature flag's group and Unit C is not
- **When** The product team opens the stale-draft dashboard
- **Then** It shows Unit A that week with 3 reports and a typical time of 4 minutes, under the group, and Unit C under the units outside the group

**27.12 · In progress · The stale-draft dashboard counts only first submissions**
- **Given** In one week, Unit A has a report first submitted 3 minutes after its status change and corrected later, a draft not yet submitted, and a dismissed draft
- **When** The product team opens the stale-draft dashboard
- **Then** It shows Unit A that week with 1 report and a typical time of 3 minutes. The correction, the waiting draft and the dismissed draft aren't counted

**27.13 · Success · The reporter dashboard lists units by typical time, with their reporters**
- **Given** In the period, Unit A's reports took a typical 3 hours from the time of incident to first submission, and Unit B's 10 minutes. User 1 and User 2 submitted Unit A's reports. Warp Core's directory holds an email address for User 1 and none for User 2
- **When** The product team opens the reporter dashboard for that period
- **Then** It lists Unit A above Unit B, each with its typical time. Under Unit A it lists User 1 with their email address and User 2 with their name only, each with how many status changes and reports they recorded or submitted, and the date of their last

**27.14 · Failure · Reporters inactive in the period aren't listed**
- **Given** User 3 has unit permission for Unit A, but last recorded a status change for it before the period
- **When** The product team opens the reporter dashboard for that period
- **Then** User 3 isn't listed under Unit A

**27.15 · Empty · Units with no status change in the period aren't listed**
- **Given** Unit C recorded no status change in the period
- **When** The product team opens the reporter dashboard for that period
- **Then** Unit C isn't listed

**27.16 · In progress · A unit with only waiting drafts is listed last**
- **Given** In the period, User 5 recorded Unit D's only status change, and its draft is still waiting
- **When** The product team opens the reporter dashboard for that period
- **Then** It lists Unit D after every unit with a typical time, with no typical time of its own, and lists User 5 under it

---

## Epic 28 — Report an incident's status changes together

**28.1 · Success · Record one status change for several reportables**
- **Given** Unit A, System 1 and System 2 at FMC
- **When** The reporter selects both, chooses NMC and one time of incident in the past, and records
- **Then** Two status changes are recorded, each with its own reportable's classification, and each drafts its own report

**28.2 · Success · Submit several drafts at once**
- **Given** Unit A has drafts for System 1 and System 2
- **When** The reporter selects both, fills in every required report field once, and submits
- **Then** Each report appears in the published dataset once, on its own, with the same report field values. The two differ only in their reportable, and nothing groups them

**28.3 · Failure · Several status changes refused with a time of incident in the future**
- **Given** The reporter has selected System 1 and System 2, and the time of incident is later than now
- **When** They record
- **Then** Recording is refused with a message that the time of incident cannot be in the future. No draft is made for either

**28.4 · In progress · Only status levels every selected reportable allows are offered**
- **Given** System 1 allows FMC, PMC and NMC, System 2 allows FMC and NMC, and the reporter has selected both
- **When** They choose the status
- **Then** Only FMC and NMC are presented

**28.5 · Reverted · A deselected draft stays unpublished**
- **Given** The reporter has selected the drafts for System 1 and System 2
- **When** They deselect System 2's draft and submit
- **Then** Only the System 1 report is published. The System 2 draft stays unpublished

**28.6 · Empty · Nothing to record until a reportable is selected**
- **Given** The reporter has selected no reportables
- **When** They try to record a status change
- **Then** Nothing can be recorded until a reportable is selected

**28.7 · Failure · Several drafts blocked while the status reason is empty**
- **Given** The reporter has selected the drafts for System 1 and System 2 and left the status reason empty
- **When** They submit
- **Then** Submission is blocked and the status reason is named. Neither report is published

**28.8 · Success · Record and submit several status changes in one go**
- **Given** Unit A, System 1 and System 2 at FMC
- **When** The reporter selects both, chooses NMC and one time of incident in the past, fills in every required report field once, and records and submits in one go
- **Then** Two status changes are recorded, each with its own reportable's classification, and each report appears in the published dataset once, on its own, with the same status, time of incident and report field values. No draft is made

**28.9 · Failure · In one go blocked while the status reason is empty**
- **Given** The reporter has selected System 1 and System 2 to record and submit in one go, and left the status reason empty
- **When** They submit
- **Then** Submission is blocked and the status reason is named. Neither report is published

**28.10 · Failure · In one go refused with a time of incident in the future**
- **Given** The reporter has selected System 1 and System 2 to record and submit in one go, and the time of incident is later than now
- **When** They submit
- **Then** It is refused with a message that the time of incident cannot be in the future. Neither report is published

---

## Epic 29 — Default my report's classification to its reportable's

**29.1 · Success · A draft's report classification starts at its reportable's**
- **Given** System 3 of Unit A
- **When** The reporter records a status change of System 3, which drafts its report
- **Then** The draft's report classification is already set to System 3's

**29.2 · Success · A report may be classified lower than its reportable**
- **Given** A draft for System 3 with the report classification at System 3's
- **When** The reporter changes the report classification to one lower than System 3's and submits
- **Then** The report is published with its own classification, and its status change keeps System 3's

**29.3 · Failure · The report classification starts empty when it can't load**
- **Given** System 3's classification cannot be loaded
- **When** The reporter opens the draft's report fields
- **Then** The report classification starts empty, and the draft says it could not load System 3's classification. It never starts at any other classification

**29.4 · Empty · Drafts with different classifications start empty**
- **Given** The reporter has selected drafts for System 1 and System 3, and they have different classifications
- **When** They open the report fields to fill them in once
- **Then** The report classification starts empty

**29.5 · In progress · Drafts sharing a classification start at it**
- **Given** The reporter has selected drafts for System 1 and System 2, and they share one classification
- **When** They open the report fields to fill them in once
- **Then** The report classification is already set to that classification

**29.6 · Reverted · Changing the report classification back keeps the other fields**
- **Given** The reporter has changed the report classification of System 3's draft to one lower than System 3's
- **When** They change it back to System 3's
- **Then** The report classification is System 3's, and the draft keeps its other report fields

---

## Epic 30 — Get a failed submission fixed without reporting it

**30.1 · Success · The product team notified of a failed submission, on its own or with other drafts**
- **Given** Every required report field filled in for System 1 of Unit A
- **When** The reporter submits its draft on its own, or submits it with System 2's draft at once (one case each), and saving a report fails
- **Then** The product team is notified that a submission failed, and when

**30.2 · Success · The product team notified of a failed correction**
- **Given** A published report for System 1 of Unit A
- **When** The reporter submits a correction, and saving it fails
- **Then** The product team is notified that a correction failed, and when

**30.3 · Failure · No notification when a future time of incident is refused**
- **Given** The time of incident is later than now
- **When** The reporter records a status change on its own, or records it and submits its report in one go (one case each), and it is refused (see cases 10.2 and 28.10)
- **Then** The product team is not notified

**30.4 · Failure · No notification when recording fails for another reason**
- **Given** Recording a status change fails for another reason
- **When** The reporter records it on its own, or records it and submits its report in one go (one case each)
- **Then** The product team is not notified. The feedback tool is still offered on Unit A's page

**30.5 · In progress · No notification while saving is under way**
- **Given** The reporter has submitted a draft, and saving it has not finished
- **When** The product waits for it
- **Then** No notification is sent

**30.6 · Empty · No notification when every save succeeds**
- **Given** Every submission and correction on Unit A succeeds
- **When** The reporter submits and corrects reports
- **Then** The product team gets no notification

**30.7 · Failure · No notification when recording and submitting in one go fails**
- **Given** Every required report field filled in for System 1 and System 2 of Unit A, and a time of incident in the past
- **When** The reporter records both and submits their reports in one go, and saving a report fails
- **Then** The product team is not notified

**30.8 · Success · The test squad's flag makes a submission fail and notify**
- **Given** The test squad's feature flag is on, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits its draft on its own, or submits it with System 2's draft at once (one case each)
- **Then** Saving the report fails, nothing reaches the published dataset, and the product team is notified that a submission failed, and when

**30.9 · Failure · The test squad's flag doesn't affect real units**
- **Given** The test squad's feature flag is on
- **When** A reporter at Unit A records a status change of System 1, then submits its draft on its own, or with System 2's draft at once (one case each)
- **Then** The status change is recorded, each report is saved and published as usual, and the product team is not notified

**30.10 · Failure · No forced failure when the test squad's flag can't be checked**
- **Given** Every required report field is filled in for System 1 of the test squad, and the product cannot check whether the test squad's feature flag is on
- **When** A member of the product team submits its draft
- **Then** The report is saved and published as usual, and the product team is not notified

**30.11 · Reverted · No forced failure once the test squad's flag is off**
- **Given** The test squad's feature flag was on and has been turned off, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits its draft
- **Then** The report is saved and published as usual, and the product team is not notified

---

## Epic 31 — Keep reports reaching my command's network

**31.1 · Success · Each network's dashboard shows activity by command**
- **Given** Command 1 has tactical control of Unit A and Unit B, and both units' reports have reached the published dataset on both networks within the short window
- **When** The product team opens each network's dashboard
- **Then** Each shows the activity of both units under Command 1, in the short and the long window

**31.2 · Failure · Reports that stop reaching Top Secret show as a gap**
- **Given** Reports for Command 1 are published on Warp Core Secret but stop reaching Warp Core Top Secret
- **When** The product team opens both dashboards
- **Then** Warp Core Secret shows Command 1's activity, and Warp Core Top Secret shows none for Command 1 in the short window, so the stop can be seen

**31.3 · Empty · No reports shows no activity, not an error**
- **Given** No reports were published in the long window
- **When** The product team opens a dashboard
- **Then** It shows no activity in either window, not an error

**31.4 · In progress · Recovery shows clearly in the short window**
- **Given** Reports for Command 1 reach Warp Core Top Secret again after a stop
- **When** The product team opens its dashboard
- **Then** Both windows show Command 1's activity again. The short window shows only activity since the recovery, while the long window mixes it with the gap, so the recovery is clear in the short window and less conclusive in the long one

---

## Epic 32 — Get the status of every operational unit presented to or retained by my command

**32.1 · Success · A new unit reports and shows on the activity dashboards**
- **Given** Unit C is not in the product. Command 1 has tactical control of it, and it has System 5, which allows FMC and NMC
- **When** The product team adds Unit C with System 5 and Command 1, and a reporter with unit permission for Unit C records and submits a status change of System 5
- **Then** The report appears in the published dataset, and each network's activity dashboard shows Unit C's activity under Command 1

**32.2 · Failure · Only the product team may add a unit**
- **Given** A user who is not on the product team
- **When** They try to add a unit in the data
- **Then** No change is offered, and a unit added anyway is refused

**32.3 · In progress · A new unit is view-only until permission is given**
- **Given** Unit C has been added, and a user has no unit permission for it yet
- **When** They open Unit C's page
- **Then** The page is read-only. Its title ends "(View Only)", and its banner says they may not change Unit C's data and that Unit C's unit administrators can give them unit permission

**32.4 · Empty · A new unit with no reportables**
- **Given** Unit C has been added with no reportables
- **When** A reporter with unit permission for Unit C opens its page
- **Then** No reportables are listed, and no status change can be recorded

**32.5 · Reverted · A retired unit keeps its reports**
- **Given** Unit C has published reports, and it stops reporting through the product
- **When** The product team retires Unit C
- **Then** Unit C is no longer offered for new status changes. Its reports stay in its history and in the published dataset

**32.6 · Success · Maven subscribers see the same report as Warp Core Secret**
- **Given** Unit A has published a report for System 1 at NMC with every required report field
- **When** A subscriber on Maven Secret or Maven Top Secret (one case each) reads the published dataset
- **Then** They see System 1 at NMC, and the report with its status reason, mission impact, actions taken, ETRO and submission time, the same as on Warp Core Secret

**32.7 · Success · Maven subscribers see every version of a corrected report**
- **Given** A report of Unit A has been corrected twice
- **When** A subscriber on Maven Secret or Maven Top Secret (one case each) reads it
- **Then** All three versions are there in order, and the latest is marked as the one subscribers see

**32.8 · Success · Maven subscribers get the reported status from the later status change**
- **Given** Unit A published two reports for System 1 with the same time of incident, and the second one's status change was recorded later
- **When** A subscriber on Maven Secret or Maven Top Secret (one case each) reads the published dataset
- **Then** Both reports are there, and System 1's reported status comes from the one recorded later

**32.9 · Failure · Maven hides a reportable above the user's clearance**
- **Given** A user on Maven Secret or Maven Top Secret (one case each) is not allowed to see System 3's classification, and System 3's reports have its classification
- **When** They read the published dataset there
- **Then** System 3, its status changes and its reports are not shown

**32.10 · Failure · Maven shows a lower-classified report without its reportable**
- **Given** A report for System 3 is classified lower than System 3, and a user on Maven Secret or Maven Top Secret (one case each) is allowed to see only the report's classification
- **When** They read the published dataset there
- **Then** They see its report fields but not System 3 or its status change

**32.11 · In progress · Maven shows nothing of a waiting draft**
- **Given** Unit A has a draft for System 2 waiting
- **When** A subscriber on Maven Secret or Maven Top Secret (one case each) reads the published dataset
- **Then** Nothing of the draft is there, and System 2's reported status comes from its last published report

**32.12 · Empty · Maven shows no reports for a unit that never reported**
- **Given** Unit B has never reported
- **When** A subscriber on Maven Secret or Maven Top Secret (one case each) reads Unit B's reports
- **Then** They find none, and no error

**32.13 · Success · A new unit appears on the OPSCAP dashboard**
- **Given** Unit C has been added, and has published a report for System 5 at NMC
- **When** A user allowed to see System 5 opens the OPSCAP dashboard on Warp Core Secret or Warp Core Top Secret (one case each)
- **Then** They see Unit C with System 5 at NMC, beside the units already there

---

## Epic 33 — See 2 NWS's status now it is released to allies

**33.1 · Success · A reportable released to FVEY is seen by allied users**
- **Given** Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat
- **Then** A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's

**33.3 · Failure · A NOFORN report on a released reportable hides its fields**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset
- **Then** They see System 1 and its status change, but not the report fields

**33.4 · In progress · A draft recorded before release takes the new classification**
- **Given** A draft for Unit A's System 1 was recorded before the change
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat
- **Then** Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields

**33.5 · Empty · A released reportable with no status changes shows nothing**
- **Given** Unit A's System 2 has never had a status change
- **When** The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset
- **Then** There is no status change or report of System 2 for them to see

**33.6 · Success · Release reclassifies earlier status changes, not their reports**
- **Given** Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat
- **Then** Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's reported status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields

**33.7 · Success · The test squad's system is released alongside and stays closed**
- **Given** The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The product team changes System 9 to SECRET with the REL TO FVEY caveat
- **Then** System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team

**33.8 · Success · Units the order doesn't name stay NOFORN**
- **Given** Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B
- **When** The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat
- **Then** System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees neither System 3 nor its status changes

**33.9 · Reverted · Release undone restores NOFORN everywhere**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat, and has status changes from before and after the change
- **When** The product team changes System 1 back to SECRET with the NOFORN caveat
- **Then** System 1 and every one of its status changes carry the NOFORN caveat again, so a user from an allied stakeholder sees neither. Each report keeps its own classification and every version is unchanged

---

## Epic 34 — Get changes to the product without waiting on manual testing

**34.1 · Success · The end-to-end tests run and list every covered workflow**
- **Given** A change on the copy of the product on NIPR that leaves every covered workflow working
- **When** The product team runs the end-to-end tests as part of checking the change, and the person who signs off the change reads the result
- **Then** The result lists every covered workflow, with the case it checks, as run and passed: one status change recorded, making its draft (case 10.1); one draft submitted (case 1.1); several status changes recorded at once (case 28.1); several drafts submitted at once (case 28.2); several status changes recorded and their reports submitted in one go (case 28.8); a published report corrected (case 8.1). The person signing off checks that each of these is still listed and its test still runs that workflow the way a reporter would, not only that the run passed. A run that passes without one of them is not a pass

**34.2 · Failure · The end-to-end tests fail and name a broken workflow**
- **Given** A change that stops a draft from being submitted
- **When** The product team runs the end-to-end tests
- **Then** They fail and name the workflow that broke, and the change does not reach reporters until it is fixed

**34.3 · Success · The end-to-end tests give the same results on a government machine**
- **Given** The end-to-end tests on a government-furnished Windows machine
- **When** The product team runs them there on the same change as on its own machines
- **Then** They give the same results

**34.4 · In progress · A partial end-to-end run isn't shown as passed**
- **Given** A run of the end-to-end tests has checked some of the covered workflows but not all
- **When** The product team reads its result
- **Then** The run is not shown as passed until every covered workflow has been checked

**34.5 · Empty · The end-to-end tests make their own placeholder data**
- **Given** Unit A on NIPR has no drafts and no published reports
- **When** The product team runs the end-to-end tests
- **Then** They make, from placeholder data, the status changes, drafts and reports each workflow needs, and pass

**34.6 · Empty · The end-to-end tests pass with no reports on the dashboard**
- **Given** Unit A on NIPR has a status change recorded and its draft not yet submitted, and no published reports
- **When** The product team runs the end-to-end tests
- **Then** They open the OPSCAP dashboard on the NIPR copy, find no report from Unit A in its list, and pass

**34.7 · Success · The end-to-end tests check the OPSCAP dashboard's list of reports**
- **Given** A change on the copy of the product on NIPR that leaves the OPSCAP dashboard's list of reports working
- **When** The product team runs the end-to-end tests
- **Then** A draft they submit is listed once on the dashboard. After they correct it twice, it is listed once, at its third version (case 8.11). Every report state they publish is one of the three

**34.8 · Failure · The end-to-end tests catch a broken dashboard list or report state**
- **Given** A change that drops a corrected report from the OPSCAP dashboard's list, or that publishes a report state other than the three (one case each)
- **When** The product team runs the end-to-end tests
- **Then** They fail and name what broke, and the change does not reach reporters until it is fixed

---

## Epic 37 — See which part of a system is broken

**37.1 · Success · A SYSCAP report names its broken part**
- **Given** System 1 of Unit A is SYSCAP, with Part 1 and Part 2 on its list, and a draft sets it to NMC
- **When** The reporter chooses Part 1 and submits
- **Then** The report is published with Part 1 as its broken part

**37.2 · Failure · A part not on the system's list is refused**
- **Given** A draft for System 1
- **When** The reporter tries to choose a part that is not on System 1's list
- **Then** It is not offered, and a value sent anyway is refused

**37.3 · Empty · No broken part offered without a list of parts**
- **Given** System 2 is SYSCAP and has no list of parts
- **When** The reporter opens its draft
- **Then** No broken part is offered, and the report can be submitted without one

**37.4 · Success · No broken part offered for OPSCAP**
- **Given** A draft for Unit A's OPSCAP reportable
- **When** The reporter opens it
- **Then** No broken part is offered

**37.5 · In progress · A chosen part isn't published before submission**
- **Given** The reporter has chosen Part 1 on a draft for System 1 but not submitted
- **When** A subscriber reads the published dataset
- **Then** Nothing of the draft is there

**37.6 · Reverted · A broken part cleared by correction**
- **Given** A published report for System 1 names Part 1, and Part 1 was not broken
- **When** The reporter corrects the report and clears its broken parts
- **Then** A new version is published with no broken part, and the earlier version is kept

**37.7 · Failure · Parts of a reportable above the user's clearance are hidden**
- **Given** A user is not allowed to see System 3's classification
- **When** They read the published dataset
- **Then** System 3's parts are not shown

---

## Epic 38 — Add my unit's reportables without the product team

**38.1 · Success · A named person adds a system through the form**
- **Given** The product owner has named Person 1 for Unit A, and Unit A gains System 4, which allows FMC and NMC
- **When** Person 1 adds System 4 to Unit A, with its status levels and classification, through the form, and the reporter then records a status change
- **Then** System 4 is offered, with only FMC and NMC, and the form records that Person 1 added it and when

**38.2 · Success · A named person removes a status level through the form**
- **Given** Person 1 is named for Unit A, and System 1 no longer allows PMC
- **When** Person 1 removes PMC from System 1 through the form
- **Then** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**38.3 · Failure · The form refuses a reportable without status levels or classification**
- **Given** Person 1 enters a reportable without status levels or a classification (one case each)
- **When** They save it
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**38.4 · Failure · Only the product team and named people may use the form**
- **Given** A user who is neither on the product team nor named by the product owner
- **When** They open the form
- **Then** No change is offered, and a change sent anyway is refused

**38.5 · Failure · A named person may change only their own units**
- **Given** Person 1 is named for Unit A only
- **When** They try to change Unit B's reportables through the form
- **Then** Unit B is not offered, and a change sent anyway is refused

**38.6 · Failure · The form offers only classifications the person holds**
- **Given** Person 1 does not hold the marking for a classification
- **When** They add a reportable
- **Then** That classification is not offered, and a change sent with it anyway is refused

**38.7 · In progress · A system added through the form leaves waiting drafts unchanged**
- **Given** The reporter has a draft for System 1 waiting
- **When** Person 1 adds System 4 to Unit A through the form
- **Then** The draft is unchanged, and System 4 is offered for the next status change

**38.8 · Reverted · A system retired through the form keeps its reports**
- **Given** System 4 has published reports
- **When** Person 1 retires it through the form
- **Then** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**38.9 · Empty · The form offers to add a reportable to an empty unit**
- **Given** Unit B has no reportables, and Person 2 is named for Unit B
- **When** Person 2 opens Unit B in the form
- **Then** The form says Unit B has no reportables, and offers to add one

---

## Epic 39 — Know my problem is being worked on

**39.1 · Success · A reporter sees their problem fixed**
- **Given** The reporter's problem is open
- **When** The product team marks it fixed
- **Then** The reporter sees it as fixed

**39.2 · In progress · A reporter sees their open problems**
- **Given** The reporter's problem is open
- **When** They open their problems
- **Then** It shows as open, with when they reported it, and the product records that they opened the list, and when

**39.3 · Reverted · A reporter withdraws their own problem**
- **Given** The reporter's problem is open, and they find it was their own mistake
- **When** They withdraw it
- **Then** It shows as withdrawn, and the product team no longer sees it as open

**39.4 · Empty · A reporter who never reported a problem**
- **Given** The reporter has never reported a problem
- **When** They open their problems
- **Then** The page says they have reported none

**39.5 · Failure · A reporter sees only their own problems**
- **Given** Reporter B has reported a problem, and Reporter A has reported none
- **When** Reporter A opens their problems
- **Then** Reporter B's problem isn't shown, and the page says Reporter A has reported none

---

## Epic 40 — Open the OPSCAP dashboard at the tab I need

**40.1 · Success · A dashboard address opens at its tab and subtab**
- **Given** The dashboard has Tab 1, with Subtab A and Subtab B
- **When** A user opens the dashboard's address naming Tab 1 and Subtab B
- **Then** The dashboard opens at Subtab B of Tab 1, showing its content

**40.2 · Success · The tab survives a refresh and a copied address**
- **Given** A user has the dashboard open at Subtab B of Tab 1
- **When** They refresh the page, then copy its address and open it in a new session
- **Then** Both open at Subtab B of Tab 1

**40.3 · In progress · Back and forward move between tabs**
- **Given** A user opened the dashboard at Subtab B of Tab 1 from a link
- **When** They move to Subtab C of Tab 2, then use the browser's back and then forward
- **Then** While Subtab C is shown the address names Tab 2 and Subtab C. Back returns to Subtab B of Tab 1, and forward to Subtab C of Tab 2

**40.4 · Failure · An unknown or malformed tab opens the main page**
- **Given** The dashboard has no Tab 9
- **When** A user opens an address naming Tab 9, or one whose tab part is malformed or wrongly encoded
- **Then** The dashboard opens at its main page, not an error page

**40.5 · Empty · The base address opens the main page as before**
- **Given** The dashboard's base address names no tab
- **When** A user opens the base address
- **Then** The dashboard opens at its main page, as before, and moving between tabs works as before

**40.6 · Success · A linked tab still hides what the user isn't cleared for**
- **Given** A user from an allied stakeholder is cleared for REL TO FVEY only. Subtab B of Tab 1 shows Unit A, whose reportables are REL TO FVEY, and Unit B, whose reportables are NOFORN
- **When** They open the address naming Tab 1 and Subtab B
- **Then** They see Unit A's status and not Unit B's, the same as when they navigate there from the main page

**40.7 · Reverted · The restored dashboard ignores tab addresses**
- **Given** The product team has restored the dashboard's revision from before the change
- **When** A user opens the address naming Tab 1 and Subtab B, and then the base address
- **Then** Both open at the main page, and moving between tabs works as before

---

## Epic 41 — Report my unit's status on the TOP SECRET network

**41.1 · Success · A TOP SECRET unit reports on Warp Core Top Secret**
- **Given** Unit D reports on the TOP SECRET network, with System 7, and the reporter has unit permission for Unit D
- **When** They record a status change of System 7 to NMC on Warp Core Top Secret and submit the report
- **Then** The report is in the published dataset on Warp Core Top Secret at NMC, and not on Warp Core Secret

**41.2 · Failure · Top Secret reporting refused without unit permission**
- **Given** A user without unit permission for Unit D
- **When** They try to record a status change of System 7 on Warp Core Top Secret
- **Then** It is refused, and nothing is recorded

**41.3 · Empty · A TOP SECRET unit with no reportables**
- **Given** Unit D has no reportables on Warp Core Top Secret
- **When** The reporter opens Unit D's page there
- **Then** It lists no reportables

**41.4 · In progress · Top Secret subscribers don't see a waiting draft**
- **Given** The reporter has a draft for System 7 waiting on Warp Core Top Secret
- **When** A subscriber reads the published dataset there
- **Then** System 7 shows its last published status, not the draft's

---

## Epic 42 — Train on the product before I report for real

**42.1 · Success · A training report stays in the training dataset**
- **Given** A reporter in training mode on Unit A's page, and every required report field filled in for System 1
- **When** They record a status change for System 1 to NMC and submit its report
- **Then** The report is in the training dataset, with the reporter as status changed by and submitted by. It is not in the private or published dataset, and System 1's reported status in the published dataset is unchanged

**42.2 · Success · Reporters in training mode share drafts**
- **Given** Reporter 1 and Reporter 2 are both in training mode, and Reporter 1 has recorded a status change for System 1 of Unit A
- **When** Reporter 2 opens Unit A's page in training mode, once while Reporter 1 is still working and once after Reporter 1 has signed out
- **Then** Both times Reporter 2 sees Reporter 1's draft for System 1

**42.3 · Success · An operations report stays out of the training dataset**
- **Given** A reporter in operations mode on Unit A's page, and every required report field filled in for System 1
- **When** They record a status change for System 1 to NMC and submit its report
- **Then** The report is in the private and published datasets, as Epic 1, *Report once, reach every subscriber*, says, and not in the training dataset

**42.4 · Failure · A training draft can't be submitted in operations mode**
- **Given** A reporter has a draft for System 1 of Unit A in training mode
- **When** They open Unit A's page in operations mode
- **Then** The training draft is not offered there, so it can't be submitted to the published dataset

**42.5 · Empty · Training mode shows none of the unit's real reports**
- **Given** The training dataset holds nothing for Unit A, and Unit A has published reports in operations mode
- **When** A reporter opens Unit A's page in training mode
- **Then** No drafts or reports are offered, and none of Unit A's published reports appear

**42.6 · In progress · A training draft survives signing out**
- **Given** A reporter has recorded a status change for System 1 of Unit A in training mode and not submitted its draft
- **When** They sign out, sign back in and open Unit A's page in training mode
- **Then** The draft is still there, unsubmitted, and nothing for it is in the private or published dataset

**42.7 · Reverted · Switching back to operations mode hides training reports**
- **Given** A reporter has submitted reports for Unit A in training mode
- **When** They return to operations mode and open Unit A's page, then open it again in training mode
- **Then** In operations mode they see only Unit A's operations drafts and published reports. Back in training mode, their training reports are still there

**42.8 · Success · A confirmed mode change takes effect**
- **Given** A reporter on Unit A's page, in operations mode or in training mode (one case each)
- **When** They change to the other mode and confirm, then change back and confirm
- **Then** Each time, a confirmation window names the mode they are about to enter, and the change takes effect: the product is in the mode they chose and shows Unit A's page in it. No window is left open that they can't close

**42.9 · Reverted · A cancelled mode change keeps the mode**
- **Given** A reporter on Unit A's page, in operations mode or in training mode (one case each)
- **When** They start to change to the other mode, click outside the confirmation window, then choose Cancel
- **Then** Clicking outside leaves the window open. Cancel closes it, and the product stays in the mode they were in, on Unit A's page

---

## Epic 43 — Send my report by email without retyping it

**43.1 · Success · A status email drafted from a report**
- **Given** Unit A published a report of System 1 at NMC, classified CUI, with a status reason, mission impact, actions taken, threat determination and ETRO
- **When** The reporter drafts an email from it
- **Then** Notepad opens with the status email: the report's classification in brackets, then the threat determination, then System 1 at NMC at the report's submission time, then the status reason as the cause, the actions taken as the action, the mission impact as the impact, and the ETRO, each time in UTC to the millisecond

**43.2 · Success · A status email takes the corrected version**
- **Given** A report of System 1 of Unit A has been corrected
- **When** The reporter drafts an email from it
- **Then** The status email takes the correction's report fields, and its situation gives the correction's submission time

**43.3 · Failure · No status email from a draft**
- **Given** Unit A has a draft for System 1 that has not been submitted
- **When** The reporter looks for a way to draft an email from it
- **Then** None is offered, because only a submitted report has a status email

**43.4 · Empty · No status email without a report**
- **Given** Unit B has never submitted a report
- **When** The reporter opens Unit B's history
- **Then** There is no report to draft an email from

**43.5 · In progress · Drafting a status email sends and publishes nothing**
- **Given** The reporter has drafted an email from a report of System 1, and Notepad is still open
- **When** A subscriber reads the published dataset
- **Then** Nothing has been sent or published, and the report is unchanged

**43.6 · Success · Each drafted status email is recorded**
- **Given** User 1 drafts an email from a report of System 1 of Unit A
- **When** The product team reads the product's record of status emails
- **Then** It holds User 1, the report and the time they drafted it. Nothing about it is in the published dataset

**43.7 · Success · The status email dashboard counts emails by unit**
- **Given** Reporters of Unit A drafted 2 status emails 10 days ago and 1 status email 40 days ago, and nobody in Unit B has drafted one
- **When** The product team opens the status email dashboard
- **Then** It shows Unit A with 2 in the last 30 days and 3 in total, and doesn't list Unit B

**43.8 · Empty · A status email without a threat determination**
- **Given** Unit A published a report of System 1 at NMC with its threat determination left empty
- **When** The reporter drafts an email from it
- **Then** The status email has no Threat Determination line. The classification line is followed by the situation

**43.9 · Empty · A status email without an ETRO**
- **Given** Unit A published a report of System 1 at FMC, so it has no ETRO
- **When** The reporter drafts an email from it
- **Then** The status email has no ETRO line. It ends with the impact

**43.10 · Success · A status email is private to the reporter who drafted it**
- **Given** User 1, a reporter of Unit A, has drafted an email from a report of System 1
- **When** User 2, another reporter of Unit A, looks for the status email
- **Then** User 2 can't open it, because it is in User 1's personal project and shared with no one

---

## Epic 44 — See the status my job aid gives a reportable

**44.1 · Success · The job aid's calculated status is shown beside the choice**
- **Given** Unit A's job aid gives System 3 NMC when System 1 is NMC. System 1 is a reportable, System 4 is not, and both are FMC
- **When** The reporter records a status change of System 1 to NMC, then starts recording a status change of System 3
- **Then** NMC is shown beside the status choice as System 3's calculated status, and every status System 3 allows is offered

**44.2 · Success · The reporter may choose a status other than the calculated one**
- **Given** System 3's calculated status is NMC
- **When** The reporter chooses PMC and records the status change
- **Then** The status change is recorded at PMC, with NMC saved beside it in the private dataset. Once its report is submitted, only PMC is published

**44.3 · Failure · Setting a monitored system refused without unit permission**
- **Given** A user without unit permission for Unit A
- **When** They try to set System 4's status
- **Then** It is refused, and System 3's calculated status is unchanged

**44.4 · Empty · No calculated status without a job aid**
- **Given** System 2 of Unit A has no job aid
- **When** The reporter records a status change of System 2
- **Then** No calculated status is shown, and the reporter chooses its status as in Epic 10

**44.5 · In progress · The calculated status counts waiting drafts**
- **Given** The status change of System 1 to NMC is still a draft
- **When** The reporter starts recording a status change of System 3
- **Then** Its calculated status already counts System 1 at NMC

**44.6 · Success · Setting a monitored system changes the calculated status**
- **Given** Unit A's job aid gives System 3 PMC when System 4 alone is NMC, and System 4 is FMC
- **When** The reporter sets System 4 to NMC on Unit A's page
- **Then** System 4's status is saved in the private dataset and not published, and System 3's calculated status is PMC

**44.7 · Reverted · Setting a monitored system back restores the calculated status**
- **Given** System 4 was set to NMC, so System 3's calculated status is PMC
- **When** The reporter sets System 4 back to FMC
- **Then** System 3's calculated status returns to FMC, and nothing about System 4 is published

---

## Epic 45 — See a unit's planned maintenance beside its status

**45.1 · Success · A planned maintenance window is published**
- **Given** System 1 of Unit A allows FMC, PMC and NMC, and is FMC
- **When** The reporter records a planned maintenance window for System 1 from Day 2 at 0900 to Day 2 at 1300, at PMC, and submits it
- **Then** The window is published with Unit A, System 1, its start, its end and PMC, and System 1's reported status is still FMC

**45.2 · Failure · A window with a bad time or status is refused**
- **Given** A window for System 1 whose end is before its start, or whose status level System 1 doesn't allow
- **When** The reporter submits it
- **Then** It is refused with what to fix, and nothing is published

**45.3 · Empty · A unit with no maintenance windows**
- **Given** Unit B has no planned maintenance windows
- **When** A subscriber reads the published dataset
- **Then** No window is there for Unit B, and its reportables' reported status is as before

**45.4 · In progress · An unsubmitted window isn't published**
- **Given** The reporter has recorded a window for System 1 but not submitted it
- **When** A subscriber reads the published dataset
- **Then** Nothing of the window is there

**45.5 · Reverted · A cancelled window publishes a new version**
- **Given** A published window for System 1
- **When** The reporter cancels it
- **Then** A new version is published, marked cancelled, and the earlier version is kept

**45.6 · Failure · Windows of a reportable above the user's clearance are hidden**
- **Given** A user is not allowed to see System 3's classification
- **When** They read the published dataset
- **Then** System 3's windows are not shown

---

## Epic 46 — See where each system is, by the name my command gives it

**46.1 · Success · Reportables publish their site and location**
- **Given** System 1 of Unit A has the site name Site 1, in full and in short, and a latitude and longitude
- **When** A subscriber reads the published reportables
- **Then** System 1 carries both of Site 1's names and its latitude and longitude, beside its reported status

**46.2 · Failure · A latitude or longitude out of range is refused**
- **Given** The product team enters a latitude outside −90 to 90, or a longitude outside −180 to 180, for System 1
- **When** They save it
- **Then** It is refused, and System 1's published location is unchanged

**46.3 · Empty · A reportable with no site or location**
- **Given** System 2 has no site name or location
- **When** A subscriber reads the published reportables
- **Then** System 2's site and location fields are empty, and nothing is filled in for them

**46.4 · In progress · An unreleased location change isn't published**
- **Given** The product team has changed System 1's location in Secret staging, and not yet released it
- **When** A subscriber reads the published reportables in Secret production
- **Then** System 1 carries its earlier location

**46.5 · Reverted · A cleared location leaves the rest unchanged**
- **Given** System 1 carries a location
- **When** The product team clears it and releases the change
- **Then** System 1's location fields are empty, and its site name and reported status are unchanged

**46.6 · Failure · Site and location above the user's clearance are hidden**
- **Given** A user is not allowed to see System 3's classification
- **When** They read the published reportables
- **Then** System 3's site and location are not shown

---

## Epic 47 — Know what each system is and why it matters

**47.1 · Success · Reportables publish their description**
- **Given** System 1 of Unit A has a description
- **When** A subscriber reads the published reportables
- **Then** System 1 carries its description, beside its reported status

**47.2 · Failure · A description above the user's clearance is hidden**
- **Given** A user is not allowed to see System 3's classification
- **When** They read the published reportables
- **Then** System 3's description is not shown

**47.3 · Empty · A reportable with no description**
- **Given** System 2 has no description
- **When** A subscriber reads the published reportables
- **Then** System 2's description field is empty, and nothing is filled in for it

**47.4 · In progress · An unreleased description change isn't published**
- **Given** The product team has changed System 1's description in Secret staging, and not yet released it
- **When** A subscriber reads the published reportables in Secret production
- **Then** System 1 carries its earlier description

**47.5 · Reverted · A cleared description leaves the rest unchanged**
- **Given** System 1 carries a description
- **When** The product team clears it and releases the change
- **Then** System 1's description field is empty, and its name and reported status are unchanged

---

## Epic 48 — See that my command has my report

**48.1 · Success · A reporter sees a command's acknowledgement**
- **Given** Unit A's report for System 1 is published, and Command 1's product acknowledges it
- **When** Unit A's reporter opens the report
- **Then** It shows Command 1's acknowledgement, with who acknowledged it and when, and the acknowledgement is recorded in the product's data

**48.2 · Failure · An unpublished report can't be acknowledged**
- **Given** Command 1's product tries to acknowledge a report that is not published
- **When** It sends the acknowledgement
- **Then** It is refused, and nothing is shown on any report

**48.3 · Empty · A report no command has acknowledged says so**
- **Given** Unit A's report for System 1 is published, and no command has acknowledged it
- **When** Unit A's reporter opens the report
- **Then** It says no command has acknowledged it

**48.4 · In progress · A draft shows no acknowledgement**
- **Given** Unit A has a draft for System 1 that is not yet submitted
- **When** Unit A's reporter opens the draft
- **Then** It shows no acknowledgement, and no subscriber can acknowledge it

**48.5 · Failure · An acknowledgement above the user's clearance is hidden**
- **Given** Command 1 has acknowledged Unit A's report for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When** They look at Unit A's reports
- **Then** Neither the report nor its acknowledgement is shown

---

## Epic 49 — Read only the reports that still stand, without my command building a filter

**49.1 · Success · Current reports hold each report's latest version only**
- **Given** Unit A published report R1 of System 1 at FMC, then report R2 of System 1 at NMC, and corrected R2 once
- **When** A subscriber reads the current reports
- **Then** R1 is there once, at its only version, and R2 once, at its second version. No earlier version of either is there

**49.2 · Success · An invalidated report leaves the current reports**
- **Given** Unit A published report R1 of System 1 at FMC and report R2 at NMC, then invalidated R2
- **When** A subscriber reads the current reports, then the published reports (one case each)
- **Then** The current reports hold R1 and not R2. The published reports still hold both versions of R2, with the last marked invalid

**49.3 · Success · A replacement swaps into the current reports in one step**
- **Given** Unit A published report R1 of System 1 at FMC and report R2 at NMC, then invalidated R2 with a replacement, R3 at PMC (see Epic 11's case 11.12, *invalidated with a replacement in one step*)
- **When** A subscriber reads the current reports
- **Then** R1 and R3 are there, and R2 is not. R2 left and R3 arrived in the same step

**49.4 · Success · Current and published reports have the same fields**
- **Given** The published reports and the current reports
- **When** Their fields are compared
- **Then** Both have the same fields, with the same names and types

**49.5 · Failure · A failed publish leaves the current reports unchanged**
- **Given** Unit A has report R1 in the current reports, and submitting a new report of System 1 fails to publish (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md)
- **When** A subscriber reads the current reports
- **Then** They hold R1 as before, and nothing of the failed report

**49.6 · Failure · Current reports hide what the user isn't cleared for**
- **Given** A user cleared for SECRET with the REL TO FVEY caveat only, and Unit A has a current report whose classification carries the NOFORN caveat
- **When** They read the current reports
- **Then** The report is not shown to them, as in the published reports

**49.7 · Empty · No current reports for a unit**
- **Given** Unit A's only report has been invalidated, or Unit A has never published a report (one case each)
- **When** A subscriber reads the current reports
- **Then** They hold nothing for Unit A

**49.8 · In progress · Current reports hold nothing of a waiting draft**
- **Given** Unit A has report R1 of System 1 published, and a draft for System 1 waiting
- **When** A subscriber reads the current reports
- **Then** They hold R1 and nothing of the draft

**49.9 · Reverted · A cancelled invalidation keeps the current report**
- **Given** Unit A has report R2 in the current reports, and the reporter chose to invalidate it
- **When** The reporter cancels before confirming
- **Then** R2 is still in the current reports, at its latest version

---

## Epic 50 — Join my command's data to each published system by its weapon system ID

**50.1 · Success · Reportables publish their weapon system ID**
- **Given** System 5 of Unit C has the weapon system ID WS-1
- **When** A subscriber reads the published reportables
- **Then** System 5 carries WS-1, beside its reported status

**50.2 · Success · Systems of different units may share a weapon system ID**
- **Given** System 5 of Unit C and System 6 of Unit D both have the weapon system ID WS-1
- **When** A subscriber reads the published reportables
- **Then** Both carry WS-1, each beside its own unit and reported status

**50.3 · Failure · A weapon system ID above the user's clearance is hidden**
- **Given** A user is not allowed to see System 3's classification
- **When** They read the published reportables
- **Then** System 3's weapon system ID is not shown

**50.4 · Empty · A reportable with no weapon system ID**
- **Given** System 7 has no weapon system ID
- **When** A subscriber reads the published reportables
- **Then** System 7's weapon system ID field is empty, and nothing is filled in for it

**50.5 · In progress · An unreleased weapon system ID change isn't published**
- **Given** The product team has changed System 5's weapon system ID in Secret staging, and not yet released it
- **When** A subscriber reads the published reportables in Secret production
- **Then** System 5 carries its earlier weapon system ID

**50.6 · Reverted · A cleared weapon system ID leaves the rest unchanged**
- **Given** System 5 carries a weapon system ID
- **When** The product team clears it and releases the change
- **Then** System 5's weapon system ID field is empty, and its name and reported status are unchanged
