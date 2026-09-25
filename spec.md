# OPSCAP / SYSCAP Status Reporting — User Stories

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP) to the higher command that has tactical control of them. For some units that is the Combined Space Operations Center (CSpOC), and for others it is the National Space Defense Center (NSDC), never both. Units also send the same reports to other stakeholders, such as their headquarters (HQ), but the command is the primary receiver. This spec says who sends and receives those reports, what gets in their way today, what we will ship, and how we will know it worked.

Each story is self-contained. Paste one story per Jira ticket, starting from its `##` heading.

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit who submits and updates the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a receiving command (CSpOC or NSDC) who uses the status of the units it controls to plan, task and brief.

Developers and the customer (the program office and leadership who fund the work) are not users in this spec.

## Glossary

- **OPSCAP.** The unit's ability to perform its assigned mission.
- **SYSCAP.** The condition of a specific system the unit operates.
- **Status level.** Green (fully capable), Yellow (degraded) or Red (not capable). See Open question 1.
- **Status report.** One submission from a unit. It holds the unit's OPSCAP, the SYSCAP of each of its systems, and for any level below Green, a reason and an ETIC.
- **ETIC.** Estimated time in commission: when the unit expects the capability to be restored.
- **Receiving command.** The one higher command that has tactical control of a unit and is the primary receiver of its reports: CSpOC or NSDC, never both.
- **Additional recipient.** Any other stakeholder that also receives a unit's reports, such as the unit's HQ. It is not a receiving command. See Open question 4.
- **Recipient.** The receiving command or an additional recipient.
- **Overdue.** A unit that has not reported within the required reporting interval.

## Open questions

1. What are the exact status levels and definitions for OPSCAP and SYSCAP in the governing reporting instruction?
2. What is the required reporting interval, and what counts as a status change that must be reported straight away?
3. Which command has tactical control of each unit, where is that recorded, and how does the product learn when it changes?
4. Who are the additional recipients for each unit (HQ and who else)? What do they need from the product: the report only, or also acknowledgement, alerts and a status board? Are their staff users who need stories of their own?
5. On which network(s) does the product run, and how do reports reach a recipient on another enclave?
6. Who may acknowledge a report on behalf of a receiving command?

## How to read a story

- **Problem.** What stops the user from reaching their goal.
- **Output.** What we build and ship.
- **User outcome.** How the user's behaviour or ability changes once they use the output.
- **Impact.** The mission result.
- **Validation signal.** The data that shows whether the problem is real and the output is working.
- **Test cases.** Inputs and expected results for the success, failure, empty and in-progress states.

---

## Story 1 — Report once, reach everyone who needs it

**As a** unit reporter, **I want** to submit my unit's OPSCAP and SYSCAP once, **so that** my receiving command and every additional recipient, such as HQ, get the same report without my re-sending it.

**Problem**
Today the reporter may re-send the same status to the receiving command and then to each other stakeholder, such as HQ, each in its own format, by email, chat or phone. That takes time during an outage, and the copies can disagree with each other.

**Output**
- A status report form with the unit's OPSCAP, the SYSCAP of each of its systems, and a reason and ETIC for anything below Green.
- On submission, the report is routed to the unit's one receiving command (CSpOC or NSDC, whichever has tactical control) and to each of its additional recipients. It goes to no other command.

**User outcome**
The reporter submits one report and returns to the outage. They stop re-typing the same status into several channels.

**Impact**
The receiving command and the other stakeholders act on the same, consistent picture of unit capability, and reporting takes fewer operator hours.

**Validation signal**
- *Problem is real:* shadow reporters during a status change, and record how many recipients and channels they use and how long reporting takes.
- *Output works:* every submitted report reaches the unit's receiving command and each additional recipient with identical content, and no other command.
- *Outcome reached:* reporters stop sending status through side channels such as email and chat.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 1.1 | Success | Unit A's receiving command is CSpOC and its additional recipient is HQ A. OPSCAP Green, System 1 Green | The reporter submits | The report is delivered to CSpOC and HQ A with the same content and a submission time. NSDC does not receive it |
| 1.2 | Success | Unit B's receiving command is NSDC and it has no additional recipients. OPSCAP Green | The reporter submits | The report is delivered to NSDC only |
| 1.3 | Success | Unit A reports OPSCAP Yellow, System 1 Yellow, with a reason and an ETIC | The reporter submits | CSpOC and HQ A each receive the level, reason and ETIC |
| 1.4 | Failure | OPSCAP Yellow with no reason or ETIC | The reporter submits | Submission is blocked and the missing fields are named. Nothing is sent |
| 1.5 | Failure | The network to HQ A is down | Unit A's reporter submits | CSpOC receives the report. The reporter sees that HQ A delivery is pending, and it retries until it is delivered |
| 1.6 | Failure | Unit C has no receiving command on record | The reporter submits | Submission is blocked with a message that the unit has no receiving command and who to contact. Nothing is sent |
| 1.7 | Empty | A unit with no systems assigned | The reporter opens the form | The form says there are no systems to report and who to contact, and it allows an OPSCAP-only report |
| 1.8 | In progress | The reporter has filled in part of the form | They leave the page and come back | The draft is still there and has not been sent |

