# OPSCAP / SYSCAP Status Reporting — User Stories

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP). Today each unit sends its status to the command that has tactical control of it, either the Combined Space Operations Center (CSpOC) or the National Space Defense Center (NSDC), and to other stakeholders such as its headquarters (HQ).

The product changes that. A unit publishes its status once, to the published dataset in Warp Core Secret. Commands and other stakeholders read it in their own products. The dataset can go anywhere Warp Core data can go, and anyone cleared to see it may use it, so the product never needs to know who has tactical control of a unit or who else wants its status.

This spec says who sends and receives those reports, what gets in their way today, what we will ship, and how we will know it worked.

## What subscribers build

Subscribers' own development teams integrate the published dataset into their products and build their own dashboards on it. Choosing which units to follow, showing their status on a board, alerting when a unit degrades, flagging status that is overdue, and acknowledging a report are theirs to build, so this spec has no stories for them.

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit who submits and updates the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a subscriber, usually a command such as CSpOC or NSDC, who uses unit status, through their own command's products, to plan, task and brief.

Developers and the customer (the program office and leadership who fund the work) are not users in this spec.

## Using this spec

Stories are grouped by theme, and within a theme they follow the order the user meets them. A story keeps its number wherever it sits, so the numbers are not in sequence. Each story is self-contained: paste one story per Jira ticket, starting from its `##` heading. Stories that are not yet planned are in [backlog.md](backlog.md), under the same themes, and the assumptions and risks that backlog stories address are in [assumptions.md](assumptions.md).

Each story has these parts:

- **Problem.** What stops the user from reaching their goal.
- **Output.** What we build and ship.
- **User outcome.** How the user's behaviour or ability changes once they use the output.
- **Impact.** The mission result.
- **Validation signal.** Validation cases that say how we measure whether the problem is real, the output works, the user outcome is reached and each assumption the story tests holds, what result confirms it, and what we do if it doesn't.
- **Test cases.** Inputs and expected results for the success, failure, empty and in-progress states, and the reverted state when something can be undone.

## Glossary

### Reportables

- **Reportable.** Anything whose status a unit reports. Every reportable is either OPSCAP or SYSCAP, and a unit may have several of each (see A24). Each reportable has its own status levels, timing standard and classification.
- **OPSCAP.** Operational capability: a kind of reportable for a unit's ability to perform an assigned mission.
- **SYSCAP.** System capability: a kind of reportable for the condition of a system the unit operates.
- **Status level.** One of Fully Mission Capable (FMC), Partially Mission Capable (PMC), Not Mission Capable (NMC) or Standby. Each reportable allows its own set: some have no Standby, some have no PMC, and some have no NMC. The criteria for each level are classified. The reporter applies them, and they never appear in this repo.
- **Classification.** Every reportable has a predefined classification, and its status changes have the same one. It controls who may see the reportable, its status changes and its reports. A report also has its own classification, which the reporter sets as one of the report fields.

### Reporting a status change

