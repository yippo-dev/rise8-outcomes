# OPSCAP / SYSCAP Status Reporting — User Stories

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP). Today each unit sends its status to the command that has tactical control of it, either the Combined Space Operations Center (CSpOC) or the National Space Defense Center (NSDC), and to other stakeholders such as its headquarters (HQ).

The product changes that. A unit publishes its status once, to the status dataset in Warp Core Secret. Commands and other stakeholders subscribe to the units they need. The dataset can go anywhere Warp Core data can go, and anyone cleared to see it may subscribe, so the product never needs to know who has tactical control of a unit or who else wants its status.

This spec says who sends and receives those reports, what gets in their way today, what we will ship, and how we will know it worked.

Each story is self-contained. Paste one story per Jira ticket, starting from its `##` heading. Stories that are not yet planned are in [backlog.md](backlog.md), and what the spec takes as true without proof is in [assumptions.md](assumptions.md).

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit who submits and updates the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a subscriber, usually a command such as CSpOC or NSDC, who uses unit status to plan, task and brief.

Developers and the customer (the program office and leadership who fund the work) are not users in this spec.

## Glossary

- **OPSCAP.** The unit's ability to perform its assigned mission.
- **SYSCAP.** The condition of a specific system the unit operates.
- **Reportable.** Anything whose status a unit reports: the unit's OPSCAP, or the SYSCAP of one of its systems. Each reportable has its own status levels and change-reporting time.
- **Status level.** One of Fully Mission Capable (FMC), Partially Mission Capable (PMC), Not Mission Capable (NMC) or Standby. Each reportable allows its own set: some have no Standby, some have no PMC, and some have no NMC. The criteria for each level are classified. The reporter applies them, and they never appear in this repo.
- **Status change.** A change in one reportable's status, recorded by the unit reporter. It holds the reportable, the new status level (one the reportable allows) and the time of incident.
- **Time of incident.** When the status actually changed. It cannot be in the future.
- **Status report.** One status change as the unit reports it, with a reason and an ETRO if the new level is PMC or NMC. The flow is always status change, then draft, then submission: recording a status change drafts a report, and submitting the report publishes it.
- **Correction.** A new status report that replaces a published one it points at. The report it corrects is never changed.
- **Draft.** A status report that has not been submitted. It is never published, so subscribers never see it. The reporter submits or discards it.
- **Waiting period.** The time a unit may deliberately wait between a status change and submitting its report, so that a change that turns out to be a false positive never reaches a subscriber.
- **ETRO.** Estimated time to return operational: when the unit expects the capability to be restored.
- **Change-reporting time.** How soon after an incident a unit must report the change in status. It varies by reportable. The strictest is about 5 minutes.
- **Warp Core Secret.** The Palantir Foundry platform on SIPR where the product publishes its data.
- **Status dataset.** The dataset of status reports that the product publishes in Warp Core Secret. Units publish to it once, and never address a report to a particular command. It can go anywhere Warp Core data can go.
- **Subscriber.** A command or other stakeholder that subscribes to units in the status dataset. Commands such as CSpOC and NSDC are the main subscribers, and others include HQ. Anyone cleared to see the data may subscribe.
- **Unit page.** The page in the product for one unit. Every change to a unit's data is made on its page and scoped to that unit.
- **Shared identity service.** The identity service, run outside this product and shared with other products, that says which units a user may change. Its spec is not in this repo.
- **Unit permission.** A user's permission to change one unit's data on its unit page: recording status changes, changing, discarding and submitting drafts, submitting corrections and dismissing alerts. The shared identity service grants it unit by unit. A user may have it for several units, or for none. Reading a unit's data needs no unit permission.
- **Network.** The product runs on SIPR, the SECRET network. A one-way diode carries the status dataset up to the TOP SECRET network. Nothing comes back down through it.

## How to read a story

- **Problem.** What stops the user from reaching their goal.
- **Output.** What we build and ship.
- **User outcome.** How the user's behaviour or ability changes once they use the output.
- **Impact.** The mission result.
- **Validation signal.** The data that shows whether the problem is real and the output is working.
- **Test cases.** Inputs and expected results for the success, failure, empty and in-progress states.

---

## Story 1 — Report once, reach every subscriber

**As a** unit reporter, **I want** to submit each report once, **so that** every command and stakeholder that follows my unit gets the same report without my re-sending it.

**Problem**
Today the reporter may re-send the same status to the command that has tactical control of the unit and then to each other stakeholder, such as HQ, each in its own format, by email, chat or phone. Every copy uses some of the change-reporting time, which at its strictest is about 5 minutes, and the copies can disagree with each other.

