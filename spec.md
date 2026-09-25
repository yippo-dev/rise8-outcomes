# OPSCAP / SYSCAP Status Reporting — User Stories

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP). Today each unit sends its status to the command that has tactical control of it, either the Combined Space Operations Center (CSpOC) or the National Space Defense Center (NSDC), and to other stakeholders such as its headquarters (HQ).

The product changes that. A unit publishes its status once, to the published dataset in Warp Core Secret. Commands and other stakeholders subscribe to the units they need. The dataset can go anywhere Warp Core data can go, and anyone cleared to see it may subscribe, so the product never needs to know who has tactical control of a unit or who else wants its status.

This spec says who sends and receives those reports, what gets in their way today, what we will ship, and how we will know it worked.

Each story is self-contained. Paste one story per Jira ticket, starting from its `##` heading. Stories that are not yet planned are in [backlog.md](backlog.md), and what the spec takes as true without proof is in [assumptions.md](assumptions.md).

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit who submits and updates the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a subscriber, usually a command such as CSpOC or NSDC, who uses unit status to plan, task and brief.

Developers and the customer (the program office and leadership who fund the work) are not users in this spec.

## Glossary

- **OPSCAP.** The unit's ability to perform its assigned mission.
- **SYSCAP.** The condition of a specific system the unit operates.
- **Reportable.** Anything whose status a unit reports: the unit's OPSCAP, or the SYSCAP of one of its systems. Each reportable has its own status levels, timing standard and classification.
- **Status level.** One of Fully Mission Capable (FMC), Partially Mission Capable (PMC), Not Mission Capable (NMC) or Standby. Each reportable allows its own set: some have no Standby, some have no PMC, and some have no NMC. The criteria for each level are classified. The reporter applies them, and they never appear in this repo.
- **Status change.** A change in one reportable's status, recorded by the unit reporter. It holds the reportable, the new status level (one the reportable allows) and the time of incident. It has the same classification as its reportable.
- **Time of incident.** When the status actually changed. It cannot be in the future.
- **Status report.** One status change as the unit reports it. Its reportable, status and time of incident come from the status change and cannot be edited. The reporter adds the report fields, and every one is needed to submit. The flow is always status change, then draft, then submission: recording a status change drafts a report, and submitting the report publishes it.
- **Report fields.** What the reporter adds to a status report: the status reason (why the reportable is at its status), the mission impact (how that affects the unit's mission), the actions taken (what the unit has done about it), the ETRO, and the report's classification.
- **Classification.** Every reportable has a predefined classification, and its status changes have the same one. It controls who may see the reportable, its status changes and its reports. A report also has its own classification, which the reporter sets as one of the report fields.
- **Correction.** A new status report that replaces a published one it points at, with corrected report fields. The report it corrects is never changed.
- **Draft.** A status report that has not been submitted. It is never published, so subscribers never see it. The reporter submits or dismisses it.
- **Waiting period.** The time a unit may deliberately wait between a status change and submitting its report, so that a change that turns out to be a false positive never reaches a subscriber.
- **ETRO.** Estimated time to return operational: when the unit expects the capability to be restored.
- **Timing standard.** How soon after an incident a unit must report a status change to the command that has tactical control of it. It varies by reportable, and the strictest is about 5 minutes. It applies only to that command, not to other subscribers.
- **Warp Core Secret.** The Palantir Foundry platform on SIPR where the product runs.
- **Private dataset.** The product's internal dataset in Warp Core Secret. A submitted report is saved here first. Subscribers never see it.
- **Published dataset.** The external-facing dataset of status reports in Warp Core Secret that subscribers consume. The product publishes each submitted report into it from the private dataset, so that changes inside the product don't affect subscribers. Units publish to it once, and never address a report to a particular command. It can go anywhere Warp Core data can go.
- **Subscriber.** A command or other stakeholder that subscribes to units in the published dataset. Commands such as CSpOC and NSDC are the main subscribers, and others include HQ. Anyone cleared to see the data may subscribe.
- **Unit page.** The page in the product for one unit. Every change to a unit's data is made on its page and scoped to that unit.
- **Shared identity service.** The identity service, run outside this product and shared with other products, that says which units a user may change. Its spec is not in this repo.
- **Unit permission.** A user's permission to change one unit's data on its unit page: recording status changes, changing, dismissing and submitting drafts, and submitting corrections. The shared identity service grants it unit by unit. A user may have it for several units, or for none. Reading a unit's data needs no unit permission.
- **Product team.** The Rise8 team that builds and runs the product.
- **Network.** The product runs on SIPR, the SECRET network. A one-way diode carries the published dataset up to the TOP SECRET network. Nothing comes back down through it.

## How to read a story

- **Problem.** What stops the user from reaching their goal.
- **Output.** What we build and ship.
- **User outcome.** How the user's behaviour or ability changes once they use the output.
- **Impact.** The mission result.
- **Validation signal.** The data that shows whether the problem is real and the output is working.
- **Test cases.** Inputs and expected results for the success, failure, empty and in-progress states, and the reverted state when something can be undone.

---

## Story 1 — Report once, reach every subscriber

**As a** unit reporter, **I want** to submit each report once, **so that** every command and stakeholder that follows my unit gets the same report without my re-sending it.

**Problem**
Today the reporter may re-send the same status to the command that has tactical control of the unit and then to each other stakeholder, such as HQ, each in its own format, by email, chat or phone. The report to the command with tactical control must meet the timing standard, at its strictest about 5 minutes, and every other copy uses some of that time. The copies can also disagree with each other.

**Output**
- The reporter submits a draft (see Story 7). Every report field must be filled in before it can be submitted.
- On submission, the report is saved in the private dataset, published once to the published dataset, and carried across the diode to the TOP SECRET network. The reporter never addresses it to anyone.
- Only a user with unit permission for the unit may submit (see Story 6).

**User outcome**
The reporter submits one report and returns to the incident. They stop re-typing the same status into several channels.

**Impact**
Every subscriber acts on the same, consistent picture of unit capability, and reporting takes fewer operator hours.

**Validation signal**
- *Problem is real:* shadow reporters during a status change, and record how many recipients and channels they use and the time from the incident to the last copy sent.
- *Output works:* every submitted report appears in the published dataset once, with identical content on both networks.
- *Outcome reached:* reporters stop sending status through side channels such as email and chat.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 1.1 | Success | A draft for a status change of System 1 of Unit A to NMC, with every report field filled in | The reporter submits | The report appears in the published dataset once, with the reportable, status and time of incident from the status change, and every report field |
| 1.2 | Success | Unit A has submitted a report | A subscriber on the TOP SECRET network reads the dataset | The report arrives through the diode with the same content as on SECRET |
| 1.3 | Failure | A draft is missing the status reason, mission impact, actions taken, ETRO or classification (one case each) | The reporter submits | Submission is blocked and the missing field is named. Nothing is published |
| 1.4 | In progress | Unit A has drafts for System 1 and System 2 | The reporter submits only the System 1 draft | Only the System 1 report is published. The System 2 draft stays unpublished |
| 1.5 | Empty | Unit A has no drafts | The reporter opens Unit A's page | The page says there are no drafts, and nothing can be submitted |

---

## Story 2 — Follow the units my command needs

**As a** watch officer, **I want** to subscribe to the units my command needs to follow, **so that** I get their status without asking each unit to add me to its distribution list.

**Problem**
Today a command or stakeholder gets a unit's status only if the unit sends it to them. A stakeholder who needs it must ask each unit to add them, and units don't know everyone who needs their status. We believe this, but haven't confirmed it with users.

**Output**
- A list of every unit that publishes to the published dataset.
- The watch officer subscribes to or unsubscribes from any unit on the list. The change takes effect straight away, and the unit does nothing.

**User outcome**
The watch officer sets up what they follow themselves, and stops asking units to add them to their distribution lists.

**Impact**
Any cleared command or stakeholder can get a unit's status without extra work from the unit, so more of the people who need the picture have it.

**Validation signal**
- *Problem is real:* count how many recipients each unit sends status to today, and how often a stakeholder asks to be added or finds out they were missed.
- *Output works:* every subscription change shows on the subscriber's board straight away, with no change to what the unit does.
- *Outcome reached:* watch officers subscribe for themselves, and their requests to units to be added to distribution lists stop.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 2.1 | Success | Unit A publishes to the dataset, and the CSpOC watch officer does not follow it | They subscribe to Unit A | Unit A appears on their board with its latest report |
| 2.2 | Success | Watch officers at CSpOC and NSDC both follow Unit A | Unit A submits a report | Both see the same report |
| 2.3 | Reverted | The CSpOC watch officer follows Unit A | They unsubscribe | Unit A leaves their board. Unit A's reporting is unchanged |
| 2.4 | Failure | The subscription cannot be saved | The watch officer subscribes to Unit A | They are told it was not saved, and their board is unchanged |
| 2.5 | Empty | No unit has published to the dataset yet | The watch officer opens the unit list | The list says no units are publishing yet |
| 2.6 | In progress | The watch officer has just subscribed to Unit A | Unit A's latest report is still loading | Unit A is shown as loading, not as having no status |

---

## Story 3 — See every unit's status in one place

**As a** watch officer, **I want** one view of the current OPSCAP and SYSCAP of every unit I follow, **so that** I can answer "what can we do right now?" without collecting reports by hand.

**Problem**
Status arrives through many channels, and the watch officer assembles it into a slide or spreadsheet by hand. That picture is out of date as soon as it is built, and nobody can tell how old each line is.

**Output**
- A status board listing each unit the watch officer follows, with its latest OPSCAP, each system's SYSCAP, the report fields of each one's latest report, and when it was last reported.
- The board can be filtered by status level and sorted by the time of the last report.

**User outcome**
The watch officer briefs and plans straight from the board. They stop keeping a separate status slide or spreadsheet.

**Impact**
Commanders make tasking and defence decisions on current capability, sooner.

**Validation signal**
- *Problem is real:* measure how long it takes to build the current status product and how old its oldest line is when it is briefed.
- *Output works:* the board matches each followed unit's latest published report.
- *Outcome reached:* watch officers brief from the board and retire the manual status product.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 3.1 | Success | The watch officer follows Units A and B but not Unit C, and all three have reported | They open the board | Units A and B each show their latest OPSCAP, SYSCAP per system, report fields and time of report. Unit C is not listed |
| 3.2 | Success | Unit A submits a new report while the board is open | The board updates | Unit A's row shows the new report without a page reload |
| 3.3 | Success | The watch officer filters to NMC | The filter is applied | Only units or systems at NMC are listed |
| 3.4 | Empty | The watch officer follows no units yet | They open the board | The board says they follow no units and links to the unit list (see Story 2) |
| 3.5 | Failure | The board loses its connection | The watch officer is viewing it | A banner shows that the board is disconnected and when it last updated. Data is not shown as current |
| 3.6 | In progress | A followed unit has a draft that is not submitted | The watch officer views the board | The draft is not shown. The unit's last published report is |
| 3.7 | Empty | A followed unit has never reported | The watch officer opens the board | The unit is listed as "No report received", not left off |
| 3.8 | Reverted | The watch officer has filtered the board to NMC | They clear the filter | Every unit they follow is listed again |

---

## Story 5 — Look back at what was reported

**As a** watch officer, **I want** the full history of each unit's reports, **so that** I can reconstruct what we knew and when, for after-action reviews and trends.

**Problem**
Past status lives in inboxes, chat logs and overwritten spreadsheets. Rebuilding a timeline after an event is slow and incomplete.

**Output**
- A history for each unit, listing every report with its reportable, status, time of incident, report fields, the reporter and the publish time.
- Reports are never edited in place. A correction (see Story 8) is listed as a new report linked to the one it corrects.
- The history can be exported for after-action review.

**User outcome**
The watch officer builds an event timeline from the product in minutes and stops searching email and chat.

**Impact**
Faster, better-supported after-action reviews, and trends that expose systems that keep degrading.

**Validation signal**
- *Problem is real:* time how long it takes to reconstruct one past event's status timeline today.
- *Output works:* each unit's history holds every published report, in order, with none missing or altered.
- *Outcome reached:* after-action reviews cite the product's history as their source.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 5.1 | Success | Unit A has submitted several reports | The watch officer opens Unit A's history | Every report is listed newest first, with reportable, status, time of incident, report fields, reporter and publish time |
| 5.2 | Success | A reporter corrects an earlier report | The history is viewed | The original stays, and the correction is shown as a new report linked to it |
| 5.3 | Success | A date range is chosen | The history is exported | The file holds exactly the reports in that range |
| 5.4 | Empty | Unit B has never reported | Its history is opened | The page says there are no reports for Unit B |
| 5.5 | Failure | The export cannot be generated | The watch officer asks for it | They are told it failed and can try again. No partial file is offered |
| 5.6 | In progress | A large export is being generated | The watch officer waits | Progress is shown, and the file is offered when it is ready |

---

## Story 6 — Change only the units I have permission for

**As a** unit reporter or watch officer, **I want** to change the data of exactly the units I have permission for, **so that** I can act for each of my units and nobody without permission can change a unit's status.

**Problem**
If anyone who can see a unit's status could also change it, subscribers could not trust that a report came from someone allowed to make it. Some people act for several units and need to change each of them, while others act for none. We believe subscribers need this trust, but haven't confirmed it with users.

**Output**
- On each unit page, the product asks the shared identity service whether the user has unit permission before letting them record a status change, change or dismiss a draft, submit a report or submit a correction. The product keeps no permissions of its own.
- On a unit page where the user lacks unit permission, the data is read-only and the change controls are not offered.
- If the identity service cannot be reached, every change is refused, and the data can still be read.

**User outcome**
Users act for each of their units without asking someone else to do it. On other units' pages they read the data and cannot change it by mistake.

**Impact**
Subscribers can trust every report in the published dataset, because each one was made by someone permitted for that unit.

**Validation signal**
- *Problem is real:* ask subscribers whether they would act on a status without knowing who may submit it, and count the users who act for more than one unit.
- *Output works:* every change in the published dataset was made by a user whom the identity service permitted for that unit at that time.
- *Outcome reached:* no report is later disowned as made by someone without permission, and users with several units change each of them without help.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 6.1 | Success | The user has unit permission for Unit A and is on Unit A's page | They record a status change, change a draft, dismiss a draft, submit or submit a correction (one case each) | The action is allowed |
| 6.2 | Success | The user has unit permission for Units A and B | They open each unit's page | Both pages offer the change controls |
| 6.3 | Failure | The user has unit permission for Unit A only and is on Unit B's page | They try each change (one case each) | The change controls are not offered, a change sent anyway is refused, and Unit B's data is unchanged but still readable |
| 6.4 | Empty | The user has no unit permission for any unit | They open any unit page | The page is read-only and says they have no unit permissions and how to request them from the identity service |
| 6.5 | Failure | The identity service cannot be reached | The user tries to submit on Unit A's page | The submission is refused with a message that permissions cannot be checked. The draft is kept, and the data is still readable |
| 6.6 | In progress | The user's unit permission for Unit A is removed while they have a draft open on Unit A's page | They submit | The submission is refused. The draft is kept and nothing is published |
| 6.7 | Reverted | The user had unit permission for Unit A, and it has been removed | They open Unit A's page again | The page is read-only and offers no change controls |

---

## Story 7 — Hold a status change until it's confirmed

**As a** unit reporter, **I want** to record a status change as a draft and wait until I'm sure it's real before I submit it, **so that** the commands aren't flooded with false positives.

**Problem**
Reporting every change the moment it happens floods the commands with changes that turn out to be false positives. But waiting too long risks missing the timing standard for the command with tactical control, which at its strictest is about 5 minutes. The reporter has no place to hold a change while they confirm it, and nothing shows them how long it has been since the incident.

**Output**
- On the unit page, the reporter records a status change: the reportable, its new status level and the time of incident. Only the levels that reportable allows are offered, the time of incident cannot be in the future, and the status change takes the reportable's classification.
- Recording a status change drafts a report. Nothing is published until the draft is submitted (see Story 1).
- The draft shows how long it has been since the time of incident. The reporter fills in the report fields while they wait.
- The draft's reportable, status and time of incident come from the status change and cannot be edited. To change them, the reporter dismisses the draft and records a new status change.
- If the change proves to be a false positive, the reporter dismisses the draft and nothing is sent.
- Only a user with unit permission for the unit may record a status change, or change or dismiss a draft (see Story 6).

**User outcome**
The reporter holds each change until they have confirmed it, and submits only the ones that are real.

**Impact**
The commands get fewer false alarms, so they can trust and act on each report they receive.

**Validation signal**
- *Problem is real:* count the reports sent today that were later reversed as false positives, and ask watch officers how often they acted on one.
- *Output works:* every draft comes from a status change with a reportable, an allowed level and a time of incident that is not in the future, and nothing in a draft is published before it is submitted.
- *Outcome reached:* fewer published reports are reversed as false positives, and the time from incident to published report stays within the timing standard.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 7.1 | Success | Unit A, System 1 at FMC | The reporter records a status change of System 1 to NMC, with a time of incident in the past | A draft holds the change and shows the time since the incident. Nothing is published |
| 7.2 | Reverted | A draft sets System 1 to NMC, and System 1 recovers before the draft is submitted | The reporter dismisses the draft | Nothing is published, and no subscriber ever sees the change |
| 7.3 | Failure | The time of incident is later than now | The reporter records the status change | Recording is refused with a message that the time of incident cannot be in the future. No draft is made |
| 7.4 | Failure | The reporter leaves out the reportable, the new level or the time of incident (one case each) | They record the status change | Recording is refused and the missing field is named. No draft is made |
| 7.5 | Failure | System 2 allows no PMC level | The reporter records a status change of System 2 | PMC is not offered, and a status change that sets it anyway is refused with the levels System 2 allows |
| 7.6 | Empty | A unit with no systems assigned | The reporter records a status change | Only OPSCAP is offered as the reportable, with a note that there are no systems to report and who to contact |
| 7.7 | In progress | A draft is waiting to be submitted | The reporter leaves the page and comes back | The draft is still there, unpublished, and shows the time since the incident |
| 7.8 | In progress | A draft for System 1 is waiting | The reporter records a status change for System 2 | A second draft is made. Each is submitted or dismissed on its own |
| 7.9 | Failure | A draft for a status change of System 1 to NMC | The reporter tries to change its reportable, status or time of incident (one case each) | The field cannot be edited, and the draft points them to dismissing it and recording a new status change |

---

## Story 8 — Correct a report I got wrong

**As a** unit reporter, **I want** to correct a report I submitted with a mistake in it, **so that** subscribers act on the right information and can see what was corrected.

**Problem**
Today a wrong report can only be fixed with another email or call. Subscribers may miss the fix, or not know which version is right. We believe this, but haven't confirmed it with users.

**Output**
- From a published report, the reporter drafts a correction that points at it. The correction keeps the reportable, status and time of incident of the report it corrects, and the reporter corrects the report fields. A wrong status is fixed by recording a new status change instead (see Story 7).
- The correction is submitted like any report (see Story 1). The report it corrects is never changed, and subscribers see the correction as the latest status.
- Only a user with unit permission for the unit may correct its reports (see Story 6).

**User outcome**
The reporter fixes a wrong report in the product instead of sending follow-up messages.

**Impact**
Subscribers' picture of capability is put right quickly, with a clear record of what was corrected and when.

**Validation signal**
- *Problem is real:* count the follow-up messages that correct an earlier report over a sample period.
- *Output works:* every correction points at the report it corrects, and the corrected report is unchanged.
- *Outcome reached:* corrections sent through email, chat or phone stop.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 8.1 | Success | Unit A published a report for System 1 with the wrong mission impact | The reporter submits a correction with the right mission impact | The correction is published, linked to the original. Subscribers see the corrected mission impact, and the original is unchanged |
| 8.2 | Failure | A correction has an empty report field | The reporter submits it | Submission is blocked and the missing field is named. Nothing is published |
| 8.3 | Failure | A user tries to edit a published report directly | They save | The change is refused and they are pointed to "Submit a correction" |
| 8.4 | Empty | Unit A has no published reports | The reporter opens Unit A's page | No "Submit a correction" is offered |
| 8.5 | In progress | A correction has been drafted but not submitted | A subscriber views the board | They still see the original report |
| 8.6 | Reverted | A correction has been drafted | The reporter dismisses it | Nothing is published, and subscribers still see the original report |
| 8.7 | Failure | A correction has been drafted | The reporter tries to change its reportable, status or time of incident (one case each) | The field cannot be edited, and they are pointed to recording a new status change |

---

## Story 9 — Show each reportable only to people cleared for it

**As a** unit reporter, **I want** each reportable, its status changes and its reports shown only to people cleared for its classification, **so that** I can report every reportable in the product without exposing any of them to people who must not see them.

**Problem**
A unit's reportables do not all have the same classification. If the product showed every reportable to everyone who can see the unit, the reporter would have to keep the more restricted ones out of the product and report them some other way, or risk exposing them. We believe this, but haven't confirmed it with users.

**Output**
- Each reportable has a predefined classification, and its status changes have the same one. The reporter cannot change either.
- Each report has its own classification, which the reporter sets as one of the report fields. It cannot be lower than its reportable's (see A18).
- The product shows a reportable, its status changes, drafts and reports only to users allowed to see its classification: on unit pages, the unit list, the board and the history, and in the published dataset.

**User outcome**
The reporter reports every reportable through the product, including the restricted ones, and stops reporting those out of band.

**Impact**
Everyone cleared for a reportable gets the full picture from one place, and no reportable is exposed to someone not cleared for it.

**Validation signal**
- *Problem is real:* count the reportables that units report outside their normal channels today because of their classification.
- *Output works:* no user ever sees a reportable, status change, draft or report whose classification they are not allowed to see.
- *Outcome reached:* restricted reportables are reported through the product.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 9.1 | Success | System 3 of Unit A has a more restricted classification, and the user is allowed to see it | They open Unit A's page, the board or Unit A's history | System 3 and its reports are shown |
| 9.2 | Failure | The user is not allowed to see System 3's classification | They open Unit A's page, the unit list, the board, Unit A's history or the published dataset (one case each) | System 3, its status changes and its reports are not shown |
| 9.3 | Failure | A draft for System 3 has a report classification lower than System 3's | The reporter submits | Submission is blocked with the lowest classification allowed. Nothing is published |
| 9.4 | Failure | A draft for System 3 | The reporter tries to change the classification of System 3 or of its status change | It cannot be edited |
| 9.5 | Empty | The user is not allowed to see the classification of any of Unit A's reportables | They open Unit A's page | The page says there is nothing on Unit A they are allowed to see |
| 9.6 | In progress | A draft for System 3 is waiting, and a user with unit permission for Unit A is not allowed to see System 3's classification | They open Unit A's page | The System 3 draft is not shown to them |
| 9.7 | Reverted | The user was allowed to see System 3's classification, and that has been removed | They open Unit A's page again | System 3 and its reports are no longer shown |
