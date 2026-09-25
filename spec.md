# OPSCAP / SYSCAP Status Reporting — User Stories

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP). Today each unit sends its status to the command that has tactical control of it, either the Combined Space Operations Center (CSpOC) or the National Space Defense Center (NSDC), and to other stakeholders such as its headquarters (HQ).

The product changes that. A unit publishes its status once, to the status feed. Commands and other stakeholders subscribe to the units they need. Anyone cleared to see the data may subscribe, so the product never needs to know who has tactical control of a unit or who else wants its status.

This spec says who sends and receives those reports, what gets in their way today, what we will ship, and how we will know it worked.

Each story is self-contained. Paste one story per Jira ticket, starting from its `##` heading. Ideas that are not yet planned are in [backlog.md](backlog.md).

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit who submits and updates the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a subscriber, usually a command such as CSpOC or NSDC, who uses unit status to plan, task and brief.

Developers and the customer (the program office and leadership who fund the work) are not users in this spec.

## Glossary

- **OPSCAP.** The unit's ability to perform its assigned mission.
- **SYSCAP.** The condition of a specific system the unit operates.
- **Reportable.** Anything whose status a unit reports: the unit's OPSCAP, or the SYSCAP of one of its systems. Each reportable has its own status levels, reporting interval and change-reporting time.
- **Status level.** One of Fully Mission Capable (FMC), Partially Mission Capable (PMC), Not Mission Capable (NMC) or Standby. Each reportable allows its own set: some have no Standby, some have no PMC, and some have no NMC. The criteria for each level are classified. The reporter applies them, and they never appear in this repo.
- **Status report.** One submission from a unit. It holds a status level for each of the unit's reportables, and for any reportable at PMC or NMC, a reason and an ETIC.
- **ETIC.** Estimated time in commission: when the unit expects the capability to be restored.
- **Reporting interval.** The longest a reportable may go without a report. It is set for each reportable. The real values are classified. The product reads them from configuration on the classified network, and tests use placeholder values.
- **Change-reporting time.** How soon after an incident a unit must report the change in status. It varies by reportable. The strictest is about 5 minutes.
- **Overdue.** A reportable that has not been reported within its reporting interval.
- **Status feed.** The dataset of status reports that the product publishes. Units publish to it once. They never address a report to a particular command.
- **Subscriber.** A command or other stakeholder that subscribes to units in the status feed. Commands such as CSpOC and NSDC are the main subscribers, and others include HQ. Anyone cleared to see the data may subscribe.
- **Network.** The product runs on the SECRET network. A one-way diode carries the status feed up to the TOP SECRET network. Nothing comes back down through it.

## Open questions

1. How does Standby rank against PMC and NMC when deciding whether a status has dropped (Story 4)? Does Standby need a reason and an ETIC?
2. Who maintains each reportable's status levels and reporting interval in the configuration on the classified network, and how do changes reach the product?
3. How much of the change-reporting time may the product itself use, from the moment a reporter submits to the moment a subscriber sees the report, including the trip across the diode?
4. Who subscribes? The full list of subscribers is still being gathered.
5. Do subscribers view the feed through the product's own board, or pull it into their own tools? On the TOP SECRET network, what do they view it with?
6. Does a subscription belong to one watch officer or to their whole watch floor? Do subscribers follow whole units, or single reportables?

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
- Each reportable offers only the status levels it allows. PMC and NMC require a reason and an ETIC.
- On submission, the report is published once to the status feed and carried across the diode to the TOP SECRET network. The reporter sees when it was published.

**User outcome**
The reporter submits one report and returns to the incident. They stop re-typing the same status into several channels.

**Impact**
Every subscriber acts on the same, consistent picture of unit capability. Units meet the change-reporting time, and reporting takes fewer operator hours.