---

## Story 2 — Know the report landed

**As a** unit reporter, **I want** to see that my receiving command got and acknowledged my report, and that each additional recipient got it, **so that** I don't have to call to confirm.

**Problem**
Once a report is sent, the reporter cannot tell whether anyone at the receiving command has seen it, or whether it reached HQ. The usual fix is a follow-up phone call, which ties up the unit's floor and the command's.

**Output**
- Each report shows its state per recipient, with the time of each: sent or delivered for every recipient, and acknowledged for the receiving command.
- The receiving command's watch officer acknowledges a report with one action.

**User outcome**
The reporter checks the report's state instead of calling. They follow up only when an acknowledgement doesn't arrive.

**Impact**
Fewer confirmation calls between units and their receiving command, and a record of when the command knew about each change.

**Validation signal**
- *Problem is real:* log confirmation calls between units and their receiving command, and between units and HQ, over a sample period.
- *Output works:* every delivered report shows its delivery state per recipient, and who at the receiving command acknowledged it and when.
- *Outcome reached:* confirmation calls fall after launch.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 2.1 | Success | A report from Unit A is delivered to CSpOC, its receiving command | The CSpOC watch officer acknowledges it | The reporter sees "Acknowledged" with the officer's name and the time |
| 2.2 | In progress | A report from Unit A is delivered to CSpOC and HQ A, and nobody at CSpOC has acknowledged it | The reporter views the report | CSpOC shows Delivered and not yet acknowledged, with how long it has waited. HQ A shows Delivered |
| 2.3 | Failure | Delivery to HQ A failed | The reporter views the report | HQ A shows "Not delivered", with the reason and the retry state |
| 2.4 | Failure | A CSpOC user without acknowledge rights | They try to acknowledge | The action is refused and the report stays unacknowledged |
| 2.5 | Failure | An NSDC watch officer, when CSpOC is Unit A's receiving command | They try to acknowledge Unit A's report | The action is refused, because only the receiving command may acknowledge. The report stays unacknowledged |
| 2.6 | Empty | The unit has not submitted a report yet | The reporter opens report history | The page says no reports have been sent and links to the form |

---

## Story 3 — See every unit's status in one place

**As a** watch officer, **I want** one view of the current OPSCAP and SYSCAP of every unit my command has tactical control of, **so that** I can answer "what can we do right now?" without collecting reports by hand.

**Problem**
Status arrives through many channels, and the watch officer assembles it into a slide or spreadsheet by hand. That picture is out of date as soon as it is built, and nobody can tell how old each line is.

**Output**
- A status board listing each unit for which the command is the receiving command, with its latest OPSCAP, each system's SYSCAP, the reason and ETIC for anything below Green, and when it was last reported.
- The board can be filtered by status level and sorted by the time of the last report.

**User outcome**
The watch officer briefs and plans straight from the board. They stop keeping a separate status slide or spreadsheet.

**Impact**
Commanders make tasking and defence decisions on current capability, sooner.

**Validation signal**
- *Problem is real:* measure how long it takes to build the current status product and how old its oldest line is when it is briefed.
- *Output works:* the board matches each unit's latest submitted report.
- *Outcome reached:* watch officers brief from the board and retire the manual status product.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 3.1 | Success | Units A and B, controlled by CSpOC, and Unit C, controlled by NSDC, have each submitted a report | The CSpOC watch officer opens the board | Units A and B each show their latest OPSCAP, SYSCAP per system, reason, ETIC and time of report. Unit C is not listed |
| 3.2 | Success | Unit A submits a new report while the board is open | The board updates | Unit A's row shows the new report without a page reload |
| 3.3 | Success | The watch officer filters to Red | The filter is applied | Only units or systems at Red are listed |
| 3.4 | Empty | No unit controlled by this command has reported yet | The watch officer opens the board | The board says no reports have been received and lists the units expected to report |
| 3.5 | Failure | The board loses its connection | The watch officer is viewing it | A banner shows that the board is disconnected and when it last updated. Data is not shown as current |
| 3.6 | In progress | A unit has a draft that is not submitted | The watch officer views the board | The draft is not shown. The unit's last submitted report is |

---

## Story 4 — Be alerted when a unit degrades

**As a** watch officer, **I want** to be alerted as soon as a unit's OPSCAP or SYSCAP drops, **so that** I can act before it affects the mission.

