# Roadmap

Epics not yet delivered. Terms are defined in the [spec.md](spec.md) glossary. Epics are grouped under the same themes as spec.md, plus themes that have no planned epic yet, and keep their numbers wherever they sit. The work that decides whether to build each one, and how, is in [backlog.md](backlog.md). Delivering one starts when its delivery items are added to the backlog, and it moves into spec.md under its theme once they are all done.

## Priority

Score = (Value × Confidence) ÷ Complexity. Value (1–5) is reach and impact together, judged against the vision in [spec.md](spec.md): each *Value* bullet names the parts of the vision the epic moves, and an epic that moves none of them directly scores low, however useful it is to someone. Confidence (50%, 80% or 100%) is how sure we are of the other two numbers, and Complexity (1–5) is how hard or risky the epic is to build. Highest score first. A roadmap problem that is still unconfirmed with users has a confidence of 50% until the epic's items in backlog.md are done. Each done item rescores its epic. An epic whose *Problem is real* item fails is deleted.

Leadership is handing the product to another product team, which changes it only with Warp Core's low-code tools (see A29, *the team taking over uses only low-code tools*). Complexity therefore also counts anything an epic needs beyond those tools, because after handoff nobody can maintain it.

| Epic | Value | Confidence | Complexity | Score | Notes |
|---|---|---|---|---|---|
| Epic 33 — See the status of units released to allies | 3 | 100% | 1 | 3.00 | • *Value:* the vision's *publish once, reach everyone* and *mission relevant*. Allied stakeholders read the published dataset, but see nothing of the last two units whose reportables carry the NOFORN caveat, and an order now releases one of them to allies, every status change included, so allies see each reportable's current status at once. It reaches only that one unit, because the other stays with the NOFORN caveat, and its reports keep the classification each reporter gave them. Addresses A44, *reporters drop the NOFORN caveat on the released units' reports*, and A49, *allied stakeholders tell the test squad from a real unit*. • *Confidence:* allied stakeholders could not see the two units, the order names only one of them, the product owner says it covers every status change the unit has recorded, Warp Core markings are known to hide and show them, and the product team has already released other units the same way, with the REL TO FVEY caveat, because they cannot be released with no caveat. • *Complexity:* a change to the classification of one unit's and the test squad's reportables, which Rise8 can make now, with no new feature. After handoff, a later order needs the form from Epic 23, *Report a new reportable without waiting for a release*. |
| Epic 27 — See the drafts I left waiting | 3 | 50% | 1 | 1.50 | • *Value:* the vision's *up to date*. Only the drafts that wait: in the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change, and most of the wait came before the change was recorded (see Item 44, *Why are reports submitted days to months after the incident?*). The drafts that wait hours or days may still be reports a command needed sooner (see A53, *the late reports are the ones commands need*), and each leaves stakeholders an old status and a reason to ask the unit for their own copy (see A37, *stakeholders stop asking for their own copy*). Addresses A50, *the call comes first*, A51, *the time of incident is the real one*, A52, *late recording is local*, and A53. • *Confidence:* the product owner confirms old drafts sink under newer ones in a list that can be collapsed, and the product's data shows most drafts don't wait. How many do, and why, is only our belief until Item 44 counts them and asks reporters, and whether commands needed them sooner waits for Item 61, *Did commands need the reports that arrived late?* • *Complexity:* an oldest-first view of stale drafts and a count on the unit page, with no notifications, which Warp Core's low-code tools give without code. That makes it a cheap test of the problem. |
| Epic 25 — Keep seeing unit status in my command's products when this product changes | 5 | 50% | 2 | 1.25 | • *Value:* the vision's *publish once, reach everyone*. The published dataset already feeds at least three systems and products, and one bad change after handoff blanks every one of them, for every watch officer who reads them. Addresses A31, *changes after handoff don't break the published dataset*. • *Confidence:* we don't know how often the product will change after handoff, or how subscribers' products react to a changed field (see Item 42, *Have dataset changes broken subscribers' products?*). • *Complexity:* a check on the published dataset's fields before a change goes live, which we believe Warp Core's pipeline checks give without code. |
| Epic 23 — Report a new reportable without waiting for a release | 4 | 50% | 2 | 1.00 | • *Value:* the vision's *self-sustaining* and *mission relevant*. A unit's reportables change less than once a quarter, usually as a batch when it moves to a new command's tactical control, so its reach is small, but each change the product lacks keeps a reportable out of the published dataset, and after handoff it could stay out until an engineer is found. Its form is also how Epic 32, *Get status from every unit my command needs*, adds a unit. Addresses A29, *the team taking over uses only low-code tools*, and A30, *the product team is cleared for every reportable*. • *Confidence:* the product owner has confirmed how often reportables change, but not which changes must reach the product or what a missing one costs (see Item 62, *What does a reportable missing from the product cost?*), or whether the product team taking over can edit them (see A29). • *Complexity:* units and reportables kept as data with a form to edit them, which Epics 9 and 10, *Show each reportable only to people cleared for it* and *Record a status change*, then read. Restricted reportables need someone cleared for them (see A30). |
| Epic 24 — Tell the team that runs the product when something is wrong | 2 | 50% | 1 | 1.00 | • *Value:* the vision's *self-sustaining*, a little. The feedback tool already lets reporters reach the product team, and they used it when submitting broke. What is left, recording the unit and page and showing the reporter what became of each problem, saves the product team a question and the reporter a follow-up. It is also how faults in recording a status change reach the product team, since recording is not monitored (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md). Addresses A32, *reporters know how to reach the product team*, A39, *the product team sees in-app notifications in time*, A40, *the product team needs the unit and page of each problem*, and A41, *reporters need to see what became of a problem*. • *Confidence:* whether the parts left are needed is only our belief (see A40 and A41), and the problem after handoff is unconfirmed. • *Complexity:* the form is built, and what is left is within Warp Core's low-code tools. |
| Epic 21 — Say why I invalidated a report | 2 | 50% | 1 | 1.00 | • *Value:* the vision's *publish once, reach everyone*, a little. Only reporters who invalidate a report, which should be rare, and the calls from subscribers it saves them. Addresses A25, *invalidating needs no reason*. • *Confidence:* problem unconfirmed. • *Complexity:* one required field on the invalid version that Epic 11, *Invalidate a report whose status change was wrong*, already saves and publishes. |
| Epic 29 — Warn me before I classify a report lower than its reportable | 2 | 50% | 1 | 1.00 | • *Value:* the vision's *mission relevant*, a little. Only subscribers of reports classified lower than their reportable, which we believe are rare mistakes. • *Confidence:* nobody knows why a report would be classified lower on purpose (see Item 45, *Why would a report be classified lower than its reportable?*). • *Complexity:* one comparison of two classifications on the draft, and a warning, within Warp Core's low-code tools. |
| Epic 26 — Get the problems I report fixed after handoff | 5 | 50% | 3 | 0.83 | • *Value:* the vision's *self-sustaining*. Every reporter, on every problem, for as long as the product runs after handoff. Without it, Epic 24, *Tell the team that runs the product when something is wrong*, reports problems nobody can fix. Addresses A35, *the product team can learn to fix problems without Rise8*, A36, *every part built with code has an owner after handoff*, A29, *the team taking over uses only low-code tools*, and A33, *a failed publish can be fixed without code*. • *Confidence:* leadership has asked for the handoff, but whether the product team can fix problems without Rise8 is only our belief. • *Complexity:* no feature code, but the triage guide needs real problems from Epic 24, access and escalation need agreement from several owners, and the handover period's length rests on A35. |
| Epic 32 — Get status from every unit my command needs | 5 | 50% | 3 | 0.83 | • *Value:* the vision's *mission relevant* and *self-sustaining*. Every command, for every unit it needs that doesn't publish yet, and each of those units, which then reports once instead of to every command that asks. Addresses A42, *units can be onboarded without Rise8*. • *Confidence:* only our belief until Item 56, *Do commands need status from units that don't publish yet?*, meets the commands. • *Complexity:* adding a unit uses the form from Epic 23, *Report a new reportable without waiting for a release*, so it waits on that epic, and whether someone outside Rise8 can do it rests on A42. |
| Epic 14 — Get my report published even when publishing fails | 5 | 80% | 5 | 0.80 | • *Value:* the vision's *publish once, reach everyone* and *up to date*. Every report to every subscriber: a failed report means no subscriber sees the change. The activity dashboard now shows a stop in publishing to a whole network (see Epic 31, *Keep reports reaching my command's network*, in spec.md), but not one failed report, and nothing retries it. Addresses A14, *a failed publish can be detected and retried*, and A33, *a failed publish can be fixed without code*. • *Confidence:* publishing has failed, since data stopped reaching Warp Core Top Secret, but we don't know whether Warp Core Secret lets us detect and retry one failed report (see A14), or whether the product team can fix a fault without code (see A33). • *Complexity:* retry, notification with steps a non-engineer can follow, and exactly-once publishing in submission order, all on a platform whose failure behaviour we don't know. |
| Epic 13 — Know my report was published | 3 | 50% | 3 | 0.50 | • *Value:* the vision's *publish once, reach everyone*. Every reporter after every submission, with no call to check, and fewer duplicate reports for subscribers. Addresses A14, *a failed publish can be detected and retried*. • *Confidence:* problem unconfirmed, and rests on A14 like Epic 14, *Get my report published even when publishing fails*. • *Complexity:* reads publish state back from the published dataset, and its "Not published yet" state needs the retry from Epic 14. |
| Epic 17 — See how long a draft has been waiting | 2 | 50% | 2 | 0.50 | • *Value:* none of the vision directly. It helps the reporter time the call to the command with tactical control, which goes by phone, not through the published dataset, so the dataset gets neither more up to date nor further-reaching. Every reporter, on every draft, during the incidents where the strictest timing standard of about 5 minutes bites. • *Confidence:* problem unconfirmed. The reporting instruction sets a waiting period for some reportables, but reports are submitted long after it ends, so showing the time left in it would help nobody. • *Complexity:* one elapsed time per draft from the product's clock, but keeping it up to date without a reload may need a custom widget beyond the low-code tools. |
| Epic 18 — Show me how to fix a wrong status change on a draft | 1 | 50% | 1 | 0.50 | • *Value:* none of the vision directly. Only reporters who get a status change wrong, before submitting, and mistakes still get fixed without it, only more slowly. • *Confidence:* problem unconfirmed. • *Complexity:* guidance and a warning on top of the dismiss and record actions that Epics 7 and 10, *Hold a status change until it's confirmed* and *Record a status change*, already give. |
| Epic 20 — Get a draft from a system's own status | 4 | 50% | 5 | 0.40 | • *Value:* the vision's *up to date*. In the product's data from March to July 2026, nearly all the wait between an incident and its published report came before the reporter recorded the status change (see Item 44, *Why are reports submitted days to months after the incident?*). For a system that reports its own status, the draft would arrive the moment the change happens, with any report fields its data holds, whatever holds the reporter up. Only systems that report their own status, and it is worth most if their late changes are ones commands needed sooner (see A53, *the late reports are the ones commands need*). Addresses A12, *no system reports its own status*, A34, *systems can be connected without code*, A47, *a system's own data can fill in report fields*, A50, *the call comes first*, and A53. • *Confidence:* we don't know whether any system reports its own status, even in data already in Warp Core Secret (see A12), what that data holds (see A47), or whether it can be connected without code (see A34). • *Complexity:* an integration for each system, on data and interfaces we haven't seen, that the product team must keep working after handoff. |
| Epic 19 — Link a status change to the change that caused it | 2 | 50% | 3 | 0.33 | • *Value:* the vision's *mission relevant*, a little. Only a subscriber who needs to see which reports share an incident, perhaps for later analyses. Subscribers haven't asked for it, and watch officers need each reportable's latest status, not the incident. Addresses A24, *a unit may have any number of reportables*. • *Confidence:* we don't know who would use the link, or why (see Item 17, *Does any subscriber need to see which reports share an incident?*), or whether SYSCAP reportables belong to OPSCAP ones (see A24). • *Complexity:* a link between status changes, published with each report, on a model of reportables that changes if A24 is false. |
| Epic 22 — Keep reporting when permissions can't be checked | 3 | 50% | 5 | 0.30 | • *Value:* the vision's *up to date*. Every reporter, but only during an identity service outage, when the alternative is phone or email. Addresses A9, *refusing changes during an identity outage is acceptable*. • *Confidence:* we don't know how often the shared identity service is unreachable (the one failure we know of, in summer 2026, was an update that changed the shape of its permissions, not an outage), or whether its owners accept a last-confirmed permission. • *Complexity:* keeping permissions safely, recording which changes used them, and agreement from the identity service's owners. We know of no low-code way to keep a permission from an outside service, so the product team could not maintain it. |