**Validation signal**
- *Problem is real:* shadow reporters during a status change, and record how many recipients and channels they use and the time from the incident to the last copy sent.
- *Output works:* every submitted report appears in the status feed once, with identical content on both networks, and every reportable accepts only its own levels.
- *Outcome reached:* reporters stop sending status through side channels such as email and chat, and the time from incident to published report stays within the change-reporting time.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 1.1 | Success | Unit A. OPSCAP FMC, System 1 FMC | The reporter submits | The report is published to the status feed once, and the reporter sees "Published" with the time |
| 1.2 | Success | Unit A reports OPSCAP PMC and System 1 NMC, each with a reason and an ETIC | The reporter submits | The published report holds each level, reason and ETIC |
| 1.3 | Success | Unit A has submitted a report | A subscriber on the TOP SECRET network reads the feed | The report arrives through the diode with the same content as on SECRET |
| 1.4 | Failure | System 2 allows no PMC level | The reporter tries to set System 2 to PMC | PMC is not offered for System 2, and a report that sets it anyway is rejected with the levels System 2 allows |
| 1.5 | Failure | OPSCAP PMC with no reason or ETIC | The reporter submits | Submission is blocked and the missing fields are named. Nothing is published |
| 1.6 | Failure | The status feed cannot be reached | The reporter submits | The report is held and shown as "Not published yet". It retries until it is published, and then shows the publish time |
| 1.7 | Empty | A unit with no systems assigned | The reporter opens the form | The form says there are no systems to report and who to contact, and it allows an OPSCAP-only report |
| 1.8 | In progress | The reporter has filled in part of the form | They leave the page and come back | The draft is still there and has not been published |

---

## Story 2 — Follow the units my command needs

**As a** watch officer, **I want** to subscribe to the units my command needs to follow, **so that** I get their status without asking each unit to add me to its distribution list.

**Problem**
Today a command or stakeholder gets a unit's status only if the unit sends it to them. A stakeholder who needs it must ask each unit to add them, and units don't know everyone who needs their status. We believe this, but haven't confirmed it with users.

**Output**
- A list of every unit that publishes to the status feed.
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
| 2.1 | Success | Unit A publishes to the feed, and the CSpOC watch officer does not follow it | They subscribe to Unit A | Unit A appears on their board with its latest report |
| 2.2 | Success | Watch officers at CSpOC and NSDC both follow Unit A | Unit A submits a report | Both see the same report |
| 2.3 | Success | The CSpOC watch officer follows Unit A | They unsubscribe | Unit A leaves their board and raises no more alerts for them. Unit A's reporting is unchanged |
| 2.4 | Failure | The subscription cannot be saved | The watch officer subscribes to Unit A | They are told it was not saved, and their board is unchanged |
| 2.5 | Empty | No unit has published to the feed yet | The watch officer opens the unit list | The list says no units are publishing yet |
| 2.6 | In progress | The watch officer has just subscribed to Unit A | Unit A's latest report is still loading | Unit A is shown as loading, not as having no status |

---

## Story 3 — See every unit's status in one place

**As a** watch officer, **I want** one view of the current OPSCAP and SYSCAP of every unit I follow, **so that** I can answer "what can we do right now?" without collecting reports by hand.

**Problem**
Status arrives through many channels, and the watch officer assembles it into a slide or spreadsheet by hand. That picture is out of date as soon as it is built, and nobody can tell how old each line is.

**Output**
- A status board listing each unit the watch officer follows, with its latest OPSCAP, each system's SYSCAP, the reason and ETIC for anything at PMC or NMC, and when it was last reported.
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
| 3.1 | Success | The watch officer follows Units A and B but not Unit C, and all three have reported | They open the board | Units A and B each show their latest OPSCAP, SYSCAP per system, reason, ETIC and time of report. Unit C is not listed |
| 3.2 | Success | Unit A submits a new report while the board is open | The board updates | Unit A's row shows the new report without a page reload |
| 3.3 | Success | The watch officer filters to NMC | The filter is applied | Only units or systems at NMC are listed |
| 3.4 | Empty | The watch officer follows no units yet | They open the board | The board says they follow no units and links to the unit list (see Story 2) |
| 3.5 | Failure | The board loses its connection | The watch officer is viewing it | A banner shows that the board is disconnected and when it last updated. Data is not shown as current |
| 3.6 | In progress | A followed unit has a draft that is not submitted | The watch officer views the board | The draft is not shown. The unit's last published report is |

---

## Story 4 — Be alerted when a unit degrades

**As a** watch officer, **I want** to be alerted as soon as the status of a unit I follow drops, **so that** I can act before it affects the mission.