**Problem**
A degradation is only noticed when someone reads the latest report or takes a call. On a busy floor, a drop from Green to Red can sit unseen.

**Output**
- An alert at the unit's receiving command when a report lowers any status level. It shows the unit, the system, the old and new level, the reason and the ETIC.
- The alert stays until someone acknowledges it (see Story 2).

**User outcome**
The watch officer learns about a degradation from the product, not from a phone call, and starts their response straight away.

**Impact**
Less time between a capability loss and a command response.

**Validation signal**
- *Problem is real:* for past degradations, compare the time of the change with the time the receiving command acted on it.
- *Output works:* every drop in level raises an alert at the unit's receiving command, and at no other command.
- *Outcome reached:* the time from report to acknowledgement shortens.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 4.1 | Success | Unit A, controlled by CSpOC, with System 1 at Green | A report sets System 1 to Red | CSpOC gets an alert showing Unit A, System 1, Green to Red, the reason and the ETIC. NSDC gets no alert |
| 4.2 | Success | Unit A, System 1 at Red | A report sets System 1 to Green | The board updates. It raises a notice, not an alert |
| 4.3 | Empty | Unit A, System 1 at Yellow | A report keeps System 1 at Yellow with a new ETIC | No alert. The board shows the new ETIC |
| 4.4 | In progress | An alert is raised | Nobody has acknowledged it yet | It stays visible and shows how long it has been waiting |
| 4.5 | Failure | The watch officer's session is closed when the alert is raised | They next sign in | The unacknowledged alert is waiting for them |

---

## Story 5 — Spot units that have gone quiet

**As a** watch officer, **I want** units that haven't reported within the required interval flagged as overdue, **so that** I never mistake old status for current status.

**Problem**
A missing report looks the same as a unit that has nothing to report. The watch officer may be briefing a status that is hours or days old without knowing.

**Output**
- A unit that has not reported within the required reporting interval is marked Overdue on the board, with the time of its last report.
- The unit reporter sees a reminder before their unit becomes overdue.

**User outcome**
The watch officer chases overdue units by exception instead of checking each unit by hand. Reporters submit on time without a call from higher headquarters.

**Impact**
The command's picture of capability stays current, and fewer decisions rest on stale status.

**Validation signal**
- *Problem is real:* sample past briefings for status lines older than the required interval.
- *Output works:* every unit past the interval is shown as Overdue, and no unit within it is.
- *Outcome reached:* the share of units reporting on time rises.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 5.1 | Success | Unit A reported within the interval | The board is viewed | Unit A is not marked Overdue |
| 5.2 | Failure | Unit A's last report is older than the interval | The board is viewed | Unit A is marked Overdue with the time of its last report |
| 5.3 | In progress | Unit A is close to its due time | The reporter signs in | The reporter sees a reminder with the time the report is due |
| 5.4 | Success | Unit A is Overdue | Unit A submits a report | The Overdue mark clears |
| 5.5 | Empty | A unit is expected to report but never has | The board is viewed | The unit is listed as "No report received", not left off |

---

## Story 6 — Look back at what was reported

**As a** watch officer, **I want** the full history of each unit's reports, **so that** I can reconstruct what we knew and when, for after-action reviews and trends.

**Problem**
Past status lives in inboxes, chat logs and overwritten spreadsheets. Rebuilding a timeline after an event is slow and incomplete.

**Output**
- A history for each unit, listing every report with its levels, reason, ETIC, the reporter, the submission time and its acknowledgements.
- Reports are never edited in place. A correction is a new report that points at the one it corrects.
- The history can be exported for after-action review.

**User outcome**
The watch officer builds an event timeline from the product in minutes and stops searching email and chat.

**Impact**
Faster, better-supported after-action reviews, and trends that expose systems that keep degrading.

**Validation signal**
- *Problem is real:* time how long it takes to reconstruct one past event's status timeline today.
- *Output works:* each unit's history holds every submitted report, in order, with none missing or altered.
- *Outcome reached:* after-action reviews cite the product's history as their source.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 6.1 | Success | Unit A has submitted several reports | The watch officer opens Unit A's history | Every report is listed newest first, with levels, reason, ETIC, reporter, time and acknowledgements |
| 6.2 | Success | A reporter corrects an earlier report | The history is viewed | The original stays, and the correction is shown as a new report linked to it |
| 6.3 | Success | A date range is chosen | The history is exported | The file holds exactly the reports in that range |
| 6.4 | Empty | Unit B has never reported | Its history is opened | The page says there are no reports for Unit B |
| 6.5 | Failure | A user tries to change a submitted report | They save | The change is refused and they are pointed to "Submit a correction" |
| 6.6 | In progress | A large export is being generated | The watch officer waits | Progress is shown, and the file is offered when it is ready |