---

# Reporting a status change

Fewer changes typed by hand, related changes linked, help while a draft waits, confidence that a submitted report reached the published dataset, a reason for each invalidation, and old drafts kept in sight.

---

## Epic 20 — Get a draft from a system's own status

**As a** unit reporter, **I want** a status change that a system reports about itself to arrive as a draft, **so that** I confirm it instead of typing it in.

**Problem**
A status change reaches the product only once a reporter notices it and types it in, with every report field, while working the incident. Some systems may already report their own status, perhaps in data already in Warp Core Secret. If they do, the reporter types a change the product could have received, and the change waits for them, or never reaches the published dataset. We don't know whether any system reports its own status (see A12, *no system reports its own status*), whether its data holds any report field (see A47, *a system's own data can fill in report fields*), or whether the product team can connect a system without code (see A34, *systems can be connected without code*).

**Output**
- For a system that reports its own status, the product receives each status change and records it, with its reportable, status and time of incident, which drafts a report (see Epic 7, *Hold a status change until it's confirmed*).
- Each report field that the system's own data holds is filled in on the draft, and the reporter may change it.
- The reporter fills in the other report fields and submits or dismisses the draft like any other. Nothing is published until the reporter submits.

**User outcome**
The reporter confirms the status changes and report fields that systems report, instead of typing them in.

**Impact**
A system's status changes reach the published dataset sooner, and fewer go unreported, so every subscriber sees a more up-to-date status.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 20.V1 | Outcome reached | The baseline from Item 14, *Do systems' own status changes reach the dataset late, or not at all?* | After launch, over the sample period, we take the same measures for each connected system from its own data and the published dataset | For every connected system, the time falls and fewer of its changes go unreported | Ask its reporters what still holds its drafts back, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 14 (Problem is real), Item 15, *Do any systems report their own status?* (A12, A47), Item 16, *Can a system be connected without code?* (A34), Item 44, *Why are reports submitted days to months after the incident?* (A50, *the call comes first*), Item 61, *Did commands need the reports that arrived late?* (A53, *the late reports are the ones commands need*).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 20.1 | Success | System 1 of Unit A reports its own status, and goes from FMC to NMC | The product receives the change | A draft for System 1 at NMC is made, with the time of incident System 1 reported. Nothing is published |
| 20.6 | Success | System 1's own data holds a description of its fault, which the product owner has matched to the status reason | The product receives a change from FMC to NMC, and the reporter opens its draft | The status reason is filled in with the fault description, and the reporter may change it. Every other report field is empty |
| 20.2 | Failure | System 1 reports a status it does not allow | The product receives it | No draft is made, and the product team is notified |
| 20.3 | In progress | A draft from System 1 is waiting | System 1 reports another change | A second draft is made. Each is submitted or dismissed on its own |
| 20.4 | Reverted | A draft from System 1 is waiting, and the change was a false positive | The reporter dismisses it | Nothing is published, and System 1's current status is unchanged |
| 20.5 | Empty | System 2 does not report its own status | Its status changes | No draft is made. The reporter records the change by hand (see Epic 10, *Record a status change*) |

---

## Epic 19 — Link a status change to the change that caused it

**As a** unit reporter, **I want** to link a status change to the one that caused it, **so that** subscribers see one incident instead of unrelated reports.

**Problem**
One incident can change several reportables, for example when an OPSCAP reportable drops because a SYSCAP one did. Reporters record and submit those changes together (see Epic 28, *Report an incident's status changes together*), but each reaches subscribers as its own report, and the reporter explains the connection in each status reason or by phone. Subscribers haven't asked for reports to be grouped, and we don't know who would use the connection, or why. We believe some subscriber needs it, but haven't confirmed it (see A24, *a unit may have any number of reportables*).

**Output**
- When recording a status change, the reporter may choose another status change of the same unit as its cause. Only one whose report has been submitted can be chosen.
- Each report is still drafted, submitted and published on its own (see Epic 1, *Report once, reach every subscriber*), and the link is published with it.

**User outcome**
The reporter links related changes once, instead of explaining the connection in each report or by phone.

**Impact**
Subscribers see which degradations share a cause, and act on the incident rather than on each report.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 19.V1 | Outcome reached | The baseline from Item 17, *Does any subscriber need to see which reports share an incident?* | After launch, over the sample period, we count the status reasons that refer to another reportable's change, and ask reporters again | Fewer status reasons explain a connection, and reporters no longer phone to explain one | Ask reporters why, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 17 (Problem is real), Item 19, *Can a SYSCAP reportable belong to an OPSCAP one?* (A24).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 19.1 | Success | Unit A has submitted a report of System 1 at NMC, and its OPSCAP reportable drops to PMC because of it | The reporter records the OPSCAP change with System 1's change as its cause, and submits its report | The OPSCAP report is published with a link to System 1's status change |
| 19.2 | Failure | Unit A and Unit B both have submitted reports | The reporter chooses a cause for a status change of Unit A | Only Unit A's status changes are offered |
| 19.3 | In progress | System 1's status change is still a draft | The reporter chooses a cause for the OPSCAP change | System 1's change is not offered until its report is submitted |
| 19.4 | Reverted | The reporter has chosen System 1's change as the cause of the OPSCAP change, before submitting | They remove the cause | The OPSCAP draft has no cause and keeps its report fields |
| 19.5 | Empty | Unit A has no submitted reports | The reporter records a status change | No cause is offered, and the change is recorded without one |

---

## Epic 18 — Show me how to fix a wrong status change on a draft

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Problem**
A draft's reportable, status and time of incident cannot be edited (see Epic 7, *Hold a status change until it's confirmed*). A reporter who tries to change one finds it locked, and may not know that the fix is to dismiss the draft and record a new status change. We believe this, but haven't confirmed it with users.

**Output**
- When the reporter tries to change a draft's reportable, status or time of incident, the draft tells them to dismiss it and record a new status change, and offers both.
- Before dismissing, it warns that the report fields already filled in won't carry over to the new status change.
- Each time the guidance is shown, the product records it with its unit and time, and whether the reporter then dismissed the draft.

**User outcome**
The reporter fixes a wrong status change on a draft themselves, first time, instead of asking someone how.

**Impact**
Wrong status changes are fixed before they are submitted, so fewer mistakes reach subscribers.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 18.V1 | Outcome reached | The baseline from Item 20, *Do reporters get stuck on a locked draft field?* | After launch, over the sample period, we count the times the guidance was followed by a dismissal, and the requests for help with a locked field | Reporters dismiss and re-record after the guidance, and requests for help fall below the baseline | Ask reporters what was unclear, and change the guidance |

Tested by discovery items in [backlog.md](backlog.md): Item 20 (Problem is real).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 18.1 | Success | A draft for a status change of System 1 to NMC | The reporter tries to change its reportable, status or time of incident (one case each) | The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with Unit A and the time |
| 18.2 | In progress | The reporter has filled in some report fields on the draft | They choose to dismiss it from the guidance | They are warned that the report fields won't carry over before the draft is dismissed |
| 18.3 | Reverted | The guidance is showing | The reporter closes it | The draft is unchanged |
| 18.4 | Failure | The user has no unit permission for Unit A | They view one of Unit A's drafts | No guidance or change controls are offered (see Epic 6, *Change only the units I have permission for*) |
| 18.5 | Empty | The reporter changes only report fields on the draft | They edit them | No guidance is shown |

---

## Epic 17 — See how long a draft has been waiting

**As a** unit reporter, **I want** each draft to show how long it has been since the time of incident, **so that** I can judge how much longer I can wait to confirm a change before I risk missing the timing standard.

**Problem**
While a draft waits (see Epic 7, *Hold a status change until it's confirmed*), the reporter has to work out for themselves how long it has been since the incident. During a busy incident they can lose track, and call the command with tactical control too early or too late for the timing standard, which at its strictest is about 5 minutes. We believe this, but haven't confirmed it with users.

**Output**
- Each draft shows the time elapsed since its time of incident, and keeps it up to date while the reporter is on the page.

**User outcome**
The reporter calls the command with each confirmed change in time, without working out the elapsed time in their head.

**Impact**
More status changes reach the command with tactical control within the timing standard.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 17.V1 | Outcome reached | Each reportable's timing standard, from the product owner, and the share of calls to the command that missed it over the sample period before launch, from the units' records | After launch, over the sample period, we compare the time of each call, from the units' records, with the time of incident of its status change | A smaller share of calls misses its timing standard | Ask reporters why they still miss it, and change the epic |

Tested by a discovery item in [backlog.md](backlog.md): Item 21, *Do reporters misjudge the time since an incident?* (Problem is real).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 17.1 | Success | A draft has a time of incident in the past | The reporter opens it | It shows the time elapsed since the time of incident |
| 17.2 | In progress | The reporter has a draft open | Time passes | The elapsed time goes up without a page reload |
| 17.3 | Failure | The reporter's device clock is wrong | The reporter opens a draft | The elapsed time is worked out from the product's clock, not the device's |
| 17.4 | Empty | Unit A has no drafts | The reporter opens Unit A's page | No elapsed time is shown |

---

## Epic 13 — Know my report was published

**As a** unit reporter, **I want** to see that my report was published and when, **so that** I'm confident it reached the published dataset without calling anyone to check.

**Problem**
After submitting, the reporter cannot tell whether the report made it into the published dataset. They may call a command to check, or submit the same report again. We believe this, but haven't confirmed it with users.

**Output**
- Each submitted report shows its publishing state: "Publishing", "Published" with the publish time, or "Not published yet" with the retry state.
- The state covers the published dataset on SECRET only. Nothing comes back down the diode, so the report cannot show that it reached the TOP SECRET network.

**User outcome**
The reporter checks the report's state instead of calling or re-submitting, and follows up only when it stays unpublished.

**Impact**
Fewer confirmation calls and duplicate reports, so subscribers see each change once.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 13.V1 | Outcome reached | The baseline from Item 23, *Do reporters call to check a report went through?* | After launch, over the sample period, we count the same again | Both counts fall below the baseline | Ask reporters why they still check, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 23 (Problem is real), Item 24, *Can the product detect and retry a failed publish?* (A14).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 13.1 | Success | Unit A's report has been published | The reporter views it | It shows "Published" with the publish time |
| 13.2 | Failure | The report cannot be published to the published dataset | The reporter views the report | The report shows "Not published yet" and that it is being retried |
| 13.3 | In progress | The reporter has submitted, and the report is not yet in the published dataset | The reporter views the report | It shows "Publishing" until the dataset confirms it, then "Published" with the time |
| 13.4 | Empty | Unit A has not submitted any reports | The reporter opens its reports | The page says there are no submitted reports |

---

## Epic 14 — Get my report published even when publishing fails

**As a** unit reporter, **I want** the product to keep trying to publish my report if publishing fails, and to get it fixed if it keeps failing, **so that** my report still reaches every subscriber without my submitting it again.

**Problem**
A submitted report is saved in the private dataset and then published to the published dataset. If publishing fails, the reporter has no way to know it or fix it, so subscribers may never see the change. Publishing has failed: data stopped reaching Warp Core Top Secret, and the activity dashboard caught it (see Epic 31, *Keep reports reaching my command's network*, in spec.md). The dashboard shows a stop on a whole network, but not one report that failed, and nothing retries it. We don't know whether the platform lets us detect and retry one failed report (see A14, *a failed publish can be detected and retried*). After handoff, the product team fixing it will not write code (see A33, *a failed publish can be fixed without code*).

**Output**
- If a submitted report cannot be published, the product keeps retrying on the reporter's behalf. The report stays in the private dataset and is never lost.
- If retrying keeps failing, the product team is notified with the report, the failure and the steps to fix it in Warp Core's own tools, so they can get the report to subscribers as soon as possible.
- Reports for the same reportable are published in the order they were submitted, so a retried report never replaces a later one.

**User outcome**
The reporter submits once and returns to the incident, even when publishing fails. They don't re-submit or fall back to email, chat or phone.

**Impact**
A publishing fault doesn't stop a status change reaching subscribers, and it is fixed sooner.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 14.V1 | Outcome reached | The published dataset and reporters | After launch, over the sample period, we count the reports submitted twice for the same status change, and ask reporters whether they sent a report another way because publishing failed | None was re-submitted or sent another way because publishing failed | Ask reporters why, and change the epic |
| 14.V2 | A33 | A publishing fault staged during the handover period | The product team fixes it from the notification's steps, with Warp Core's own tools | They fix it without code or Rise8. Close A33 as confirmed | Close A33 as disproved, and name who fixes publishing faults after handoff (see Epic 26, *Get the problems I report fixed after handoff*) |

Tested by discovery items in [backlog.md](backlog.md): Item 24, *Can the product detect and retry a failed publish?* (A14). Item 25, *Does publishing fail often enough to handle?* (Problem is real), is done: publishing to Warp Core Top Secret has failed.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 14.1 | Success | Publishing Unit A's report fails once | The product retries | The report appears in the published dataset exactly once. The reporter does nothing |
| 14.2 | Failure | Publishing Unit A's report keeps failing | Retrying does not succeed | The product team is notified with the report, the failure and the steps to fix it. The report stays in the private dataset |
| 14.3 | In progress | Unit A's report is being retried | A subscriber reads the published dataset | The report is not there yet, and Unit A's last published report is still shown |
| 14.4 | In progress | An earlier report for System 1 is being retried | A later report for System 1 is submitted | Both are published in the order they were submitted, and the later one stays the latest |
| 14.5 | Success | The product team has fixed a publishing fault | Publishing resumes | Every waiting report appears in the published dataset exactly once, in submission order |
| 14.6 | Empty | Every report has been published | No publish fails | The product team gets no notification |

---

## Epic 21 — Say why I invalidated a report

**As a** unit reporter, **I want** to give a reason when I invalidate a report, **so that** subscribers know why without calling me.

**Problem**
An invalidated report shows only that it is invalid (see Epic 11, *Invalidate a report whose status change was wrong*). Subscribers cannot tell why, or whether a replacement is coming, and may call the unit to ask in the middle of the incident. We believe this, but haven't confirmed it with users (see A25, *invalidating needs no reason*).

**Output**
- Invalidating a report asks for a reason, and cannot be confirmed without one.
- The reason is saved in the invalid version and published with it (see Epic 1, *Report once, reach every subscriber*).

**User outcome**
The reporter explains an invalidation once, in the product, instead of answering calls about it.

**Impact**
Subscribers know at once whether to wait for a replacement report, and the reason stays on the record.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 21.V1 | Outcome reached | The baseline from Item 26, *Do subscribers call about invalidated reports?* | After launch, over the sample period, we count the same again | Calls and messages about invalidated reports fall below the baseline | Ask subscribers what the reason leaves out, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 26 (Problem is real), Item 27, *Can watch officers tell why a report was invalidated?* (A25).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 21.1 | Success | Unit A published System 1 at NMC, but it was System 2 that changed | The reporter invalidates the report with the reason "Reported against the wrong system" and confirms | The invalid version is published with the reason |
| 21.2 | Failure | The reporter has chosen to invalidate a report and left the reason empty | They confirm | Invalidation is blocked and the reason is asked for. Nothing is published |
| 21.3 | In progress | The reporter has typed a reason but not confirmed | A subscriber reads the published dataset | The report still counts toward current status, and no reason is shown |
| 21.4 | Reverted | The reporter has typed a reason | They cancel | Nothing is saved or published, and the report still counts toward current status |
| 21.5 | Empty | A report has never been invalidated | A subscriber reads it | It has no invalidation reason |

---

## Epic 27 — See the drafts I left waiting

**As a** unit reporter, **I want** the drafts I left waiting shown where I can't miss them, **so that** I submit or dismiss each one soon after I call the command, not days or months later.

**Problem**
Once the reporter has called the command with tactical control, the timing standard is met, and the draft in the product has no deadline of its own (see Epic 7, *Hold a status change until it's confirmed*). Drafts are listed newest first, which suits finding the one just recorded, in a list that can be collapsed. Each new draft pushes the older ones further down, so a draft left waiting sinks out of sight and the list keeps growing. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change, but some waited hours or days (see Item 44, *Why are reports submitted days to months after the incident?*), and a report that waits may be one a command needed sooner (see A53, *the late reports are the ones commands need*). Meanwhile stakeholders who read the published dataset, such as HQ, see an old status and ask the unit for their own copy. We believe old drafts are buried rather than left on purpose, but haven't confirmed it with users.

**Output**
- The unit page shows the unit's stale drafts above its list of drafts, oldest first. The list itself stays newest first.
- While the list is collapsed, it still shows how many stale drafts the unit has.
- Only drafts the user may see are shown or counted (see Epic 9, *Show each reportable only to people cleared for it*).

**User outcome**
The reporter submits or dismisses each draft soon after the call, instead of letting old drafts pile up under newer ones.

**Impact**
The published dataset shows each unit's current status, so stakeholders other than the command with tactical control can rely on it instead of asking the unit.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 27.V1 | Outcome reached | The count from Item 44 of reports submitted after their draft became stale | After launch, over the sample period, we count from the product's data the reports submitted after their draft became stale, and ask the reporter of each why it waited | Fewer than in the baseline, and none waited because it was buried under newer drafts | Ask reporters why stale drafts still wait, and change the epic |
| 27.V2 | Outcome reached | The count of stale drafts from Item 44 | At the end of the sample period, we count the stale drafts in the product's data | Fewer drafts are stale than in the baseline | Ask reporters why they leave stale drafts, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 44 (Problem is real, A50, *the call comes first*, A51, *the time of incident is the real one*, A52, *late recording is local*) · Item 61, *Did commands need the reports that arrived late?* (A53). 27.V1 counts each late report rather than a share on time, because one late report may be the one a command needed (see A53).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 27.1 | Success | Unit A has a stale draft for System 1 and a newer draft for System 2 | The reporter opens Unit A's page | The System 1 draft is shown above the list as stale, and the list still shows System 2 first |
| 27.2 | Success | Unit A has three stale drafts, and its list of drafts is collapsed | The reporter opens Unit A's page | The collapsed list says three drafts are stale |
| 27.3 | In progress | A draft for System 1 has not yet waited long enough to be stale | The reporter opens Unit A's page | It is shown only in the list, not as stale |
| 27.4 | Failure | Unit A has a stale draft for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification | They open Unit A's page | The System 3 draft is neither shown nor counted |
| 27.5 | Success | Unit A has a stale draft for System 1 | The reporter submits it | The report is published, and the draft is no longer shown or counted as stale |
| 27.6 | Reverted | Unit A has a stale draft for System 1 | The reporter dismisses it | Nothing is published, and the draft is no longer shown or counted as stale |
| 27.7 | Empty | Unit A has drafts, none of them stale | The reporter opens Unit A's page | Nothing is shown above the list, and the collapsed list shows no stale count |

---

# Who may change and see a unit's data

Keeping units able to report when their permissions cannot be checked, warning reporters before a report hides its status change, and releasing units to allied stakeholders when ordered.

---

## Epic 22 — Keep reporting when permissions can't be checked

**As a** unit reporter, **I want** to keep changing my units' data when the shared identity service cannot be reached, **so that** an outage doesn't stop my reports reaching subscribers.

**Problem**
If the shared identity service cannot be reached, every change is refused (see Epic 6, *Change only the units I have permission for*). An outage during an incident stops the reporter recording and submitting, and they fall back to phone or email. We don't know how often or for how long the service is unreachable (see A9, *refusing changes during an identity outage is acceptable*). The one failure we know of, in summer 2026, was not an outage: an update to the shared identity service changed the shape of its permissions and user groups, and the user groups and permissions the product asked for no longer matched the new version, so units could no longer report. This epic would not have kept them reporting, because the service could be reached.

**Output**
- If the identity service cannot be reached, the product uses the unit permission it last confirmed for the user, for a limited time that the product owner sets. After that time, or when no permission was ever confirmed, every change is refused as in Epic 6.
- Each change made this way is recorded as made without a live check, so it can be traced later.
- Once the service can be reached again, every change is checked live.

**User outcome**
The reporter keeps reporting through an identity service outage, instead of falling back to phone or email.

**Impact**
Status changes still reach subscribers during an outage, and every change can still be traced to a user who was permitted for the unit.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 22.V1 | Outcome reached | Reporters of the units that tried to change data during an outage | After launch, after each outage, we ask whether they sent any report by phone or email instead | None did because permissions could not be checked | Ask reporters why, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 33, *How often is the identity service unreachable?* (Problem is real). A9 is measured once Epic 6 is live (6.V2, *whether any refusal kept a report from subscribers too long*).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 22.1 | Success | The user's unit permission for Unit A was confirmed within the set time, and the identity service cannot be reached | They submit a draft on Unit A's page | The report is published, and recorded as made without a live check |
| 22.2 | Failure | The user's unit permission for Unit A was last confirmed longer ago than the set time, and the identity service cannot be reached | They submit | The submission is refused as in Epic 6. The draft is kept |
| 22.3 | Empty | The user's unit permission for Unit A has never been confirmed, and the identity service cannot be reached | They open Unit A's page | The page is read-only |
| 22.4 | In progress | The user is changing Unit A's data on a last-confirmed permission | The identity service can be reached again | Their next change is checked live |
| 22.5 | Reverted | The identity service can be reached again, and says the user no longer has unit permission for Unit A | They open Unit A's page | The page is read-only. Changes they made during the outage stay, recorded as made without a live check |

---

## Epic 29 — Warn me before I classify a report lower than its reportable

**As a** unit reporter, **I want** to be warned when I set a report's classification lower than its reportable's, **so that** I don't hide its status change from subscribers by mistake.

**Problem**
A report may be classified lower than its reportable (see Epic 9, *Show each reportable only to people cleared for it*). A subscriber allowed to see only the report's classification then sees the report text but not the published status change, so they read why something changed without knowing which reportable or its new status. Nobody has named a reason to do this on purpose, so we believe reporters do it by mistake, but haven't confirmed it with users.

**Output**
- When the reporter sets a report classification lower than its reportable's, the draft warns that subscribers allowed to see only that classification will see the report text but not the status change.
- The warning also shows when several drafts are submitted together with one classification (see Epic 28, *Report an incident's status changes together*), and names each draft whose reportable is classified higher.
- The reporter may still submit.
- Each published report keeps its own classification and its status change's, so the reports classified lower than their reportable can be counted.

**User outcome**
The reporter classifies a report lower than its reportable only when they mean to.

**Impact**
Subscribers get each report with its status change, instead of text about a reportable they cannot identify.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 29.V1 | Outcome reached | The baseline from Item 45, *Why would a report be classified lower than its reportable?* | After launch, over the sample period, we count the published reports classified lower than their reportable, and ask the reporters of each whether they meant it | Fewer than the baseline, and each one was meant | Ask reporters why they submitted anyway, and ask the product owner whether Epic 9 should block it instead |

Tested by a discovery item in [backlog.md](backlog.md): Item 45 (Problem is real).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 29.1 | Success | A draft for System 3 | The reporter sets a report classification lower than System 3's | The draft warns that subscribers allowed to see only that classification will see the report text but not the status change |
| 29.2 | Success | A draft for System 3 shows the warning | The reporter submits anyway | The report is published with its own classification, and its status change keeps System 3's |
| 29.3 | Failure | System 3's classification cannot be loaded | The reporter sets a report classification | The draft says the classification could not be checked. It does not show the classification as safe |
| 29.4 | Empty | A draft for System 3 | The reporter sets a report classification the same as or higher than System 3's | No warning is shown |
| 29.5 | In progress | The reporter has selected drafts for System 1 and System 3, and System 3 is classified higher than System 1 | They set one report classification at System 1's | The warning names System 3's draft only |
| 29.6 | Reverted | A draft for System 3 shows the warning | The reporter raises the report classification to System 3's | The warning goes away, and the draft keeps its other report fields |

---

## Epic 33 — See the status of units released to allies

**As a** watch officer at an allied stakeholder, **I want** the status changes of units released to allies shown to me in the published dataset, **so that** I read their status in my own products like every other subscriber.

**Problem**
Every reportable of two units was classified SECRET with the NOFORN caveat, so their status changes carried it too, and allied stakeholders reading the published dataset could not see them (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md). An order now directs that one of the two units be released to allies. The other is not released, and stays the only unit with the NOFORN caveat. The released unit cannot be released with no caveat, so it is classified SECRET with the REL TO FVEY caveat, as the product team did before for other units whose reports allies could not read. The order covers every status change the released unit has recorded, earlier ones included, but not their reports, which keep the classification each reporter gave them. Reporters cannot change a reportable's classification, so the product team has to.

**Output**
- The product team changes every reportable of the units the order names from SECRET with the NOFORN caveat to SECRET with the REL TO FVEY caveat, which releases them to allied stakeholders. No other real unit's reportables change: the unit the order leaves out keeps the NOFORN caveat, and every other one already has the REL TO FVEY caveat.
- The product team changes the test squad's reportables the same way, so it matches the released unit, and a problem an allied stakeholder has with a unit's status can be replicated on it. Nothing else about the test squad changes (see A49, *allied stakeholders tell the test squad from a real unit*).
- Every status change of those reportables takes the new classification, those recorded before the change included, since a status change has its reportable's classification (see Epic 10, *Record a status change*, in spec.md).
- Reports are untouched. Each keeps the classification its reporter gave it, and every version is unchanged, so an ally sees an earlier report's fields only if its reporter classified it with the REL TO FVEY caveat.
- Reporters set each new report's classification as before. An allied stakeholder sees a report's fields only when the report is classified SECRET with the REL TO FVEY caveat (see A44, *reporters drop the NOFORN caveat on the released units' reports*).
- Each published report keeps its own classification and its status change's, so the released units' reports that still carry the NOFORN caveat can be counted.

**User outcome**
The allied watch officer reads the released unit's status changes in their own products from the published dataset, instead of having none of them.

**Impact**
Allied stakeholders act on the same reports as every other subscriber, so the released unit publishes once to them too.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 33.V1 | Outcome reached | Watch officers at the allied stakeholders who could not see the released unit, named by the product owner | Over the sample period after the change, we ask them how they got each of the released unit's status changes | They read them in their own products from the published dataset | Ask them what still stops them, and change the epic |
| 33.V2 | A44 | The released unit's reports published since the change, from the product's data (see case 33.1) | Over the sample period, we count those whose report classification still carries the NOFORN caveat | None does. Close A44 as confirmed | Close A44 as disproved, and ask the product owner whether Epic 29, *Warn me before I classify a report lower than its reportable*, should also warn when a report is classified higher than its reportable |
| 33.V3 | A49 | The watch officers from 33.V1 | Over the sample period after the change, we ask them whether the test squad has shown up in their products as a unit | It hasn't, or they knew it was not a real unit. Close A49 as confirmed | Close A49 as disproved, and ask the product owner whether the test squad goes back to the NOFORN caveat |

Tested by discovery items: none. Item 57, *Does the order release what the two units reported before it?*, is done: the order covers every status change, earlier ones included, and leaves reports as they are. It has no *Problem is real* item: allied stakeholders could not see the two units, and the order to release one of them confirms the problem for it, so 33.V1 measures the outcome directly, without a baseline.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 33.1 | Success | Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A | The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat | A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's |
| 33.3 | Failure | Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat | The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset | They see System 1 and its status change, but not the report fields |
| 33.4 | In progress | A draft for Unit A's System 1 was recorded before the change | The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat | Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields |
| 33.5 | Empty | Unit A's System 2 has never had a status change | The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset | There is no status change or report of System 2 for them to see |
| 33.6 | Success | Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat | The product team changes System 1 to SECRET with the REL TO FVEY caveat | Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's current status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields |
| 33.7 | Success | The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat | The product team changes System 9 to SECRET with the REL TO FVEY caveat | System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team |
| 33.8 | Success | Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B | The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat | System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees nothing of Unit B |

---

# Keeping the product working

The product keeps matching the units it serves and takes on the units commands need, problems reach the team that runs it and get fixed, and subscribers' products keep working, once the product is handed to a team that changes it without code.

---

## Epic 23 — Report a new reportable without waiting for a release

**As a** unit reporter, **I want** a reportable my unit gains, or a change to the status levels a reportable allows, to be in the product as soon as it is real, **so that** I report it through the product instead of by phone or email.

**Problem**
A unit's reportables change over time: it takes on a new system, retires one, or the command with tactical control of the unit changes the status levels a reportable allows. The product owner receives such a request less than once a quarter, usually as a batch when a unit moves to a new command's tactical control, because each command has its own levels, and each change has taken the product team a few days to reach the product. Until someone changes it, the reporter cannot report the new reportable through the product and reports it the old way, and subscribers reading the published dataset don't find it there. If reportables are set in the product's code, only an engineer can change them, and after handoff the product team changes the product without writing code (see A29, *the team taking over uses only low-code tools*), so the wait could last until an engineer is found. A restricted reportable also needs someone cleared for its classification to add it (see A30, *the product team is cleared for every reportable*). The changes are rare, but we haven't confirmed with the product owner or users which of them must reach the product, or what a missing reportable costs in the meantime.

**Output**
- Units, their reportables, and each reportable's kind (OPSCAP or SYSCAP), status levels and classification are kept as data in Warp Core Secret, not in code. The real status levels are classified and are entered only in Secret production.
- The product team adds, changes and retires them through a form in the product, with no code change or release. Only the product team, or someone else the product owner names, may use the form.
- A retired reportable is no longer offered for new status changes. Its reports stay in the history and the published dataset.

**User outcome**
The reporter reports a new reportable through the product from the day it is added, instead of reporting it the old way until the product catches up.

**Impact**
The product keeps matching the units it serves after handoff, so the published dataset stays the one place subscribers find unit status.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 23.V1 | Outcome reached | The baseline from Item 62, and the reportables added through the form | After launch, over the sample period, we ask reporters whether they reported any reportable outside the product because the product did not have it yet | Fewer were than in the baseline, and none of the changes the product owner says must reach the product | Ask the product team what slowed the change, and change the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 62, *What does a reportable missing from the product cost?* (Problem is real), Item 40, *Can the team taking over add a reportable without code?* (A29), Item 41, *Is the product team cleared for every reportable?* (A30).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 23.1 | Success | Unit A gains System 4, which allows FMC and NMC | The product team adds System 4 to Unit A as SYSCAP, with its status levels and classification, and the reporter then records a status change | System 4 is offered, with only FMC and NMC |
| 23.2 | Success | System 1 no longer allows PMC | The product team removes PMC from System 1 | PMC is no longer offered for System 1. Its earlier PMC reports are unchanged |
| 23.3 | Failure | The product team adds a reportable without a kind, status levels or classification (one case each) | They save it | Saving is refused and the missing value is named. Nothing new is offered to the reporter |
| 23.4 | Failure | A user who is neither on the product team nor named by the product owner | They open the form | No change is offered, and a change sent anyway is refused |
| 23.5 | In progress | The reporter has a draft for System 1 waiting | The product team adds System 4 to Unit A | The draft is unchanged, and System 4 is offered for the next status change |
| 23.6 | Reverted | System 4 has published reports | The product team retires it | System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset |
| 23.7 | Empty | Unit B has no reportables | The product team opens Unit B in the form | The form says Unit B has no reportables, and offers to add one |

---

## Epic 24 — Tell the team that runs the product when something is wrong

**As a** unit reporter, **I want** to tell the team that runs the product about a problem from the page where I found it, **so that** it reaches the people who can fix it without my finding out who to call.

**Problem**
When the product goes wrong, for example a reportable is missing or recording a status change fails, the reporter has to tell someone who can fix it. The feedback tool on every unit page already lets them tell the product team, and reporters have used it. But it doesn't record which unit or page they were on. It notifies the product team only in the product, where a problem can wait until someone looks: when submitting broke, the reporters' problems waited several days, because only one person with access to Warp Core Secret checked it, two days a week. More of the product team is getting access (see A39, *the product team sees in-app notifications in time*). And the reporter can't see whether their problem was fixed. We believe the product team needs the unit and page (see A40, *the product team needs the unit and page of each problem*), and that reporters need to see what became of a problem (see A41, *reporters need to see what became of a problem*). After handoff, the people they knew at Rise8 are gone, and they may not know who the new product team is (see A32, *reporters know how to reach the product team*). They report status by phone or email instead, and the problem stays unfixed. We believe this, but haven't confirmed it with users.

**Output**
- Every unit page offers "Report a problem". The reporter describes it, and the product records it with the unit, the page, the reporter and the time, and notifies the product team.
- The reporter sees each problem they reported, and whether it is open, fixed or withdrawn.
- Reporting a problem never changes the unit's data, and needs no unit permission.

**User outcome**
The reporter reports a problem with the product from inside it, and keeps reporting status through it, instead of hunting for someone to call.

**Impact**
Problems reach the product team after handoff, instead of being lost or reaching people who have left. Getting them fixed is Epic 26, *Get the problems I report fixed after handoff*.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 24.V1 | Problem is real | Rise8 and the program office, after handoff | Over the sample period, we count the calls and messages about the product that reach them instead of the product team | Some do. The count is the baseline for 24.V2 | Delete the epic |
| 24.V2 | Outcome reached | The baseline from 24.V1 | After launch, over the sample period, we count the problems reported through the product and the calls and messages that reach Rise8 or the program office, and ask reporters how many status reports went by phone or email because the product went wrong | Problems arrive through the product, calls and messages fall below the baseline, and fewer reports go by phone or email | Ask reporters why they didn't use the form, and change the epic |
| 24.V3 | A32 | Reporters at each unit, after handoff | We ask who runs the product and how to reach them | They name the product team and how to reach it. Close A32 as confirmed, and rescore the epic | Close A32 as disproved, and rescore the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 53, *Does the product team see an in-app notification in time?* (A39), Item 54, *Does the product team need the unit and page of each problem?* (A40), Item 55, *Do reporters ask what became of a problem they reported?* (A41). Every case above needs the product handed over. Item 50, *Report a problem from any unit page*, the feedback tool reporters already use, was the epic's first slice.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 24.1 | Success | The reporter is on Unit A's page, and System 4 is missing | They report the problem "System 4 is missing" | The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified |
| 24.2 | Success | The reporter's problem is open | The product team marks it fixed | The reporter sees it as fixed |
| 24.3 | Failure | The reporter has left the description empty | They send the problem | Sending is refused and the description is asked for. Nothing is recorded |
| 24.4 | In progress | The reporter's problem is open | They open their problems | It shows as open, with when they reported it |
| 24.5 | Reverted | The reporter's problem is open, and they find it was their own mistake | They withdraw it | It shows as withdrawn, and the product team no longer sees it as open |
| 24.6 | Empty | The reporter has never reported a problem | They open their problems | The page says they have reported none |

---

## Epic 25 — Keep seeing unit status in my command's products when this product changes

**As a** watch officer, **I want** the published dataset to keep the fields my command's products read, whatever changes are made to this product, **so that** I keep seeing unit status without calling units.

**Problem**
Subscribers' own products read the published dataset's fields (see "What subscribers build" in spec.md). After handoff, the product team changes the product with Warp Core's low-code tools. A change that removes, renames or changes the type of a field in the published dataset breaks every product built on it, and the watch officer's view goes stale or empty, so they call units for status. The private dataset keeps most changes away from the published one, but nothing stops a change reaching it (see A31, *changes after handoff don't break the published dataset*). We believe this, but haven't confirmed it with users.

**Output**
- A change to the product that would remove, rename or change the type of a field in the published dataset cannot go live, and the product team is told which field it touches. Reports keep publishing with the current fields.
- A change that adds a field, or leaves the published dataset alone, goes live as usual.

**User outcome**
The watch officer keeps seeing unit status in their command's products through every change to this product, instead of calling units when those products break.

**Impact**
Commands keep one reliable source of unit status across the handoff and after it.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 25.V1 | Outcome reached | Subscribers' development teams | After launch, after each change that goes live, we ask whether their products lost unit status | None did | Ask them what broke, and change the epic |
| 25.V2 | A31 | The product team's changes during the handover period | We review each one in Warp Core's change history | None removed, renamed or changed the type of a field in the published dataset. Close A31 as confirmed, and rescore the epic | Close A31 as disproved, and rescore the epic |

Tested by discovery items in [backlog.md](backlog.md): Item 42, *Have dataset changes broken subscribers' products?* (Problem is real).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 25.1 | Success | The product team adds an optional report field | They make the change live | The published dataset gains the field, and every existing field is unchanged |
| 25.2 | Failure | A change removes the status reason, renames it or changes its type (one case each) | The product team tries to make it live | It does not go live, and they are told it touches the status reason. The published dataset is unchanged |
| 25.3 | In progress | A change that would remove a field has been stopped | Unit A submits a report | The report is published with the current fields |
| 25.4 | Reverted | A change has been stopped | The product team withdraws it | The product and the published dataset are as they were before the change |
| 25.5 | Empty | A change touches only a unit page, not the published dataset | The product team makes it live | It goes live, and the published dataset is unchanged |

---

## Epic 26 — Get the problems I report fixed after handoff

**As a** unit reporter, **I want** the problems I report to be fixed by the team that runs the product after handoff, **so that** I keep reporting status through the product instead of going back to phone and email.

**Problem**
After handoff, a problem a reporter reports (see Epic 24, *Tell the team that runs the product when something is wrong*) reaches a product team that did not build the product and does not write code (see A29, *the team taking over uses only low-code tools*). If they don't know what the product is made of, how to find a problem's cause, what they must never change, or who fixes what they can't, the problem stays open. The reporter works around it by phone and email, and stops trusting the product. Some parts of the product may have nobody to fix them once Rise8 leaves (see A36, *every part built with code has an owner after handoff*). We believe this, but haven't confirmed it (see A35, *the product team can learn to fix problems without Rise8*).

**Output**
- A map of the product, kept in Warp Core Secret next to it. For everything a reporter sees on a unit page, it shows the Warp Core resource behind it and what that resource does.
- A triage guide, linked from every problem notification (see Epic 24). For each kind of problem reporters send, it gives the likely cause, where to look and the fix. It also says what must never be changed: a submitted version, a field of the published dataset (see Epic 25, *Keep seeing unit status in my command's products when this product changes*), or a reportable's classification without an order to change it (see Epic 33, *See the status of units released to allies*).
- An escalation list naming who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, and whoever owns each part built with code.
- The product team's access, in place before handoff: edit rights on the product, markings for every reportable's classification (see A30, *the product team is cleared for every reportable*), and the problem, failed-submission and publishing-fault notifications (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md, and Epic 14, *Get my report published even when publishing fails*).
- A handover period in which Rise8 and the product team fix reported problems together, until the product team fixes each kind on its own.

**User outcome**
The reporter's problems keep getting fixed after handoff, so they keep reporting status through the product instead of going back to phone and email.

**Impact**
The product outlives Rise8's part in it. Units keep publishing once, and commands keep one source of unit status.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 26.V1 | Problem is real | The problems reported during the handover period (see Epic 24) | We count those the product team could not fix without Rise8, and why (see case 26.4) | Some needed Rise8 | Shorten the handover period, and rescore the epic |
| 26.V2 | Outcome reached | Each problem's reported and fixed times (see Epic 24), and reporters' count of reports sent by phone or email because the product went wrong, before handoff | After handoff, over the sample period, we measure both again | The time from reported to fixed stays within the target the product owner sets, and reports by phone or email do not rise | Extend the handover period for the kinds of problem that miss the target |
| 26.V3 | A35 | The fixes recorded during the handover period (see case 26.4) | At the end of the handover period, we check each kind of problem | The product team fixed every kind on its own at least once. Close A35 as confirmed | Close A35 as disproved, and extend the handover period or name an owner for the kinds they cannot fix |
| 26.V4 | A29 | The product team, during the handover period | They make one change in each part of the product the map shows, alone, with Warp Core's low-code tools and their own permissions | Every change is made without code or help. Close A29 as confirmed | Close A29 as disproved, and add the missing permissions to their access or name an owner in the escalation list |
| 26.V5 | A33, *a failed publish can be fixed without code* | A publishing fault staged during the handover period | The product team fixes it from the notification's steps, with Warp Core's own tools | They fix it without code or Rise8. Close A33 as confirmed | Close A33 as disproved, and name who fixes publishing faults in the escalation list |

Tested by discovery items in [backlog.md](backlog.md): Item 43, *Does every part built with code have an owner after handoff?* (A36), Item 41, *Is the product team cleared for every reportable?* (A30).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 26.1 | Success | After handoff, a reporter reports "System 4 is missing" | The product team follows the triage guide from the notification | They add System 4 in the form from Epic 23, *Report a new reportable without waiting for a release*, and mark the problem fixed, without Rise8. The reporter sees it fixed |
| 26.2 | Failure | A reported problem is a permission the shared identity service refuses | The product team looks it up in the triage guide | The guide names the identity service's owners to pass it to, and the problem stays open until they fix it |
| 26.3 | Failure | The quickest fix for a problem would change a submitted version or a field of the published dataset | The product team checks the triage guide | The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field |
| 26.4 | In progress | During the handover period, a reporter reports a problem | Rise8 and the product team fix it together | The fix is recorded with whether the product team could have made it alone, and the triage guide gains an entry if it had none |
| 26.5 | Reverted | The product team's fix breaks Unit A's page | They undo it from the change history in Warp Core | Unit A's page is as it was before the fix, and the problem shows as open again |
| 26.6 | Empty | A problem of a kind the triage guide has no entry for | The product team looks it up | The guide names who to pass unknown problems to, and the team adds an entry once it is fixed |

---

## Epic 32 — Get status from every unit my command needs

**As a** watch officer, **I want** every unit my command needs status from to publish it to the published dataset, **so that** I read their status in my command's products instead of calling each unit.

**Problem**
Only the units that use the product publish their status. For every other unit a command depends on, the watch officer still gets status by phone, chat or email, so their command's products show only part of the picture, and each of those units is asked for its status by every command that needs it. Today the product team adds each unit, which doesn't grow with the number of units and doesn't outlast Rise8's part in the product (see A42, *units can be onboarded without Rise8*). We believe commands need status from units that don't publish yet, but haven't confirmed it with them.

**Output**
- A new unit is added to the product with its reportables, through the form from Epic 23, *Report a new reportable without waiting for a release*, with no code change or release, by the product team or someone else the product owner names, so that nobody needs Rise8 to add a unit once the product is handed over.
- The same form records the command with tactical control of the new unit, which the activity dashboard needs to roll its activity up to the command (see Epic 31, *Keep reports reaching my command's network*, in spec.md). It is classified, and is entered only in production.
- The new unit's reporters get unit permission from the shared identity service, as every reporter does (see Epic 6, *Change only the units I have permission for*, in spec.md).
- A unit that stops reporting through the product is retired. It is no longer offered for new status changes, and its reports stay in its history and in the published dataset.

**User outcome**
The watch officer reads the status of every unit their command needs in their command's products, instead of calling the units that don't publish.

**Impact**
The published dataset grows with the units commands need, without Rise8, into the enterprise's source of unit status.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| 32.V1 | Outcome reached | The baseline from Item 56, *Do commands need status from units that don't publish yet?* | After launch, over the sample period, we check in the published dataset which of the units the commands named publish, and ask the same watch officers how they get those units' status | Every named unit publishes, and the watch officers get its status from their products instead of calling it | Ask the watch officers and the units what still stops them, and change the epic |
| 32.V2 | A42 | The units added after launch, and the people the product owner named to add them | After each unit is added, we ask whoever added it whether they needed Rise8, and the unit's reporters whether they needed Rise8 to submit their first report | Neither did. Close A42 as confirmed | Close A42 as disproved, and add to the epic what they needed from Rise8, such as a guide for a new unit's reporters |

Tested by a discovery item in [backlog.md](backlog.md): Item 56 (Problem is real).

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 32.1 | Success | Unit C is not in the product. Command 1 has tactical control of it, and it has System 5, which allows FMC and NMC | Someone the product owner named adds Unit C with System 5 and Command 1, and a reporter with unit permission for Unit C records and submits a status change of System 5 | The report appears in the published dataset, and each network's activity dashboard shows Unit C's activity under Command 1 |
| 32.2 | Failure | A user who is neither on the product team nor named by the product owner | They open the form to add a unit | No change is offered, and a unit added anyway is refused |
| 32.3 | In progress | Unit C has been added, and a user has no unit permission for it yet | They open Unit C's page | The page is read-only, and says they have no unit permission and how to request it from the identity service |
| 32.4 | Empty | Unit C has been added with no reportables | A reporter with unit permission for Unit C opens its page | No reportables are listed, and no status change can be recorded |
| 32.5 | Reverted | Unit C has published reports, and it stops reporting through the product | Someone the product owner named retires Unit C | Unit C is no longer offered for new status changes. Its reports stay in its history and in the published dataset |