**Output**
- The reporter submits a draft (see Story 7). A report whose level is PMC or NMC needs a reason and an ETRO before it can be submitted.
- On submission, the report is published once to the status dataset in Warp Core Secret and carried across the diode to the TOP SECRET network. The reporter never addresses it to anyone.
- The reporter sees when it was published.
- Only a user with unit permission for the unit may submit (see Story 6).

**User outcome**
The reporter submits one report and returns to the incident. They stop re-typing the same status into several channels.

**Impact**
Every subscriber acts on the same, consistent picture of unit capability, and reporting takes fewer operator hours.

**Validation signal**
- *Problem is real:* shadow reporters during a status change, and record how many recipients and channels they use and the time from the incident to the last copy sent.
- *Output works:* every submitted report appears in the status dataset once, with identical content on both networks.
- *Outcome reached:* reporters stop sending status through side channels such as email and chat.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 1.1 | Success | A draft sets System 1 of Unit A to NMC, with a reason and an ETRO | The reporter submits | The report is published to the status dataset once with the reportable, level, time of incident, reason and ETRO, and the reporter sees "Published" with the time |
| 1.2 | Success | Unit A has submitted a report | A subscriber on the TOP SECRET network reads the dataset | The report arrives through the diode with the same content as on SECRET |
| 1.3 | Failure | A draft sets OPSCAP to PMC with no reason or ETRO | The reporter submits | Submission is blocked and the missing fields are named. Nothing is published |
| 1.4 | Failure | Warp Core Secret cannot be reached | The reporter submits | The report is held and shown as "Not published yet". It retries until it is published, and then shows the publish time |
| 1.5 | Empty | Unit A has no drafts | The reporter opens Unit A's page | The page says there are no drafts, and nothing can be submitted |
| 1.6 | In progress | The reporter has submitted, and Warp Core Secret has not yet confirmed it | The reporter views the report | It shows "Publishing" until the dataset confirms it, then "Published" with the time |

---

## Story 2 — Follow the units my command needs

**As a** watch officer, **I want** to subscribe to the units my command needs to follow, **so that** I get their status without asking each unit to add me to its distribution list.

**Problem**
Today a command or stakeholder gets a unit's status only if the unit sends it to them. A stakeholder who needs it must ask each unit to add them, and units don't know everyone who needs their status. We believe this, but haven't confirmed it with users.

**Output**
- A list of every unit that publishes to the status dataset.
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
| 2.3 | Success | The CSpOC watch officer follows Unit A | They unsubscribe | Unit A leaves their board and raises no more alerts for them. Unit A's reporting is unchanged |
| 2.4 | Failure | The subscription cannot be saved | The watch officer subscribes to Unit A | They are told it was not saved, and their board is unchanged |
| 2.5 | Empty | No unit has published to the dataset yet | The watch officer opens the unit list | The list says no units are publishing yet |
| 2.6 | In progress | The watch officer has just subscribed to Unit A | Unit A's latest report is still loading | Unit A is shown as loading, not as having no status |

---

## Story 3 — See every unit's status in one place

**As a** watch officer, **I want** one view of the current OPSCAP and SYSCAP of every unit I follow, **so that** I can answer "what can we do right now?" without collecting reports by hand.

**Problem**
Status arrives through many channels, and the watch officer assembles it into a slide or spreadsheet by hand. That picture is out of date as soon as it is built, and nobody can tell how old each line is.

**Output**
- A status board listing each unit the watch officer follows, with its latest OPSCAP, each system's SYSCAP, the reason and ETRO for anything at PMC or NMC, and when it was last reported.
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
| 3.1 | Success | The watch officer follows Units A and B but not Unit C, and all three have reported | They open the board | Units A and B each show their latest OPSCAP, SYSCAP per system, reason, ETRO and time of report. Unit C is not listed |
| 3.2 | Success | Unit A submits a new report while the board is open | The board updates | Unit A's row shows the new report without a page reload |
| 3.3 | Success | The watch officer filters to NMC | The filter is applied | Only units or systems at NMC are listed |
| 3.4 | Empty | The watch officer follows no units yet | They open the board | The board says they follow no units and links to the unit list (see Story 2) |
| 3.5 | Failure | The board loses its connection | The watch officer is viewing it | A banner shows that the board is disconnected and when it last updated. Data is not shown as current |
| 3.6 | In progress | A followed unit has a draft that is not submitted | The watch officer views the board | The draft is not shown. The unit's last published report is |
| 3.7 | Empty | A followed unit has never reported | The watch officer opens the board | The unit is listed as "No report received", not left off |

---

## Story 4 — Be alerted when a unit degrades

