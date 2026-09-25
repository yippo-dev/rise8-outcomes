# OPSCAP / SYSCAP Status Reporting — User Stories

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP). Today each unit sends its status to the command that has tactical control of it, either the Combined Space Operations Center (CSpOC) or the National Space Defense Center (NSDC), and to other stakeholders such as its headquarters (HQ).

The product changes that. A unit publishes its status once, to the status dataset in Warp Core Secret. Commands and other stakeholders subscribe to the units they need. The dataset can go anywhere Warp Core data can go, and anyone cleared to see it may subscribe, so the product never needs to know who has tactical control of a unit or who else wants its status.

This spec says who sends and receives those reports, what gets in their way today, what we will ship, and how we will know it worked.

Each story is self-contained. Paste one story per Jira ticket, starting from its `##` heading. Ideas that are not yet planned are in [backlog.md](backlog.md).

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit who submits and updates the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a subscriber, usually a command such as CSpOC or NSDC, who uses unit status to plan, task and brief.

Developers and the customer (the program office and leadership who fund the work) are not users in this spec.

## Glossary

- **OPSCAP.** The unit's ability to perform its assigned mission.
- **SYSCAP.** The condition of a specific system the unit operates.
- **Reportable.** Anything whose status a unit reports: the unit's OPSCAP, or the SYSCAP of one of its systems. Each reportable has its own status levels and change-reporting time.
- **Status level.** One of Fully Mission Capable (FMC), Partially Mission Capable (PMC), Not Mission Capable (NMC) or Standby. Each reportable allows its own set: some have no Standby, some have no PMC, and some have no NMC. The criteria for each level are classified. The reporter applies them, and they never appear in this repo.
- **Status report.** One submission from a unit. It holds a status level for each of the unit's reportables, and for any reportable at PMC or NMC, a reason and an ETRO.
- **ETRO.** Estimated time to return operational: when the unit expects the capability to be restored.
- **Change-reporting time.** How soon after an incident a unit must report the change in status. It varies by reportable. The strictest is about 5 minutes.
- **Warp Core Secret.** The Palantir Foundry platform on SIPR where the product publishes its data.
- **Status dataset.** The dataset of status reports that the product publishes in Warp Core Secret. Units publish to it once, and never address a report to a particular command. It can go anywhere Warp Core data can go.
- **Subscriber.** A command or other stakeholder that subscribes to units in the status dataset. Commands such as CSpOC and NSDC are the main subscribers, and others include HQ. Anyone cleared to see the data may subscribe.
- **Unit page.** The page in the product for one unit. Every change to a unit's data is made on its page and scoped to that unit.
- **Shared identity service.** The identity service, run outside this product and shared with other products, that says which units a user may change. Its spec is not in this repo.
- **Unit permission.** A user's permission to change one unit's data on its unit page: its status levels, reports, corrections and alert dismissals. The shared identity service grants it unit by unit. A user may have it for several units, or for none. Reading a unit's data needs no unit permission.
- **Network.** The product runs on SIPR, the SECRET network. A one-way diode carries the status dataset up to the TOP SECRET network. Nothing comes back down through it.

## Open questions

1. How does Standby rank against PMC and NMC when deciding whether a status has dropped (Story 4)? Does Standby need a reason and an ETRO?
2. Where is the set of status levels each reportable allows kept, who maintains it, and how do changes reach the product?
3. How much of the change-reporting time may the product itself use, from the moment a reporter submits to the moment a subscriber sees the report, including the trip across the diode?
4. Who subscribes? The full list of subscribers is still being gathered.
5. Do subscribers view the status dataset through the product's own board, or through their own tools in Foundry? On the TOP SECRET network, what do they view it with?
6. Does a subscription belong to one watch officer or to their whole watch floor? Do subscribers follow whole units, or single reportables?
7. Does the identity service grant one unit permission per unit, or separate permissions for changing status, submitting, correcting and dismissing?
8. A watch officer at a command dismisses alerts about units they don't belong to. Do they get unit permission for those units? Does a dismissal clear the alert for them only, or for every subscriber?

## How to read a story

- **Problem.** What stops the user from reaching their goal.
- **Output.** What we build and ship.
- **User outcome.** How the user's behaviour or ability changes once they use the output.
- **Impact.** The mission result.
- **Validation signal.** The data that shows whether the problem is real and the output is working.
- **Test cases.** Inputs and expected results for the success, failure, empty and in-progress states.

---

## Story 1 — Report once, publish to every subscriber

**As a** unit reporter, **I want** to submit my unit's status once, **so that** every command and stakeholder that follows my unit gets the same report without my re-sending it.

**Problem**
Today the reporter may re-send the same status to the command that has tactical control of the unit and then to each other stakeholder, such as HQ, each in its own format, by email, chat or phone. After an incident the strictest change-reporting time is about 5 minutes, and every copy sent uses some of it. The copies can also disagree with each other.

**Output**
- A status report form listing each of the unit's reportables. It opens with the last submitted levels, so the reporter changes only what changed.
- Each reportable offers only the status levels it allows. PMC and NMC require a reason and an ETRO.
- Only a user with unit permission for the unit may change or submit the form (see Story 6).
- On submission, the report is published once to the status dataset in Warp Core Secret and carried across the diode to the TOP SECRET network. The reporter sees when it was published.

**User outcome**
The reporter submits one report and returns to the incident. They stop re-typing the same status into several channels.

**Impact**
Every subscriber acts on the same, consistent picture of unit capability. Units meet the change-reporting time, and reporting takes fewer operator hours.