**Problem**
A degradation is only noticed when someone reads the latest report or takes a call. On a busy floor, a drop from FMC to NMC can sit unseen.

**Output**
- An alert for every subscriber following the unit when a report lowers the level of any reportable, from FMC to PMC or NMC, or from PMC to NMC. It shows the unit, the reportable, the old and new level, the reason and the ETIC.
- The alert stays until someone on that watch floor dismisses it.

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
| 4.1 | Success | CSpOC follows Unit A and NSDC does not. System 1 is at FMC | A report sets System 1 to NMC | CSpOC gets an alert showing Unit A, System 1, FMC to NMC, the reason and the ETIC. NSDC gets no alert |
| 4.2 | Success | Unit A, System 1 at NMC | A report sets System 1 to FMC | The board updates. It raises a notice, not an alert |
| 4.3 | Empty | Unit A, System 1 at PMC | A report keeps System 1 at PMC with a new ETIC | No alert. The board shows the new ETIC |
| 4.4 | In progress | An alert is raised | Nobody has dismissed it yet | It stays visible and shows how long it has been waiting |
| 4.5 | Failure | The watch officer's session is closed when the alert is raised | They next sign in | The alert is waiting for them |

---

## Story 5 — Spot units that have gone quiet

**As a** watch officer, **I want** anything that hasn't been reported within its reporting interval flagged as overdue, **so that** I never mistake old status for current status.

**Problem**
A missing report looks the same as a unit that has nothing to report. The watch officer may be briefing a status that is hours or days old without knowing.

**Output**
- A reportable that has not been reported within its own reporting interval is marked Overdue on the board, with the time of its last report.
- The unit reporter sees a reminder before any of their unit's reportables becomes overdue.

**User outcome**
The watch officer chases overdue units by exception instead of checking each unit by hand. Reporters submit on time without a call from a subscriber.

**Impact**
The subscriber's picture of capability stays current, and fewer decisions rest on stale status.

**Validation signal**
- *Problem is real:* sample past briefings for status lines older than their reporting interval.
- *Output works:* every reportable past its interval is shown as Overdue, and none within it is.
- *Outcome reached:* the share of reportables reported on time rises.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 5.1 | Success | Every reportable of Unit A was reported within its interval | The board is viewed | Nothing of Unit A's is marked Overdue |
| 5.2 | Failure | System 1 and System 2 of Unit A have different intervals. System 1's last report is older than its interval, and System 2's is not | The board is viewed | System 1 is marked Overdue with the time of its last report. System 2 is not |
| 5.3 | In progress | A reportable of Unit A is close to its due time | The reporter signs in | The reporter sees a reminder naming the reportable and the time its report is due |
| 5.4 | Success | Unit A's System 1 is Overdue | Unit A submits a report | The Overdue mark clears |
| 5.5 | Empty | A followed unit has never reported | The board is viewed | The unit is listed as "No report received", not left off |

---

## Story 6 — Look back at what was reported

**As a** watch officer, **I want** the full history of each unit's reports, **so that** I can reconstruct what we knew and when, for after-action reviews and trends.

**Problem**
Past status lives in inboxes, chat logs and overwritten spreadsheets. Rebuilding a timeline after an event is slow and incomplete.

**Output**
- A history for each unit, listing every report with its levels, reason, ETIC, the reporter and the publish time.
- Reports are never edited in place. A correction is a new report that points at the one it corrects.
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
| 6.1 | Success | Unit A has submitted several reports | The watch officer opens Unit A's history | Every report is listed newest first, with levels, reason, ETIC, reporter and publish time |
| 6.2 | Success | A reporter corrects an earlier report | The history is viewed | The original stays, and the correction is shown as a new report linked to it |
| 6.3 | Success | A date range is chosen | The history is exported | The file holds exactly the reports in that range |
| 6.4 | Empty | Unit B has never reported | Its history is opened | The page says there are no reports for Unit B |
| 6.5 | Failure | A user tries to change a published report | They save | The change is refused and they are pointed to "Submit a correction" |
| 6.6 | In progress | A large export is being generated | The watch officer waits | Progress is shown, and the file is offered when it is ready |