**As a** watch officer, **I want** to be alerted as soon as the status of a unit I follow drops, **so that** I can act before it affects the mission.

**Problem**
A degradation is only noticed when someone reads the latest report or takes a call. On a busy floor, a drop from FMC to NMC can sit unseen.

**Output**
- An alert for every subscriber following the unit when a submitted report lowers the level of any reportable, from FMC to PMC or NMC, or from PMC to NMC. It shows the unit, the reportable, the old and new level, the reason and the ETRO.
- The alert stays until someone on that watch floor who has unit permission for the unit dismisses it (see Story 6).

**User outcome**
The watch officer learns about a degradation from the product, not from a phone call, and starts their response straight away.

**Impact**
Less time between a capability loss and a command response.

**Validation signal**
- *Problem is real:* for past degradations, compare the time of the change with the time a command acted on it.
- *Output works:* every drop in level raises an alert for every subscriber following the unit, and for nobody else.
- *Outcome reached:* the time from a published drop to a command's response shortens.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 4.1 | Success | CSpOC follows Unit A and NSDC does not. System 1 is at FMC | A report sets System 1 to NMC | CSpOC gets an alert showing Unit A, System 1, FMC to NMC, the reason and the ETRO. NSDC gets no alert |
| 4.2 | Success | Unit A, System 1 at NMC | A report sets System 1 to FMC | The board updates. It raises a notice, not an alert |
| 4.3 | Empty | Unit A, System 1 at PMC | A report keeps System 1 at PMC with a new ETRO | No alert. The board shows the new ETRO |
| 4.4 | In progress | An alert is raised | Nobody has dismissed it yet | It stays visible and shows how long it has been waiting |
| 4.5 | Failure | The watch officer's session is closed when the alert is raised | They next sign in | The alert is waiting for them |
| 4.6 | In progress | Unit A's reporter has drafted a change of System 1 from FMC to NMC but not submitted it | The watch officer views the board | No alert is raised, and System 1 still shows FMC |

---

## Story 5 — Look back at what was reported

**As a** watch officer, **I want** the full history of each unit's reports, **so that** I can reconstruct what we knew and when, for after-action reviews and trends.

**Problem**
Past status lives in inboxes, chat logs and overwritten spreadsheets. Rebuilding a timeline after an event is slow and incomplete.

**Output**
- A history for each unit, listing every report with its reportable, level, time of incident, reason, ETRO, the reporter and the publish time.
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
| 5.1 | Success | Unit A has submitted several reports | The watch officer opens Unit A's history | Every report is listed newest first, with reportable, level, time of incident, reason, ETRO, reporter and publish time |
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
- On each unit page, the product asks the shared identity service whether the user has unit permission before letting them record a status change, change or discard a draft, submit a report, submit a correction or dismiss one of the unit's alerts. The product keeps no permissions of its own.
- On a unit page where the user lacks unit permission, the data is read-only and the change controls are not offered.
- If the identity service cannot be reached, every change is refused, and the data can still be read.

**User outcome**
Users act for each of their units without asking someone else to do it. On other units' pages they read the data and cannot change it by mistake.

**Impact**
Subscribers can trust every report in the status dataset, because each one was made by someone permitted for that unit.

**Validation signal**
- *Problem is real:* ask subscribers whether they would act on a status without knowing who may submit it, and count the users who act for more than one unit.
- *Output works:* every change in the status dataset was made by a user whom the identity service permitted for that unit at that time.
- *Outcome reached:* no report is later disowned as made by someone without permission, and users with several units change each of them without help.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 6.1 | Success | The user has unit permission for Unit A and is on Unit A's page | They record a status change, change a draft, discard a draft, submit, submit a correction or dismiss an alert (one case each) | The action is allowed |
| 6.2 | Success | The user has unit permission for Units A and B | They open each unit's page | Both pages offer the change controls |
| 6.3 | Failure | The user has unit permission for Unit A only and is on Unit B's page | They try each change (one case each) | The change controls are not offered, a change sent anyway is refused, and Unit B's data is unchanged but still readable |
| 6.4 | Empty | The user has no unit permission for any unit | They open any unit page | The page is read-only and says they have no unit permissions and how to request them from the identity service |
| 6.5 | Failure | The identity service cannot be reached | The user tries to submit on Unit A's page | The submission is refused with a message that permissions cannot be checked. The draft is kept, and the data is still readable |
| 6.6 | In progress | The user's unit permission for Unit A is removed while they have a draft open on Unit A's page | They submit | The submission is refused. The draft is kept and nothing is published |

---

## Story 7 — Hold a status change until it's confirmed