**Validation signal**
- *Problem is real:* shadow reporters during a status change, and record how many recipients and channels they use and the time from the incident to the last copy sent.
- *Output works:* every submitted report appears in the status dataset once, with identical content on both networks, and every reportable accepts only its own levels.
- *Outcome reached:* reporters stop sending status through side channels such as email and chat, and the time from incident to published report stays within the change-reporting time.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 1.1 | Success | Unit A. OPSCAP FMC, System 1 FMC | The reporter submits | The report is published to the status dataset once, and the reporter sees "Published" with the time |
| 1.2 | Success | Unit A reports OPSCAP PMC and System 1 NMC, each with a reason and an ETRO | The reporter submits | The published report holds each level, reason and ETRO |
| 1.3 | Success | Unit A has submitted a report | A subscriber on the TOP SECRET network reads the dataset | The report arrives through the diode with the same content as on SECRET |
| 1.4 | Failure | System 2 allows no PMC level | The reporter tries to set System 2 to PMC | PMC is not offered for System 2, and a report that sets it anyway is rejected with the levels System 2 allows |
| 1.5 | Failure | OPSCAP PMC with no reason or ETRO | The reporter submits | Submission is blocked and the missing fields are named. Nothing is published |
| 1.6 | Failure | Warp Core Secret cannot be reached | The reporter submits | The report is held and shown as "Not published yet". It retries until it is published, and then shows the publish time |
| 1.7 | Empty | A unit with no systems assigned | The reporter opens the form | The form says there are no systems to report and who to contact, and it allows an OPSCAP-only report |
| 1.8 | In progress | The reporter has filled in part of the form | They leave the page and come back | The draft is still there and has not been published |

---

## Story 2 — Follow the units my command needs

**As a** watch officer, **I want** to subscribe to the units my command needs to follow, **so that** I get their status without asking each unit to add me to its distribution list.

**Problem**
Today a command or stakeholder gets a unit's status only if the unit sends it to them. A stakeholder who needs it must ask each unit to add them, and units don't know everyone who needs their status. We believe this, but haven't confirmed it with users.

**Output**
- A list of every unit that publishes to the status dataset.
- The watch officer subscribes to or unsubscribes from any unit on the list. The change takes effect straight away, and the unit does nothing.

**User outcome**
The watch officer sets up what they follow themselves. Units stop maintaining lists of who to send status to.

**Impact**
Any cleared command or stakeholder can get a unit's status without extra work from the unit, so more of the people who need the picture have it.

**Validation signal**
- *Problem is real:* count how many recipients each unit sends status to today, and how often a stakeholder asks to be added or finds out they were missed.
- *Output works:* every subscription change shows on the subscriber's board straight away, with no change to what the unit does.
- *Outcome reached:* stakeholders who were missing out start subscribing, and units stop keeping distribution lists.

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
- An alert for every subscriber following the unit when a report lowers the level of any reportable, from FMC to PMC or NMC, or from PMC to NMC. It shows the unit, the reportable, the old and new level, the reason and the ETRO.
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

---

## Story 5 — Look back at what was reported

**As a** watch officer, **I want** the full history of each unit's reports, **so that** I can reconstruct what we knew and when, for after-action reviews and trends.

**Problem**
Past status lives in inboxes, chat logs and overwritten spreadsheets. Rebuilding a timeline after an event is slow and incomplete.

**Output**
- A history for each unit, listing every report with its levels, reason, ETRO, the reporter and the publish time.
- Reports are never edited in place. A correction is a new report that points at the one it corrects. Submitting one needs unit permission for the unit (see Story 6).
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
| 5.1 | Success | Unit A has submitted several reports | The watch officer opens Unit A's history | Every report is listed newest first, with levels, reason, ETRO, reporter and publish time |
| 5.2 | Success | A reporter corrects an earlier report | The history is viewed | The original stays, and the correction is shown as a new report linked to it |
| 5.3 | Success | A date range is chosen | The history is exported | The file holds exactly the reports in that range |
| 5.4 | Empty | Unit B has never reported | Its history is opened | The page says there are no reports for Unit B |
| 5.5 | Failure | A user tries to change a published report | They save | The change is refused and they are pointed to "Submit a correction" |
| 5.6 | In progress | A large export is being generated | The watch officer waits | Progress is shown, and the file is offered when it is ready |

---

## Story 6 — Change only the units I have permission for

**As a** unit reporter or watch officer, **I want** to change the data of exactly the units I have permission for, **so that** I can act for each of my units and nobody without permission can change a unit's status.

**Problem**
If anyone who can see a unit's status could also change it, subscribers could not trust that a report came from someone allowed to make it. Some people act for several units and need to change each of them, while others act for none. We believe subscribers need this trust, but haven't confirmed it with users.

**Output**
- On each unit page, the product asks the shared identity service whether the user has unit permission before letting them change a status level, submit a report, submit a correction or dismiss one of the unit's alerts. The product keeps no permissions of its own.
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
| 6.1 | Success | The user has unit permission for Unit A and is on Unit A's page | They change a status level, submit, submit a correction or dismiss an alert (one case each) | The action is allowed |
| 6.2 | Success | The user has unit permission for Units A and B | They open each unit's page | Both pages offer the change controls |
| 6.3 | Failure | The user has unit permission for Unit A only and is on Unit B's page | They try each change (one case each) | The change controls are not offered, a change sent anyway is refused, and Unit B's data is unchanged but still readable |
| 6.4 | Empty | The user has no unit permission for any unit | They open any unit page | The page is read-only and says they have no unit permissions and how to request them from the identity service |
| 6.5 | Failure | The identity service cannot be reached | The user tries to submit on Unit A's page | The submission is refused with a message that permissions cannot be checked. The draft is kept, and the data is still readable |
| 6.6 | In progress | The user's unit permission for Unit A is removed while they have a draft open on Unit A's page | They submit | The submission is refused. The draft is kept and nothing is published |