- **Status change.** A change in one reportable's status, recorded by the unit reporter. It holds the reportable, the new status level (one the reportable allows) and the time of incident. It has the same classification as its reportable.
- **Time of incident.** When the status actually changed. It cannot be in the future.
- **Status report.** One status change as the unit reports it. Its reportable, status and time of incident come from the status change and cannot be edited. The reporter adds the report fields, and every required one is needed to submit. The flow is always status change, then draft, then submission: recording a status change drafts a report, and submitting the report publishes its first version. A report has one or more versions, and subscribers see its latest version.
- **Report fields.** What the reporter adds to a status report. Five are required: the status reason (why the reportable is at its status), the mission impact (how that affects the unit's mission), the actions taken (what the unit has done about it), the ETRO, and the report's classification. The ETRO is required only when the status is not FMC. At FMC it is optional. Any other report field is optional and may be left empty.
- **ETRO.** Estimated time to return operational: when the unit expects the capability to be restored.
- **Draft.** A status report that has not been submitted. It is never published, so subscribers never see it. The reporter submits or dismisses it.
- **Waiting period.** The time a unit may deliberately wait between a status change and submitting its report, so that a change that turns out to be a false positive never reaches a subscriber.
- **Timing standard.** How soon after an incident a unit must report a status change to the command that has tactical control of it. It varies by reportable, and the strictest is about 5 minutes. It applies only to that command, not to other subscribers.
- **Version.** One submitted state of a report. Submitting a draft saves the first version, and each correction or invalidation saves a new one. Every version is kept in the private and published datasets, mistakes included, and stays attached to the report's status change. No version is ever changed or hidden, so operators cannot cover a mistake. The latest version is the report as subscribers see it.
- **Submission time.** When the reporter submitted a version. A report's submission time is that of its first version, so a correction does not change it. It is not always the publish time, because publishing can happen later.
- **Correction.** An edit to the report fields of a published report. Submitting it saves a new version. The reportable, status and time of incident cannot be corrected, because they belong to the status change. A wrong one is fixed by invalidation.
- **Invalidation.** Marking a published report as wrong because its reportable, status or time of incident is wrong. It saves a last version of the report, marked invalid. The report stays visible, but no longer counts toward current status, and it cannot be corrected or restored. The reporter then records the right status change.
- **Current status.** A reportable's status from its valid report with the latest time of incident. A report counts by its latest version, and an invalidated report does not count. When two valid reports have the same time of incident, the one with the later submission time wins.

### Platform and data

- **Network.** The product runs on SIPR, the SECRET network. A one-way diode carries the published dataset up to the TOP SECRET network. Nothing comes back down through it.
- **Warp Core Secret.** The Palantir Foundry platform on SIPR where the product runs.
- **Private dataset.** The product's internal dataset in Warp Core Secret. Every version of a report is saved here first. Subscribers never see it.
- **Published dataset.** The external-facing dataset of status reports in Warp Core Secret that subscribers consume. The product publishes each version of a report into it from the private dataset, so that changes inside the product don't affect subscribers. It keeps every version, with the latest version of each report marked, so subscribers see the latest and can still use earlier ones. Units publish to it once, and never address a report to a particular command. It can go anywhere Warp Core data can go.
- **Unit page.** The page in the product for one unit. Every change to a unit's data is made on its page and scoped to that unit.

### People and permissions

- **Subscriber.** A command or other stakeholder that reads the published dataset and builds its own products on it, such as dashboards. Commands such as CSpOC and NSDC are the main subscribers, and others include HQ. Anyone cleared to see the data may use it.
- **Product team.** The team that builds and runs the product. It is Rise8 until leadership hands the product to another team, which changes it only with Warp Core's low-code tools (see A29).
- **Shared identity service.** The identity service, run outside this product and shared with other products, that says which units a user may change. Its spec is not in this repo.
- **Unit permission.** A user's permission to change one unit's data on its unit page: recording status changes, changing, dismissing and submitting drafts, and correcting and invalidating published reports. The shared identity service grants it unit by unit. A user may have it for several units, or for none. Reading a unit's data needs no unit permission.

### Validation

- **Validation case.** One row of a story's validation signal: what we measure, how and when, the result that confirms a signal or an assumption, and what we do if it doesn't. Test cases check the output on fixtures before launch. Validation cases check with real data and real users whether the story was worth building.
- **Baseline.** A validation case's measure before the story ships, taken from today's reporting or from the product's data, that its result after launch is compared with.
- **Sample period.** The period over which a validation case counts. The product owner sets it.

---

# Reporting a status change

The unit reporter records a status change, holds it as a draft until it is confirmed, submits it once to every subscriber, and invalidates or corrects it if it was wrong.

---

## Story 10 — Record a status change

**As a** unit reporter, **I want** to record a status change by choosing its reportable, new status and time of incident from only the valid options, **so that** every status change I record is valid for that reportable.

**Problem**
Today a reporter can send a status a reportable doesn't have, or a time of incident that cannot be right, and nobody notices until someone reads the report. A status change cannot be edited once it is recorded, so a mistake that gets through means invalidating its report and recording a new status change (see Story 11). We believe this, but haven't confirmed it with users.

**Output**
- On the unit page, the reporter selects a reportable, then its new status, then the time of incident.
- Only the statuses that reportable allows are presented, and the time of incident cannot be in the future.
- The status change takes the reportable's classification (see Story 9).
- Recording a status change drafts a report (see Story 7).
- Only a user with unit permission for the unit may record a status change (see Story 6).

**User outcome**
The reporter records a valid status change the first time, instead of recording another one to fix a mistake.

**Impact**
Subscribers never see a status a reportable cannot have, or a time of incident in the future.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 10.V1 | Problem is real | The reports units sent by email, chat or phone over the sample period, before launch | We count those with a status their reportable doesn't allow or a time of incident after the report was sent, and those later put right because their reportable, status or time of incident was wrong, each as a share of all reports | Some are found. The share put right is the baseline for 10.V3 | Keep the output, which recording a status change needs anyway, and drop 10.V3 |
| 10.V2 | Output works | Every status change recorded since launch | At each release, we check each one against its reportable's status levels and the time it was recorded | Every status change has a status its reportable allows, and none has a time of incident later than when it was recorded | A defect: add the missing test case and fix it |
| 10.V3 | Outcome reached | The baseline from 10.V1 | After launch, over the sample period, we count the published reports later invalidated (see Story 11), as a share of all published reports | The share is lower than the baseline | Read the invalidated reports to find which mistakes still get through, and add a backlog story for them |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 10.1 | Success | Unit A, System 1 at FMC | The reporter selects System 1, chooses NMC and a time of incident in the past, and records the status change | The status change is recorded with System 1's classification, and a draft is made |
| 10.2 | Failure | The time of incident is later than now | The reporter records the status change | Recording is refused with a message that the time of incident cannot be in the future. No draft is made |
| 10.3 | Empty | Unit A has no reportables | The reporter opens Unit A's page | No reportables are listed, and no status change can be recorded |
| 10.4 | In progress | System 2 allows FMC and NMC but no PMC, and the reporter has selected System 2 | They choose the status | Only FMC and NMC are presented |

---

## Story 7 — Hold a status change until it's confirmed

**As a** unit reporter, **I want** each status change I record to wait as a draft until I'm sure it's real before I submit it, **so that** the commands aren't flooded with false positives.

**Problem**
Reporting every change the moment it happens floods the commands with changes that turn out to be false positives. But waiting too long risks missing the timing standard for the command with tactical control, which at its strictest is about 5 minutes. The reporter has no place to hold a change while they confirm it.

**Output**
- Recording a status change (see Story 10) drafts a report. Nothing is published until the draft is submitted (see Story 1).
- The reporter fills in the report fields while they wait.
- The draft's reportable, status and time of incident come from the status change and cannot be edited. To change them, the reporter dismisses the draft and records a new status change.
- If the change proves to be a false positive, the reporter dismisses the draft and nothing is sent.
- Each dismissal is recorded with its unit, reportable and time, so the false positives stopped before publishing can be counted. Nothing else of a dismissed draft is kept, and it is never shown or published.
- Only a user with unit permission for the unit may change or dismiss a draft (see Story 6).

**User outcome**
The reporter holds each change until they have confirmed it, and submits only the ones that are real.

**Impact**
The commands get fewer false alarms, so they can trust and act on each report they receive.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 7.V1 | Problem is real | The reports units sent over the sample period, before launch | We count those later reversed as false positives, and ask watch officers how often they acted on one | Some were reversed, or watch officers acted on some. The share reversed is the baseline for 7.V3 | Ask the product owner whether reporters should submit a status change as they record it, without a draft |
| 7.V2 | Output works | The published dataset and the submissions recorded since launch | At each release, we check every report in the published dataset against the submissions | Every published report has a submission, with its reporter and submission time | A defect: add the missing test case and fix it at once, because subscribers saw a draft |
| 7.V3 | Outcome reached | The baseline from 7.V1 | After launch, over the sample period, we count the drafts dismissed (see case 7.7), and the published reports that reporters say were false positives | Drafts are dismissed, and the share of published reports that were false positives is lower than the baseline | Ask reporters why false positives still get submitted, and add a backlog story for what they need |
| 7.V4 | Outcome reached | Each reportable's timing standard, from the product owner, and the share of reports that missed it before launch, from the units' records | After launch, over the sample period, we compare each report's submission time with its time of incident | No larger a share of reports misses its timing standard than before launch | Ask reporters whether drafts make them wait too long, and rescore Backlog 8 |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 7.1 | Success | Unit A, System 1 at FMC | The reporter records a status change of System 1 to NMC | A draft holds the change with its reportable, status and time of incident. Nothing is published |
| 7.2 | Reverted | A draft sets System 1 to NMC, and System 1 recovers before the draft is submitted | The reporter dismisses the draft | Nothing is published, and no subscriber ever sees the change |
| 7.3 | In progress | A draft is waiting to be submitted | The reporter leaves the page and comes back | The draft is still there and unpublished |
| 7.4 | In progress | A draft for System 1 is waiting | The reporter records a status change for System 2 | A second draft is made. Each is submitted or dismissed on its own |
| 7.5 | Failure | A draft for a status change of System 1 to NMC | The reporter tries to change its reportable, status or time of incident (one case each) | The field cannot be edited |
| 7.6 | Empty | Every draft of Unit A has been submitted or dismissed | The reporter opens Unit A's page | The page says no drafts are waiting |
| 7.7 | Success | A draft sets System 1 of Unit A to NMC | The reporter dismisses it | The dismissal is recorded with Unit A, System 1 and the time. Nothing else of the draft is kept, and nothing is published |

---

## Story 1 — Report once, reach every subscriber

**As a** unit reporter, **I want** to submit each report once, **so that** every command and stakeholder that reads the published dataset gets the same report without my re-sending it.

**Problem**
Today the reporter may re-send the same status to the command that has tactical control of the unit and then to each other stakeholder, such as HQ, each in its own format, by email, chat or phone. The report to the command with tactical control must meet the timing standard, at its strictest about 5 minutes, and every other copy uses some of that time. The copies can also disagree with each other.

**Output**
- The reporter submits a draft (see Story 7). Every required report field must be filled in before it can be submitted. The ETRO is required only when the new status is not FMC. Optional fields may be left empty.
- On submission, the report is saved in the private dataset, published once to the published dataset, and carried across the diode to the TOP SECRET network. The reporter never addresses it to anyone.
- Only a user with unit permission for the unit may submit (see Story 6).

**User outcome**
The reporter submits one report and returns to the incident. They stop re-typing the same status into several channels.

**Impact**
Every subscriber acts on the same, consistent picture of unit capability, and reporting takes fewer operator hours.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 1.V1 | Problem is real | Reporters at several units, before launch | We shadow them during status changes, and record how many recipients and channels they send each status to, and the time from the incident to the last copy sent | They send the same status to more than one recipient or channel. The counts and times are the baseline for 1.V3 and 1.V4 | Ask the product owner whether one published dataset is still worth it for subscribers alone, and rewrite the user outcome |
| 1.V2 | Output works | The private dataset, the published dataset on SECRET, and the copy a subscriber reads on TOP SECRET | At each release, we check that every submitted version appears in the published dataset once, and a subscriber's development team on TOP SECRET compares its copy with the reports published on SECRET | Every version appears once, with the same content on both networks | A defect: tell subscribers which reports differ, and fix it |
| 1.V3 | Outcome reached | The recipients and channels from 1.V1 | After launch, we shadow the same reporters again, and ask subscribers how much status still reaches them by email, chat or phone | Reporters submit once and send no copy of the report through a side channel | If the command with tactical control still asks for a side channel, publishing may not count as reporting for the timing standard: reopen A19 and take it to the product owner. Otherwise ask reporters why, and add a backlog story |
| 1.V4 | Outcome reached | The times from 1.V1 | After launch, over the sample period, we compare each report's submission time with its time of incident | The time from incident to submission is shorter than the baseline time to the last copy | Shadow reporters again to find what still takes the time |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 1.1 | Success | A draft for a status change of System 1 of Unit A to NMC, with every required report field filled in | The reporter submits | The report appears in the published dataset once, with the reportable, status and time of incident from the status change, its report fields and the submission time |
| 1.2 | Success | Unit A has submitted a report | A subscriber on the TOP SECRET network reads the dataset | The report arrives through the diode with the same content as on SECRET |
| 1.3 | Failure | A draft for a status change to NMC is missing the status reason, mission impact, actions taken, ETRO or classification (one case each) | The reporter submits | Submission is blocked and the missing field is named. Nothing is published |
| 1.4 | In progress | Unit A has drafts for System 1 and System 2 | The reporter submits only the System 1 draft | Only the System 1 report is published. The System 2 draft stays unpublished |
| 1.5 | Empty | Unit A has no drafts | The reporter opens Unit A's page | The page says there are no drafts, and nothing can be submitted |
| 1.6 | Success | A draft has every required report field filled in and an optional report field left empty | The reporter submits | The report is published with the optional field empty |
| 1.7 | Success | A draft for a status change of System 1 to FMC, with every required report field but the ETRO filled in | The reporter submits | The report is published with the ETRO empty |

---

## Story 11 — Invalidate a report whose status change was wrong

**As a** unit reporter, **I want** to invalidate a published report whose reportable, status or time of incident is wrong, **so that** subscribers stop acting on a status that was never true.

**Problem**
A report's reportable, status and time of incident come from its status change, and cannot be corrected (see Story 8). Recording a new status change alone doesn't take the wrong one away. A report against the wrong reportable leaves that reportable at the wrong status. A report whose time of incident is later than the real one stays current, because it has the latest time of incident. Subscribers keep acting on the wrong status, and the reporter has to message them to ignore it. We believe this, but haven't confirmed it with users.

**Output**
- On the unit page, the reporter invalidates a published report, and confirms before it takes effect.
- Invalidating saves a last version of the report, marked invalid, and publishes it (see Story 1). Every earlier version is kept, so the mistake stays visible.
- An invalidated report no longer counts toward current status. The reportable's current status comes from its remaining valid reports.
- An invalidated report cannot be corrected or restored.
- The reporter then records the right status change (see Story 10) and submits its report.
- Only a user with unit permission for the unit may invalidate its reports (see Story 6).

**User outcome**
The reporter takes a wrong status change out of the picture in the product, instead of messaging subscribers to ignore a report.

**Impact**
No subscriber acts on a status reported against the wrong reportable or at the wrong time, and the mistake stays on the record.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 11.V1 | Problem is real | The reports units sent over the sample period, before launch | We count those against the wrong reportable, or with the wrong status or time of incident, and the messages that told subscribers to ignore them | Some are found. The count of messages is the baseline for 11.V3 | Keep the output, because a wrong status change has no other fix, and drop 11.V3 |
| 11.V2 | Output works | Every report invalidated since launch | At each release, we check its versions in the private and published datasets, and the current status on its unit page | Every invalidated report keeps all its versions, and none counts toward current status | A defect: tell subscribers which reportables showed a wrong current status, and fix it |
| 11.V3 | Outcome reached | The baseline from 11.V1 | After launch, over the sample period, we count the invalidations in the product, and ask subscribers how many messages told them to ignore a report | Reporters invalidate wrong reports in the product, and messages to ignore a report fall below the baseline | Ask reporters why they still send them, and add a backlog story for it, such as Backlog 12 |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 11.1 | Success | Unit A published System 1 at NMC, but it was System 2 that changed. System 1's previous report was FMC | The reporter invalidates the System 1 report, then records and submits a status change of System 2 to NMC | System 1's current status is FMC again and System 2's is NMC. The invalidated report stays visible, marked invalid |
| 11.2 | Success | Unit A published System 1 at NMC with a time of incident later than the real one | The reporter invalidates it, then records and submits a status change of System 1 to NMC with the right time of incident | System 1's current status comes from the new report, although its time of incident is earlier than the invalidated one's |
| 11.3 | Success | Unit A published System 1 at NMC, but it was really at PMC | The reporter invalidates it, then records and submits a status change of System 1 to PMC with the same time of incident | System 1's current status is PMC. The NMC report stays visible, marked invalid |
| 11.4 | Reverted | The reporter has chosen to invalidate a report but not confirmed | They cancel | Nothing is saved or published, and the report still counts toward current status |
| 11.5 | Failure | A report has been invalidated | The reporter tries to correct it or invalidate it again (one case each) | Neither is offered, and the report is unchanged |
| 11.6 | Empty | System 1's only report has been invalidated | Its current status is worked out | System 1 has no current status, and nothing shows the invalidated status as current |
| 11.7 | In progress | The reporter has invalidated a report but not yet submitted the right status change | A subscriber reads the published dataset | They see the report marked invalid, and the reportable's current status from its remaining valid reports |

---

## Story 8 — Correct a report I got wrong

**As a** unit reporter, **I want** to correct a report I submitted with a mistake in it, **so that** subscribers act on the right information and can see what was corrected.

**Problem**
Today a wrong report can only be fixed with another email or call. Subscribers may miss the fix, or not know which version is right. We believe this, but haven't confirmed it with users.

**Output**
- The reporter edits a published report directly, and can correct every report field. The reportable, status and time of incident cannot be edited, because they belong to the status change.
- If the reportable, status or time of incident is wrong, the reporter invalidates the report instead (see Story 11).
- Submitting the edit publishes a new version of the report (see Story 1). The earlier version is kept, and every version stays attached to the same status change. Nothing is ever changed or hidden, so the mistake stays visible next to its fix, and operators cannot cover a mistake.
- The current status of each reportable comes from the latest version of its report with the latest time of incident, and then the latest submission time, so a fix replaces the mistake.
- Only a user with unit permission for the unit may correct its reports (see Story 6).

**User outcome**
The reporter fixes a wrong report in the product instead of sending follow-up messages.

**Impact**
Subscribers' picture of capability is put right quickly, and every mistake and its fix stay on the record.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 8.V1 | Problem is real | The follow-up messages units sent over the sample period, before launch | We count those that correct an earlier report, and ask watch officers whether they missed a correction or acted on the wrong version | Some are found. The count is the baseline for 8.V3 | Ask the product owner whether corrections are rare enough to leave to invalidation and a new report (see Story 11) |
| 8.V2 | Output works | Every report corrected since launch | At each release, we compare its versions in the private and published datasets, and check each reportable's current status against the latest time of incident and then the latest submission time | Every correction added a version under the same status change, no version was changed or hidden, and every current status follows the rule | A defect: tell subscribers which reports or reportables were affected, and fix it |
| 8.V3 | Outcome reached | The baseline from 8.V1 | After launch, over the sample period, we count the corrections in the product, and the follow-up messages that correct a report | Reporters correct reports in the product, and correcting messages fall below the baseline | Ask reporters why they still send them, and add a backlog story for it |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 8.1 | Success | Unit A published a report for System 1 with the wrong mission impact | The reporter edits the mission impact and submits | A new version is published with the right mission impact. The earlier version is kept, both are attached to System 1's status change, and subscribers see the new version as the latest |
| 8.2 | Failure | The reporter clears a required report field while correcting a published report | They submit | Submission is blocked and the missing field is named. No new version is published |
| 8.3 | Success | A report has been corrected twice | Its versions are viewed | All three versions are kept in order under the same status change, and subscribers see the latest |
| 8.4 | Empty | Unit A has no published reports | The reporter opens Unit A's page | There is no published report to correct |
| 8.5 | In progress | The reporter has started correcting a published report but not submitted | A subscriber reads the published dataset | They still see the latest submitted version |
| 8.6 | Reverted | The reporter has started correcting a published report | They cancel | No new version is saved, and the report is unchanged |
| 8.7 | Failure | The reporter is correcting a published report | They try to change its reportable, status or time of incident (one case each) | The field cannot be edited |
| 8.9 | Success | System 1's latest report is FMC. A report of NMC with an earlier time of incident is submitted after it | The current status is worked out | System 1's current status stays FMC, because the FMC report has the later time of incident |

---

# Who may change and see a unit's data

Unit permission decides who may change a unit's data. Classification decides who may see each reportable.

---

## Story 6 — Change only the units I have permission for

**As a** unit reporter, **I want** to change the data of exactly the units I have permission for, **so that** I can act for each of my units and nobody without permission can change a unit's status.

**Problem**
If anyone who can see a unit's status could also change it, subscribers could not trust that a report came from someone allowed to make it. Some people act for several units and need to change each of them, while others act for none. We believe subscribers need this trust, but haven't confirmed it with users.

**Output**
- On each unit page, the product asks the shared identity service whether the user has unit permission before letting them record a status change, change or dismiss a draft, submit a report, or correct or invalidate a published report. The product keeps no permissions of its own.
- On a unit page where the user lacks unit permission, the data is read-only and the change controls are not offered.
- If the identity service cannot be reached, every change is refused, and the data can still be read.
- Each allowed change is recorded with the user who made it and when the identity service permitted it. Each change refused because the identity service could not be reached is recorded with its unit, user and time.

**User outcome**
Users act for each of their units without asking someone else to do it. On other units' pages they read the data and cannot change it by mistake.

**Impact**
Subscribers can trust every report in the published dataset, because each one was made by someone permitted for that unit.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 6.V1 | Problem is real | Watch officers at subscribers, and the shared identity service's grants, before launch | We ask watch officers whether they would act on a status without knowing who may submit it, and count the users permitted for more than one unit | Watch officers say they would not, and some users are permitted for more than one unit. Those users are the baseline for 6.V3 | Ask the product owner whether any check is needed beyond the identity service's own |
| 6.V2 | Output works | The record of each allowed change, with its user and when the identity service permitted it (see case 6.1) | At each release, the owners of the shared identity service compare a sample of it with their own records | Every change was made by a user the identity service permitted for that unit at that time | A defect: tell subscribers which reports were made without permission, and fix it |
| 6.V3 | Outcome reached | The users from 6.V1 | After launch, over the sample period, we count the reports disowned as made without permission, and ask those users whether they needed help to change any of their units | No report is disowned, and no user needed help | Ask the users what stopped them, and add a backlog story for it |
| 6.V4 | A9 | The changes refused because the identity service could not be reached (see case 6.5) | After launch, over the sample period, we compare each refused report's eventual submission time with its time of incident and timing standard | No refusal kept a report past its timing standard. Close A9 as confirmed, and rescore Backlog 13 | Close A9 as disproved, and rescore Backlog 13 |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 6.1 | Success | The user has unit permission for Unit A and is on Unit A's page | They record a status change, change a draft, dismiss a draft, submit, correct a published report or invalidate one (one case each) | The action is allowed, and recorded with the user and when the identity service permitted it |
| 6.2 | Success | The user has unit permission for Units A and B | They open each unit's page | Both pages offer the change controls |
| 6.3 | Failure | The user has unit permission for Unit A only and is on Unit B's page | They try each change (one case each) | The change controls are not offered, a change sent anyway is refused, and Unit B's data is unchanged but still readable |
| 6.4 | Empty | The user has no unit permission for any unit | They open any unit page | The page is read-only and says they have no unit permissions and how to request them from the identity service |
| 6.5 | Failure | The identity service cannot be reached | The user tries to submit on Unit A's page | The submission is refused with a message that permissions cannot be checked, and the refusal is recorded with Unit A, the user and the time. The draft is kept, and the data is still readable |
| 6.6 | In progress | The user's unit permission for Unit A is removed while they have a draft open on Unit A's page | They submit | The submission is refused. The draft is kept and nothing is published |
| 6.7 | Reverted | The user had unit permission for Unit A, and it has been removed | They open Unit A's page again | The page is read-only and offers no change controls |

---

## Story 9 — Show each reportable only to people cleared for it

**As a** unit reporter, **I want** each reportable, its status changes and its reports shown only to people cleared for its classification, **so that** I can report every reportable in the product without exposing any of them to people who must not see them.

**Problem**
A unit's reportables do not all have the same classification. If the product showed every reportable to everyone who can see the unit, the reporter would have to keep the more restricted ones out of the product and report them some other way, or risk exposing them. We believe this, but haven't confirmed it with users.

**Output**
- Each reportable has a predefined classification, and its status changes have the same one. The reporter cannot change either.
- Each report has its own classification, which the reporter sets as one of the report fields. It cannot be lower than its reportable's.
- The product shows a reportable, its status changes, drafts and reports only to users allowed to see its classification: on unit pages and in the history, and in the published dataset.

**User outcome**
The reporter reports every reportable through the product, including the restricted ones, and stops reporting those out of band.

**Impact**
Everyone cleared for a reportable gets the full picture from one place, and no reportable is exposed to someone not cleared for it.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 9.V1 | Problem is real | Reporters at units whose reportables have more than one classification, before launch | We ask them which reportables they report outside their normal channels because of their classification | Some are. Those reportables are the baseline for 9.V3 | Ask the product owner whether Story 9 is still needed |
| 9.V2 | Output works | A test user for each classification the product owner names, each allowed to see only that one | At each release, each test user opens every unit page and history, and reads the published dataset | No one sees a reportable, status change, draft or report whose classification they are not allowed to see | A security incident: report it as the platform's rules require, and fix it before any more reports are published |
| 9.V3 | Outcome reached | The reportables from 9.V1 | After launch, over the sample period, we check which of them have reports in the product, and ask their reporters again | Every one is reported through the product, and none outside it | Ask the reporters why, and add a backlog story for it |
| 9.V4 | A17 | Warp Core markings | Before Story 9 is built, we ask the platform owners whether markings hide a reportable from users not allowed to see its classification, on the product's pages and in the published dataset | They do | Story 9 cannot be built as written: reopen A17 and take it to the product owner before any restricted reportable goes in the product |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 9.1 | Success | System 3 of Unit A has a more restricted classification, and the user is allowed to see it | They open Unit A's page or Unit A's history | System 3 and its reports are shown |
| 9.2 | Failure | The user is not allowed to see System 3's classification | They open Unit A's page or Unit A's history, or read the published dataset (one case each) | System 3, its status changes and its reports are not shown |
| 9.3 | Failure | A draft for System 3 has a report classification lower than System 3's | The reporter submits | Submission is blocked with the lowest classification allowed. Nothing is published |
| 9.4 | Failure | A draft for System 3 | The reporter tries to change the classification of System 3 or of its status change | It cannot be edited |
| 9.5 | Empty | The user is not allowed to see the classification of any of Unit A's reportables | They open Unit A's page | The page says there is nothing on Unit A they are allowed to see |
| 9.6 | In progress | A draft for System 3 is waiting, and a user with unit permission for Unit A is not allowed to see System 3's classification | They open Unit A's page | The System 3 draft is not shown to them |
| 9.7 | Reverted | The user was allowed to see System 3's classification, and that has been removed | They open Unit A's page again | System 3 and its reports are no longer shown |

---

# Looking back

Every published report, and every version of it, is kept, so what was reported and when can be reconstructed later.

---

## Story 5 — Look back at what was reported

**As a** watch officer, **I want** the full history of each unit's reports, **so that** I can reconstruct what we knew and when, for after-action reviews and trends.

**Problem**
Past status lives in inboxes, chat logs and overwritten spreadsheets. Rebuilding a timeline after an event is slow and incomplete.

**Output**
- A history for each unit, listing every report newest submission first. Each report is shown as its latest version, with its reportable, status, time of incident, report fields, reporter and submission time.
- An invalidated report stays in the list, marked invalid (see Story 11).
- Selecting a report shows every version of it (see Story 12).

**User outcome**
The watch officer builds an event timeline from the product in minutes and stops searching email and chat.

**Impact**
Faster, better-supported after-action reviews, and trends that expose systems that keep degrading.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 5.V1 | Problem is real | One past event, chosen by watch officers, before launch | A watch officer reconstructs its status timeline from email, chat and spreadsheets while we time it, and we note what they could not find | Watch officers say the time or the gaps hold up their after-action reviews. The time and gaps are the baseline for 5.V3 | Ask watch officers whether the history is still worth building for trends alone |
| 5.V2 | Output works | Every unit's history, and the published dataset | At each release, we compare each history with the published dataset | Every published report is listed once, in order, with none missing or altered | A defect: warn watch officers not to rely on the history until it is fixed |
| 5.V3 | Outcome reached | The baseline from 5.V1 | After launch, a watch officer reconstructs a new event's timeline from the product while we time it | It takes less time than the baseline, with no gaps | Watch what they still look up outside the product, and add a backlog story for it |
| 5.V4 | Outcome reached | The after-action reviews written after launch | Over the sample period, we read them | They cite the product's history as their source | Ask watch officers what they used instead, and why |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 5.1 | Success | Unit A has submitted several reports | The watch officer opens Unit A's history | Every report is listed newest submission first, with reportable, status, time of incident, report fields, reporter and submission time |
| 5.2 | Success | A reporter has corrected an earlier report | The history is viewed | The report is listed once, showing its latest version, in the place its submission time gives it |
| 5.3 | Empty | Unit B has never reported | Its history is opened | The page says there are no reports for Unit B |
| 5.4 | Failure | Unit A's history cannot be loaded | The watch officer opens it | They are told it could not be loaded. Nothing is shown as if it were the full history |
| 5.5 | In progress | Unit A's history is still loading | The watch officer is waiting | It is shown as loading, not as having no reports |
| 5.6 | Success | A reporter has invalidated one of Unit A's reports | The watch officer opens Unit A's history | The report is still listed, marked invalid |

---

## Story 12 — See every version of a report

**As a** watch officer, **I want** to see every version of a report, **so that** I know what a unit had reported before each correction, and when.

**Problem**
A unit's history shows each report as its latest version (see Story 5). When a report was corrected, an after-action review needs what it said before, because decisions were made on the earlier version. We believe this, but haven't confirmed it with users.

**Output**
- Selecting a report in a unit's history lists every version of it, newest submission first, each with its report fields, reporter and submission time.
- The latest version is marked as the one subscribers see. An invalidation shows as the latest version (see Story 11).

**User outcome**
The watch officer explains a decision made on an earlier version of a report from the product, instead of searching email and chat for what was said at the time.

**Impact**
After-action reviews judge decisions against what was known at the time, not against the corrected record.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 12.V1 | Problem is real | Watch officers who write after-action reviews, before launch | We ask how often a review needs what a report said before it was corrected | Some reviews need it | Ask the product owner whether Story 12 is still needed, since every version is in the published dataset anyway |
| 12.V2 | Output works | Every corrected or invalidated report, and the published dataset | At each release, we compare the versions each report lists with the published dataset | Every version is listed, in order, with none missing or altered | A defect: warn watch officers not to rely on the versions until it is fixed |
| 12.V3 | Outcome reached | The after-action reviews written after launch about corrected reports | Over the sample period, we read them | They cite earlier versions from the product | Ask watch officers what they used instead, and why |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 12.1 | Success | A report in Unit A's history has been corrected twice | The watch officer selects it | Three versions are listed newest submission first, each with its report fields, reporter and submission time, and the latest is marked as the one subscribers see |
| 12.2 | Success | A report in Unit A's history has been invalidated | The watch officer selects it | The invalidation is listed first, as the latest version, with every earlier version below it |
| 12.3 | Empty | A report has never been corrected | The watch officer selects it | One version is listed, and the report says it has not been corrected |
| 12.4 | Failure | A report's versions cannot be loaded | The watch officer selects it | They are told the versions could not be loaded. Nothing is shown as if the report had only one version |
| 12.5 | In progress | A report's versions are still loading | The watch officer is waiting | They are shown as loading |