**As a** unit reporter, **I want** to record a status change as a draft and wait until I'm sure it's real before I submit it, **so that** the commands aren't flooded with false positives.

**Problem**
Reporting every change the moment it happens floods the commands with changes that turn out to be false positives. But waiting too long uses up the change-reporting time, which at its strictest is about 5 minutes. The reporter has no place to hold a change while they confirm it, and nothing shows them how long it has been since the incident.

**Output**
- On the unit page, the reporter records a status change: the reportable, its new status level and the time of incident. Only the levels that reportable allows are offered, and the time of incident cannot be in the future.
- Recording a status change drafts a report. Nothing is published until the draft is submitted (see Story 1).
- The draft shows how long it has been since the time of incident. The reporter can add a reason and an ETRO while they wait.
- If the change proves to be a false positive, the reporter discards the draft and nothing is sent.
- Only a user with unit permission for the unit may record a status change, or change or discard a draft (see Story 6).

**User outcome**
The reporter holds each change until they have confirmed it, and submits only the ones that are real.

**Impact**
The commands get fewer false alarms, so they can trust and act on each report they receive.

**Validation signal**
- *Problem is real:* count the reports sent today that were later reversed as false positives, and ask watch officers how often they acted on one.
- *Output works:* every draft comes from a status change with a reportable, an allowed level and a time of incident that is not in the future, and nothing in a draft is published before it is submitted.
- *Outcome reached:* fewer published reports are reversed as false positives, and the time from incident to published report stays within the change-reporting time.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 7.1 | Success | Unit A, System 1 at FMC | The reporter records a status change of System 1 to NMC, with a time of incident in the past | A draft holds the change and shows the time since the incident. Nothing is published |
| 7.2 | Success | A draft sets System 1 to NMC, and System 1 recovers before the draft is submitted | The reporter discards the draft | Nothing is published, and no subscriber ever sees the change |
| 7.3 | Failure | The time of incident is later than now | The reporter records the status change | Recording is refused with a message that the time of incident cannot be in the future. No draft is made |
| 7.4 | Failure | The reporter leaves out the reportable, the new level or the time of incident (one case each) | They record the status change | Recording is refused and the missing field is named. No draft is made |
| 7.5 | Failure | System 2 allows no PMC level | The reporter records a status change of System 2 | PMC is not offered, and a status change that sets it anyway is refused with the levels System 2 allows |
| 7.6 | Empty | A unit with no systems assigned | The reporter records a status change | Only OPSCAP is offered as the reportable, with a note that there are no systems to report and who to contact |
| 7.7 | In progress | A draft is waiting to be submitted | The reporter leaves the page and comes back | The draft is still there, unpublished, and shows the time since the incident |
| 7.8 | In progress | A draft for System 1 is waiting | The reporter records a status change for System 2 | A second draft is made. Each is submitted or discarded on its own |

---

## Story 8 — Correct a report I got wrong

**As a** unit reporter, **I want** to correct a report I submitted by mistake, **so that** subscribers act on the right status and can see what was corrected.

**Problem**
Today a wrong status can only be fixed with another email or call. Subscribers may miss the fix, or not know which version is right. We believe this, but haven't confirmed it with users.

**Output**
- From a published report, the reporter drafts a correction. It holds the same fields as any report and points at the report it corrects.
- The correction is submitted like any report (see Story 1). The report it corrects is never changed, and subscribers see the correction as the latest status.
- Only a user with unit permission for the unit may correct its reports (see Story 6).

**User outcome**
The reporter fixes a wrong report in the product instead of sending follow-up messages.

**Impact**
Subscribers' picture of capability is put right quickly, with a clear record of what was corrected and when.

**Validation signal**
- *Problem is real:* count the follow-up messages that correct an earlier status over a sample period.
- *Output works:* every correction points at the report it corrects, and the corrected report is unchanged.
- *Outcome reached:* corrections sent through email, chat or phone stop.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 8.1 | Success | Unit A published System 1 at NMC by mistake | The reporter submits a correction setting System 1 to FMC | The correction is published, linked to the original. Subscribers see System 1 at FMC, and the original is unchanged |
| 8.2 | Failure | A correction sets System 1 to PMC with no reason or ETRO | The reporter submits it | Submission is blocked and the missing fields are named. Nothing is published |
| 8.3 | Failure | A user tries to edit a published report directly | They save | The change is refused and they are pointed to "Submit a correction" |
| 8.4 | Empty | Unit A has no published reports | The reporter opens Unit A's page | No "Submit a correction" is offered |
| 8.5 | In progress | A correction has been drafted but not submitted | A subscriber views the board | They still see the original report |
