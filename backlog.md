# Backlog

Stories we may build later. None of them is planned yet. Terms are defined in the [spec.md](spec.md) glossary. Stories are grouped under the same themes as spec.md, plus themes that have no planned story yet, and keep their numbers wherever they sit. To plan one, move it into spec.md under its theme as the next numbered story.

## Priority

Score = (Value × Confidence) ÷ Complexity. Value (1–5) is reach and impact together, Confidence (50%, 80% or 100%) is how sure we are of the other two numbers, and Complexity (1–5) is how hard or risky the story is to build. Highest score first. Every backlog problem is still unconfirmed with users, so every confidence is 50% until its *Problem is real* validation case is measured. Measure it, and each assumption case that can be measured before planning, before a story is planned. A story whose *Problem is real* case fails is deleted.

Leadership is handing the product to another product team, which changes it only with Warp Core's low-code tools (see A29). Complexity therefore also counts anything a story needs beyond those tools, because after handoff nobody can maintain it.

| Story | Value | Confidence | Complexity | Score | Notes |
|---|---|---|---|---|---|
| Backlog 15 — Tell the team that runs the product when something is wrong | 3 | 50% | 1 | 1.50 | • *Value:* every reporter who hits a problem after handoff, when the people they knew at Rise8 are gone and the alternative is giving up on the product. Addresses A32. • *Confidence:* problem unconfirmed until after handoff. • *Complexity:* a form that records a problem and notifies the product team, which Warp Core's low-code tools give without code. |
| Backlog 14 — Report a new reportable without waiting for a release | 4 | 50% | 2 | 1.00 | • *Value:* every unit whenever it gains, retires or changes a reportable, for as long as the product runs. Without it the product falls behind the units after handoff. Addresses A29 and A30. • *Confidence:* we don't know how often reportables change, or whether the product team taking over can edit them (see A29). • *Complexity:* units and reportables kept as data with a form to edit them, which Stories 9 and 10 then read. Restricted reportables need someone cleared for them (see A30). |
| Backlog 16 — Keep seeing unit status in my command's products when this product changes | 4 | 50% | 2 | 1.00 | • *Value:* every watch officer at every subscriber, on every change to the product after handoff. One bad change blanks every product built on the published dataset. Addresses A31. • *Confidence:* we don't know how often the product will change after handoff, or how subscribers' products react to a changed field. • *Complexity:* a check on the published dataset's fields before a change goes live, which we believe Warp Core's pipeline checks give without code. |
| Backlog 9 — Show me how to fix a wrong status change on a draft | 2 | 50% | 1 | 1.00 | • *Value:* only reporters who get a status change wrong, before submitting. Mistakes still get fixed without it, only more slowly. • *Confidence:* problem unconfirmed. • *Complexity:* guidance and a warning on top of the dismiss and record actions that Stories 7 and 10 already give. |
| Backlog 12 — Say why I invalidated a report | 2 | 50% | 1 | 1.00 | • *Value:* only reporters who invalidate a report, which should be rare, and the calls it saves them. Addresses A25. • *Confidence:* problem unconfirmed. • *Complexity:* one required field on the invalid version that Story 11 already saves and publishes. |
| Backlog 17 — Get the problems I report fixed after handoff | 5 | 50% | 3 | 0.83 | • *Value:* every reporter, on every problem, for as long as the product runs after handoff. Without it, Backlog 15 reports problems nobody can fix. Addresses A35, A36, A29 and A33. • *Confidence:* leadership has asked for the handoff, but whether the product team can fix problems without Rise8 is only our belief. • *Complexity:* no feature code, but the triage guide needs real problems from Backlog 15, access and escalation need agreement from several owners, and the handover period's length rests on A35. |
| Backlog 8 — See how long a draft has been waiting | 3 | 50% | 2 | 0.75 | • *Value:* every reporter, on every draft, during the incidents where the strictest timing standard of about 5 minutes bites. Addresses A10. • *Confidence:* problem unconfirmed, and its worth depends on the reporter choosing the waiting period (see A10). • *Complexity:* one elapsed time per draft from the product's clock, but keeping it up to date without a reload may need a custom widget beyond the low-code tools. |
| Backlog 6 — See when each report was published | 3 | 50% | 2 | 0.75 | • *Value:* watch officers, only during after-action reviews, but it also shows whether publishing takes a large part of the timing standard, on SECRET at least. Addresses A3. • *Confidence:* problem unconfirmed. • *Complexity:* one more time in the history, read from the published dataset the same way as in Backlog 3. |
| Backlog 5 — Get my report published even when publishing fails | 5 | 50% | 5 | 0.50 | • *Value:* every report to every subscriber. A silent failure means the command never sees the change. Addresses A14 and A33. • *Confidence:* we don't know how often publishing fails, whether Warp Core Secret lets us detect and retry it (see A14), or whether the product team can fix a fault without code (see A33). • *Complexity:* retry, notification with steps a non-engineer can follow, and exactly-once publishing in submission order, all on a platform whose failure behaviour we don't know. |
| Backlog 3 — Know my report was published | 3 | 50% | 3 | 0.50 | • *Value:* every reporter after every submission, and fewer duplicate reports for subscribers. Addresses A14. • *Confidence:* problem unconfirmed, and rests on A14 like Backlog 5. • *Complexity:* reads publish state back from the published dataset, and its "Not published yet" state needs the retry from Backlog 5. |
| Backlog 10 — Link a status change to the change that caused it | 3 | 50% | 3 | 0.50 | • *Value:* every incident where one change causes another, which subscribers then see as one incident. Addresses A11 and A24. • *Confidence:* we don't know how often changes are connected, or whether SYSCAP reportables belong to OPSCAP ones (see A24). • *Complexity:* a link between status changes, published with each report, on a model of reportables that changes if A24 is false. |
| Backlog 7 — Export a unit's history | 2 | 50% | 2 | 0.50 | • *Value:* watch officers, only during after-action reviews, saving copying time rather than enabling something new. • *Confidence:* problem unconfirmed. • *Complexity:* we believe Warp Core's built-in table export and markings give the file and the clearance filtering (see Story 9) without code. Progress for large exports may not be. |
| Backlog 13 — Keep reporting when permissions can't be checked | 3 | 50% | 5 | 0.30 | • *Value:* every reporter, but only during an identity service outage, when the alternative is phone or email. Addresses A9. • *Confidence:* we don't know how often the shared identity service is unreachable, or whether its owners accept a last-confirmed permission. • *Complexity:* keeping permissions safely, recording which changes used them, and agreement from the identity service's owners. We know of no low-code way to keep a permission from an outside service, so the product team could not maintain it. |
| Backlog 11 — Get a draft from a system's own status | 3 | 50% | 5 | 0.30 | • *Value:* reporters on systems that report their own status, on every change. Addresses A12 and A34. • *Confidence:* we don't know which systems report their own status, whether the product can receive it (see A12), or whether it can be connected without code (see A34). • *Complexity:* an integration for each system, on data and interfaces we haven't seen, that the product team must keep working after handoff. |

---

# Reporting a status change

Fewer changes typed by hand, related changes linked, help while a draft waits, confidence that a submitted report reached the published dataset, and a reason for each invalidation.

---

## Backlog 11 — Get a draft from a system's own status

**As a** unit reporter, **I want** a status change that a system reports about itself to arrive as a draft, **so that** I confirm it instead of typing it in.

**Problem**
Some systems may already report their own status. If they do, the reporter types into the product a change it could have received, which uses time against the timing standard and lets mistakes in. We don't know which systems report their own status, whether the product can receive it (see A12), or whether the product team can connect a system without code (see A34).

**Output**
- For a system that reports its own status, the product receives each status change and records it, with its reportable, status and time of incident, which drafts a report (see Story 7).
- The reporter fills in the report fields and submits or dismisses the draft like any other. Nothing is published until the reporter submits.

**User outcome**
The reporter confirms the status changes that systems report, instead of typing them in.

**Impact**
Status changes reach the command sooner, with fewer mistakes.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B11.V1 | Problem is real | Reporters of the systems found in B11.V4, before planning | We time how long they take to record a status change by hand | The product owner judges the time a large enough part of the timing standard to cut. It is the baseline for B11.V3 | Delete the story |
| B11.V2 | Output works | The status changes each connected system reports, and the drafts made from them | After launch, at each release, we compare the two | Every reported change became one draft with the same reportable, status and time of incident | A defect: tell the product team which system's drafts are missing, and fix it |
| B11.V3 | Outcome reached | Each connected system's time from incident to submission before it was connected, from the product's data | After launch, over the sample period, we compare it with the time after | The time falls for every connected system | Ask reporters what they still do by hand, and change the story |
| B11.V4 | A12 | The product owner's list of each unit's systems | Before planning, we ask the product owner which of them report their own status | None does. Close A12 as confirmed, and delete the story | Close A12 as disproved, and rescore the story for the systems that do |
| B11.V5 | A34 | Each system found in B11.V4 | Before planning, we ask the platform owners whether it can be connected with Warp Core's low-code data tools | Every one can. Close A34 as confirmed | Close A34 as disproved, raise the story's complexity, and connect only the systems that can be |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B11.1 | Success | System 1 of Unit A reports its own status, and goes from FMC to NMC | The product receives the change | A draft for System 1 at NMC is made, with the time of incident System 1 reported. Nothing is published |
| B11.2 | Failure | System 1 reports a status it does not allow | The product receives it | No draft is made, and the product team is notified |
| B11.3 | In progress | A draft from System 1 is waiting | System 1 reports another change | A second draft is made. Each is submitted or dismissed on its own |
| B11.4 | Reverted | A draft from System 1 is waiting, and the change was a false positive | The reporter dismisses it | Nothing is published, and System 1's current status is unchanged |
| B11.5 | Empty | System 2 does not report its own status | Its status changes | No draft is made. The reporter records the change by hand (see Story 10) |

---

## Backlog 10 — Link a status change to the change that caused it

**As a** unit reporter, **I want** to link a status change to the one that caused it, **so that** subscribers see one incident instead of unrelated reports.

**Problem**
One incident can change several reportables, for example when an OPSCAP reportable drops because a SYSCAP one did. Each status change drafts its own report, so the incident reaches subscribers as separate reports, and the reporter explains the connection in each status reason or by phone. We believe this, but haven't confirmed it with users (see A11 and A24).

**Output**
- When recording a status change, the reporter may choose another status change of the same unit as its cause. Only one whose report has been submitted can be chosen.
- Each report is still drafted, submitted and published on its own (see Story 1), and the link is published with it.

**User outcome**
The reporter links related changes once, instead of explaining the connection in each report or by phone.

**Impact**
Subscribers see which degradations share a cause, and act on the incident rather than on each report.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B10.V1 | Problem is real | The status reasons in the published dataset over the sample period, before planning | We count those that refer to another reportable's change, and ask reporters how they tell subscribers that changes are connected | Some do, or reporters phone to explain. The count is the baseline for B10.V3 | Delete the story |
| B10.V2 | Output works | Every link in the published dataset | After launch, at each release, we check what each one points to | Every link points to a submitted status change of the same unit | A defect: add the missing test case and fix it |
| B10.V3 | Outcome reached | The baseline from B10.V1 | After launch, over the sample period, we count the status reasons that refer to another reportable's change, and ask reporters again | Fewer status reasons explain a connection, and reporters no longer phone to explain one | Ask reporters why, and change the story |
| B10.V4 | A11 | The connected changes found in B10.V1 | Before planning, we ask reporters and the product owner whether separate reports with a link are enough, or units must report connected changes together | Separate reports with a link are enough. Close A11 as confirmed | Close A11 as disproved, and rewrite the story to report connected changes together |
| B10.V5 | A24 | Each unit's reportables | Before planning, we ask the product owner whether a SYSCAP reportable can belong to an OPSCAP one | It cannot. Close A24 as confirmed | Close A24 as disproved, and rewrite the story so the link comes from which OPSCAP reportable a SYSCAP one belongs to |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B10.1 | Success | Unit A has submitted a report of System 1 at NMC, and its OPSCAP reportable drops to PMC because of it | The reporter records the OPSCAP change with System 1's change as its cause, and submits its report | The OPSCAP report is published with a link to System 1's status change |
| B10.2 | Failure | Unit A and Unit B both have submitted reports | The reporter chooses a cause for a status change of Unit A | Only Unit A's status changes are offered |
| B10.3 | In progress | System 1's status change is still a draft | The reporter chooses a cause for the OPSCAP change | System 1's change is not offered until its report is submitted |
| B10.4 | Reverted | The reporter has chosen System 1's change as the cause of the OPSCAP change, before submitting | They remove the cause | The OPSCAP draft has no cause and keeps its report fields |
| B10.5 | Empty | Unit A has no submitted reports | The reporter records a status change | No cause is offered, and the change is recorded without one |

---

## Backlog 9 — Show me how to fix a wrong status change on a draft

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Problem**
A draft's reportable, status and time of incident cannot be edited (see Story 7). A reporter who tries to change one finds it locked, and may not know that the fix is to dismiss the draft and record a new status change. We believe this, but haven't confirmed it with users.

**Output**
- When the reporter tries to change a draft's reportable, status or time of incident, the draft tells them to dismiss it and record a new status change, and offers both.
- Before dismissing, it warns that the report fields already filled in will be lost.
- Each time the guidance is shown, the product records it with its unit and time, and whether the reporter then dismissed the draft.

**User outcome**
The reporter fixes a wrong status change on a draft themselves, first time, instead of asking someone how.

**Impact**
Wrong status changes are fixed before they are submitted, so fewer mistakes reach subscribers.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B9.V1 | Problem is real | The product team's help requests and reporters, over the sample period, before planning | We count the requests for help with a locked field, and ask reporters whether they submitted a draft they knew was wrong because they could not change it | Some are found. The count of requests is the baseline for B9.V3 | Delete the story |
| B9.V2 | Output works | A test draft on each release | At each release, we try to change its reportable, status and time of incident | Every attempt shows the guidance, and is recorded (see case B9.1) | A defect: add the missing test case and fix it |
| B9.V3 | Outcome reached | The baseline from B9.V1 | After launch, over the sample period, we count the times the guidance was followed by a dismissal, and the requests for help with a locked field | Reporters dismiss and re-record after the guidance, and requests for help fall below the baseline | Ask reporters what was unclear, and change the guidance |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B9.1 | Success | A draft for a status change of System 1 to NMC | The reporter tries to change its reportable, status or time of incident (one case each) | The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with Unit A and the time |
| B9.2 | In progress | The reporter has filled in some report fields on the draft | They choose to dismiss it from the guidance | They are warned that the report fields will be lost before the draft is dismissed |
| B9.3 | Reverted | The guidance is showing | The reporter closes it | The draft is unchanged |
| B9.4 | Failure | The user has no unit permission for Unit A | They view one of Unit A's drafts | No guidance or change controls are offered (see Story 6) |
| B9.5 | Empty | The reporter changes only report fields on the draft | They edit them | No guidance is shown |

---

## Backlog 8 — See how long a draft has been waiting

**As a** unit reporter, **I want** each draft to show how long it has been since the time of incident, **so that** I can judge how much longer I can wait to confirm a change before I risk missing the timing standard.

**Problem**
While a draft waits (see Story 7), the reporter has to work out for themselves how long it has been since the incident. During a busy incident they can lose track, and submit too early or too late for the timing standard, which at its strictest is about 5 minutes. We believe this, but haven't confirmed it with users.

**Output**
- Each draft shows the time elapsed since its time of incident, and keeps it up to date while the reporter is on the page.

**User outcome**
The reporter submits each confirmed change in time, without working out the elapsed time in their head.

**Impact**
More reports reach the command with tactical control within the timing standard.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B8.V1 | Problem is real | Reporters at several units, before planning | We ask how they track the time since an incident, and how often they misjudge it | They misjudge it, or track it by hand during incidents | Delete the story |
| B8.V2 | Output works | A test draft on each release | At each release, we compare the elapsed time it shows with the product's clock, and again after time passes | They match, without a page reload | A defect: add the missing test case and fix it |
| B8.V3 | Outcome reached | Each reportable's timing standard, from the product owner, and the share of reports that missed it over the sample period before launch, from the product's data | After launch, over the sample period, we compare each report's submission time with its time of incident | A smaller share of reports misses its timing standard | Ask reporters why they still miss it, and change the story |
| B8.V4 | A10 | The governing reporting instruction | Before planning, we ask the product owner whether it sets a waiting period for any reportable | It sets none. Close A10 as confirmed | Close A10 as disproved, and rewrite the story to show the time left in each reportable's waiting period |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B8.1 | Success | A draft has a time of incident in the past | The reporter opens it | It shows the time elapsed since the time of incident |
| B8.2 | In progress | The reporter has a draft open | Time passes | The elapsed time goes up without a page reload |
| B8.3 | Failure | The reporter's device clock is wrong | The reporter opens a draft | The elapsed time is worked out from the product's clock, not the device's |
| B8.4 | Empty | Unit A has no drafts | The reporter opens Unit A's page | No elapsed time is shown |

---

## Backlog 3 — Know my report was published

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
| B3.V1 | Problem is real | Reporters, the commands they call, and the published dataset, over the sample period, before planning | We count the calls to check that a report went through, and the reports submitted twice for the same reportable, status and time of incident | Some are found. The counts are the baseline for B3.V3 | Delete the story |
| B3.V2 | Output works | Every submitted report, and the published dataset | After launch, at each release, we compare each report's publishing state with the dataset | Every state matches the dataset | A defect: add the missing test case and fix it |
| B3.V3 | Outcome reached | The baseline from B3.V1 | After launch, over the sample period, we count the same again | Both counts fall below the baseline | Ask reporters why they still check, and change the story |
| B3.V4 | A14 | Warp Core Secret's publishing | Before planning, we ask the platform owners whether the product can tell when publishing a report fails, retry it and notify the product team | It can. Close A14 as confirmed | Close A14 as disproved, and drop the "Not published yet" state from the story |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B3.1 | Success | Unit A's report has been published | The reporter views it | It shows "Published" with the publish time |
| B3.2 | Failure | The report cannot be published to the published dataset | The reporter views the report | The report shows "Not published yet" and that it is being retried |
| B3.3 | In progress | The reporter has submitted, and the report is not yet in the published dataset | The reporter views the report | It shows "Publishing" until the dataset confirms it, then "Published" with the time |
| B3.4 | Empty | Unit A has not submitted any reports | The reporter opens its reports | The page says there are no submitted reports |

---

## Backlog 5 — Get my report published even when publishing fails

**As a** unit reporter, **I want** the product to keep trying to publish my report if publishing fails, and to get it fixed if it keeps failing, **so that** my report still reaches subscribers, especially the command, without my submitting it again.

**Problem**
A submitted report is saved in the private dataset and then published to the published dataset. If publishing fails, the reporter has no way to know it or fix it, so the command may never see the change. We don't know how publishing fails today, or whether the platform lets us detect and retry a failure (see A14). After handoff, the product team fixing it will not write code (see A33).

**Output**
- If a submitted report cannot be published, the product keeps retrying on the reporter's behalf. The report stays in the private dataset and is never lost.
- If retrying keeps failing, the product team is notified with the report, the failure and the steps to fix it in Warp Core's own tools, so they can get the report to subscribers as soon as possible.
- Reports for the same reportable are published in the order they were submitted, so a retried report never replaces a later one.

**User outcome**
The reporter submits once and returns to the incident, even when publishing fails. They don't re-submit or fall back to email, chat or phone.

**Impact**
A publishing fault doesn't stop a status change reaching the command, and it is fixed sooner.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B5.V1 | Problem is real | Warp Core Secret's publishing, before planning | We ask the platform owners how, and how often, publishing to a dataset fails | It fails often enough that the product owner wants it handled | Delete the story |
| B5.V2 | Output works | The private and published datasets, and the notifications sent to the product team | After launch, at each release, we compare them | Every submitted report reached the published dataset exactly once, or the product team was notified | A defect: tell subscribers which reports are missing, and fix it |
| B5.V3 | Outcome reached | The published dataset and reporters | After launch, over the sample period, we count the reports submitted twice for the same status change, and ask reporters whether they sent a report another way because publishing failed | None was re-submitted or sent another way because publishing failed | Ask reporters why, and change the story |
| B5.V4 | A14 | Warp Core Secret's publishing | Before planning, we ask the platform owners whether the product can tell when publishing a report fails, retry it and notify the product team | It can. Close A14 as confirmed | Close A14 as disproved, and rewrite the story around what the platform does give |
| B5.V5 | A33 | A publishing fault staged during the handover period | The product team fixes it from the notification's steps, with Warp Core's own tools | They fix it without code or Rise8. Close A33 as confirmed | Close A33 as disproved, and name who fixes publishing faults after handoff (see Backlog 17) |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B5.1 | Success | Publishing Unit A's report fails once | The product retries | The report appears in the published dataset exactly once. The reporter does nothing |
| B5.2 | Failure | Publishing Unit A's report keeps failing | Retrying does not succeed | The product team is notified with the report, the failure and the steps to fix it. The report stays in the private dataset |
| B5.3 | In progress | Unit A's report is being retried | A subscriber reads the published dataset | The report is not there yet, and Unit A's last published report is still shown |
| B5.4 | In progress | An earlier report for System 1 is being retried | A later report for System 1 is submitted | Both are published in the order they were submitted, and the later one stays the latest |
| B5.5 | Success | The product team has fixed a publishing fault | Publishing resumes | Every waiting report appears in the published dataset exactly once, in submission order |
| B5.6 | Empty | Every report has been published | No publish fails | The product team gets no notification |

---

## Backlog 12 — Say why I invalidated a report

**As a** unit reporter, **I want** to give a reason when I invalidate a report, **so that** subscribers know why without calling me.

**Problem**
An invalidated report shows only that it is invalid (see Story 11). Subscribers cannot tell why, or whether a replacement is coming, and may call the unit to ask in the middle of the incident. We believe this, but haven't confirmed it with users (see A25).

**Output**
- Invalidating a report asks for a reason, and cannot be confirmed without one.
- The reason is saved in the invalid version and published with it (see Story 1).

**User outcome**
The reporter explains an invalidation once, in the product, instead of answering calls about it.

**Impact**
Subscribers know at once whether to wait for a replacement report, and the reason stays on the record.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B12.V1 | Problem is real | Units that invalidated a report (see Story 11), over the sample period, before planning | We count the calls and messages they got asking about a report they took back | Some are found. The count is the baseline for B12.V3 | Delete the story |
| B12.V2 | Output works | Every invalid version in the published dataset | After launch, at each release, we check it | Every one has a reason | A defect: add the missing test case and fix it |
| B12.V3 | Outcome reached | The baseline from B12.V1 | After launch, over the sample period, we count the same again | Calls and messages about invalidated reports fall below the baseline | Ask subscribers what the reason leaves out, and change the story |
| B12.V4 | A25 | Invalidated reports published without a reason | Before planning, we ask watch officers whether they can tell why a report was invalidated, and whether a replacement is coming | They can. Close A25 as confirmed, and delete the story | Close A25 as disproved, and rescore the story |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B12.1 | Success | Unit A published System 1 at NMC, but it was System 2 that changed | The reporter invalidates the report with the reason "Reported against the wrong system" and confirms | The invalid version is published with the reason |
| B12.2 | Failure | The reporter has chosen to invalidate a report and left the reason empty | They confirm | Invalidation is blocked and the reason is asked for. Nothing is published |
| B12.3 | In progress | The reporter has typed a reason but not confirmed | A subscriber reads the published dataset | The report still counts toward current status, and no reason is shown |
| B12.4 | Reverted | The reporter has typed a reason | They cancel | Nothing is saved or published, and the report still counts toward current status |
| B12.5 | Empty | A report has never been invalidated | A subscriber reads it | It has no invalidation reason |

---

# Who may change and see a unit's data

Keeping units able to report when their permissions cannot be checked.

---

## Backlog 13 — Keep reporting when permissions can't be checked

**As a** unit reporter, **I want** to keep changing my units' data when the shared identity service cannot be reached, **so that** an outage doesn't stop me reporting within the timing standard.

**Problem**
If the shared identity service cannot be reached, every change is refused (see Story 6). An outage during an incident stops the reporter recording and submitting, and they fall back to phone or email. We don't know how often or for how long the service is unreachable (see A9).

**Output**
- If the identity service cannot be reached, the product uses the unit permission it last confirmed for the user, for a limited time that the product owner sets. After that time, or when no permission was ever confirmed, every change is refused as in Story 6.
- Each change made this way is recorded as made without a live check, so it can be traced later.
- Once the service can be reached again, every change is checked live.

**User outcome**
The reporter keeps reporting through an identity service outage, instead of falling back to phone or email.

**Impact**
Status changes still reach the command within the timing standard during an outage, and every change can still be traced to a user who was permitted for the unit.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B13.V1 | Problem is real | The shared identity service, before planning | We ask its owners how often and for how long it is unreachable, and whether they accept a last-confirmed permission | It is unreachable often enough that the product owner wants it handled, and the owners accept it | Delete the story |
| B13.V2 | Output works | The changes made during each outage | After launch, after each outage, we check each change's last confirmed permission | Every change was made on a permission confirmed within the set time, and is recorded as made without a live check | A defect: tell the identity service's owners which changes were made, and fix it |
| B13.V3 | Outcome reached | Reporters of the units that tried to change data during an outage | After launch, after each outage, we ask whether they sent any report by phone or email instead | None did because permissions could not be checked | Ask reporters why, and change the story |
| B13.V4 | A9 | The changes Story 6 refused because the identity service could not be reached | Before planning, we compare each refused report's eventual submission time with its time of incident and timing standard | No refusal kept a report past its timing standard. Close A9 as confirmed, and delete the story | Close A9 as disproved, and rescore the story |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B13.1 | Success | The user's unit permission for Unit A was confirmed within the set time, and the identity service cannot be reached | They submit a draft on Unit A's page | The report is published, and recorded as made without a live check |
| B13.2 | Failure | The user's unit permission for Unit A was last confirmed longer ago than the set time, and the identity service cannot be reached | They submit | The submission is refused as in Story 6. The draft is kept |
| B13.3 | Empty | The user's unit permission for Unit A has never been confirmed, and the identity service cannot be reached | They open Unit A's page | The page is read-only |
| B13.4 | In progress | The user is changing Unit A's data on a last-confirmed permission | The identity service can be reached again | Their next change is checked live |
| B13.5 | Reverted | The identity service can be reached again, and says the user no longer has unit permission for Unit A | They open Unit A's page | The page is read-only. Changes they made during the outage stay, recorded as made without a live check |

---

# Looking back

More from a unit's history than Story 5 gives.

---

## Backlog 6 — See when each report was published

**As a** watch officer, **I want** each report in a unit's history to show when it was published as well as when it was submitted, **so that** I can tell when subscribers could actually see each change.

**Problem**
The history shows each report's submission time (see Story 5), but a report is not always published when it is submitted. In an after-action review, the watch officer cannot tell when a change became visible to subscribers, which is what matters for the timing standard. We believe this, but haven't confirmed it with users.

**Output**
- Each report in the history shows its publish time next to its submission time.
- A report that is not yet published says so, instead of showing a publish time.
- If the history can be exported (see Backlog 7), the export includes both times.

**User outcome**
The watch officer builds a timeline of when subscribers could see each change, not only when the unit sent it.

**Impact**
After-action reviews measure the timing standard against when the command could see a report, and expose publishing delays.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B6.V1 | Problem is real | Watch officers who write after-action reviews, before planning | We ask whether their reviews need the time a report became visible, and how they find it today | They need it | Delete the story |
| B6.V2 | Output works | Every published report in the history | After launch, at each release, we compare its publish time with the published dataset | Every publish time matches | A defect: warn watch officers not to rely on publish times until it is fixed |
| B6.V3 | Outcome reached | The after-action reviews written after launch | Over the sample period, we read them | They cite publish times from the history | Ask watch officers what they used instead, and why |
| B6.V4 | A3 | Each report's submission time, and when a subscriber on TOP SECRET receives it | Before planning, over the sample period, a subscriber's development team on TOP SECRET records when each report arrives, and we compare the times | The time from submission to arrival is within the part of the timing standard the product owner accepts. Close A3 as confirmed | Close A3 as disproved, rescore the story, and take the delay to the platform owners |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B6.1 | Success | Unit A's report was submitted and published at the same moment | The watch officer opens Unit A's history | The report shows the same submission time and publish time |
| B6.2 | Success | Unit A's report was published some time after it was submitted | The watch officer opens Unit A's history | The report shows both times, and they differ |
| B6.3 | In progress | Unit A's report has been submitted but not yet published | The watch officer opens Unit A's history | The report shows its submission time and says it is not yet published |
| B6.4 | Failure | The publish time cannot be read from the published dataset | The watch officer opens Unit A's history | The report shows its submission time and says the publish time is unavailable, not a wrong time |
| B6.5 | Empty | Unit A has never reported | The watch officer opens Unit A's history | The page says there are no reports for Unit A |

---

## Backlog 7 — Export a unit's history

**As a** watch officer, **I want** to export a unit's history for a chosen date range, **so that** I can use it in an after-action review without retyping it.

**Problem**
The history can be read in the product (see Story 5), but an after-action review is written and briefed elsewhere. Copying reports out by hand is slow and error-prone. We believe this, but haven't confirmed it with users.

**Output**
- The watch officer chooses a unit and a date range, and gets a file holding exactly the reports in that range, with the same fields as the history.
- The export shows only the reportables the watch officer is cleared to see (see Story 9).

**User outcome**
The watch officer takes the history into their after-action review in one step, instead of copying reports by hand.

**Impact**
After-action reviews are faster and quote the record exactly.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B7.V1 | Problem is real | One event's reports, before planning | We time a watch officer copying them into an after-action review, and count the copying mistakes | Watch officers say the time or the mistakes hold up their reviews. The time is the baseline for B7.V3 | Delete the story |
| B7.V2 | Output works | A test export of a unit's history for a date range | After launch, at each release, we compare it with the history for the same range | It holds exactly the reports in the range, with none missing or altered, and only the reportables the user is cleared to see | A defect: warn watch officers not to rely on exports until it is fixed |
| B7.V3 | Outcome reached | The baseline from B7.V1, Warp Core's record of exports, and the after-action reviews written after launch | Over the sample period, we count the exports and read the reviews | Reviews use exported histories instead of hand-copied ones | Ask watch officers why they still copy by hand, and change the story |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B7.1 | Success | Unit A has reports inside and outside a chosen date range | The watch officer exports that range | The file holds exactly the reports in the range |
| B7.2 | Failure | The export cannot be generated | The watch officer asks for it | They are told it failed and can try again. No partial file is offered |
| B7.3 | In progress | A large export is being generated | The watch officer waits | Progress is shown, and the file is offered when it is ready |
| B7.4 | Empty | Unit A has no reports in the chosen date range | The watch officer exports that range | They are told there are no reports in the range, and no empty file is offered |

---

# Keeping the product working after handoff

The product keeps matching the units it serves, problems reach the team that runs it and get fixed, and subscribers' products keep working, once the product is handed to a team that changes it without code.

---

## Backlog 14 — Report a new reportable without waiting for a release

**As a** unit reporter, **I want** a reportable my unit gains, or a change to the status levels a reportable allows, to be in the product as soon as it is real, **so that** I report it through the product instead of by phone or email.

**Problem**
A unit's reportables change over time: it takes on a new system, retires one, or a reportable's status levels change. If they are set in the product's code, only an engineer can change them, and after handoff the product team changes the product without writing code (see A29). Until someone changes it, the reporter cannot report the new reportable through the product and reports it the old way. A restricted reportable also needs someone cleared for its classification to add it (see A30). We believe this, but haven't confirmed it with users.

**Output**
- Units, their reportables, and each reportable's kind (OPSCAP or SYSCAP), status levels and classification are kept as data in Warp Core Secret, not in code.
- The product team adds, changes and retires them through a form in the product, with no code change or release. Only the product team may use the form.
- A retired reportable is no longer offered for new status changes. Its reports stay in the history and the published dataset.

**User outcome**
The reporter reports a new reportable through the product from the day it is added, instead of reporting it the old way until the product catches up.

**Impact**
The product keeps matching the units it serves after handoff, so the published dataset stays the one place subscribers find unit status.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B14.V1 | Problem is real | Units' reportables, before planning | We ask the product owner how often units gain, retire or change a reportable | Often enough that waiting for a release would leave reportables out of the product | Delete the story |
| B14.V2 | Output works | Every change saved in the form | After launch, at each release, we compare them with the unit pages | Every change is offered on its unit page, with no code change | A defect: add the missing test case and fix it |
| B14.V3 | Outcome reached | The reportables added through the form | After launch, over the sample period, we ask reporters whether they reported any reportable outside the product because the product did not have it yet | None was | Ask the product team what slowed the change, and change the story |
| B14.V4 | A29 | The team taking over, before handoff | They add a reportable to a test copy of the product with only Warp Core's low-code tools and their own permissions | They add it without code or help. Close A29 as confirmed | Close A29 as disproved, and give them the permissions or tools they lack before handoff (see Backlog 17) |
| B14.V5 | A30 | The product team's clearances, and every reportable's classification | Before handoff, we compare them | Someone on the team is cleared for every classification. Close A30 as confirmed | Close A30 as disproved, and name who adds restricted reportables after handoff (see Backlog 17) |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B14.1 | Success | Unit A gains System 4, which allows FMC and NMC | The product team adds System 4 to Unit A as SYSCAP, with its status levels and classification, and the reporter then records a status change | System 4 is offered, with only FMC and NMC |
| B14.2 | Success | System 1 no longer allows PMC | The product team removes PMC from System 1 | PMC is no longer offered for System 1. Its earlier PMC reports are unchanged |
| B14.3 | Failure | The product team adds a reportable without a kind, status levels or classification (one case each) | They save it | Saving is refused and the missing value is named. Nothing new is offered to the reporter |
| B14.4 | Failure | A user who is not on the product team | They open the form | No change is offered, and a change sent anyway is refused |
| B14.5 | In progress | The reporter has a draft for System 1 waiting | The product team adds System 4 to Unit A | The draft is unchanged, and System 4 is offered for the next status change |
| B14.6 | Reverted | System 4 has published reports | The product team retires it | System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset |
| B14.7 | Empty | Unit B has no reportables | The product team opens Unit B in the form | The form says Unit B has no reportables, and offers to add one |

---

## Backlog 15 — Tell the team that runs the product when something is wrong

**As a** unit reporter, **I want** to tell the team that runs the product about a problem from the page where I found it, **so that** it reaches the people who can fix it without my finding out who to call.

**Problem**
When the product goes wrong, for example a reportable is missing or a submission fails, the reporter has to find out who runs it. After handoff, the people they knew at Rise8 are gone, and they may not know who the new product team is (see A32). They report status by phone or email instead, and the problem stays unfixed. We believe this, but haven't confirmed it with users.

**Output**
- Every unit page offers "Report a problem". The reporter describes it, and the product records it with the unit, the page, the reporter and the time, and notifies the product team.
- The reporter sees each problem they reported, and whether it is open, fixed or withdrawn.
- Reporting a problem never changes the unit's data, and needs no unit permission.

**User outcome**
The reporter reports a problem with the product from inside it, and keeps reporting status through it, instead of hunting for someone to call.

**Impact**
Problems reach the product team after handoff, instead of being lost or reaching people who have left. Getting them fixed is Backlog 17.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B15.V1 | Problem is real | Rise8 and the program office, after handoff | Over the sample period, we count the calls and messages about the product that reach them instead of the product team | Some do. The count is the baseline for B15.V3 | Delete the story |
| B15.V2 | Output works | Every problem reported, and the notifications sent | After launch, at each release, we compare them | Every problem reached the product team with its unit, page, reporter and time | A defect: add the missing test case and fix it |
| B15.V3 | Outcome reached | The baseline from B15.V1 | After launch, over the sample period, we count the problems reported through the product and the calls and messages that reach Rise8 or the program office, and ask reporters how many status reports went by phone or email because the product went wrong | Problems arrive through the product, calls and messages fall below the baseline, and fewer reports go by phone or email | Ask reporters why they didn't use the form, and change the story |
| B15.V4 | A32 | Reporters at each unit, after handoff | We ask who runs the product and how to reach them | They name the product team and how to reach it. Close A32 as confirmed, and rescore the story | Close A32 as disproved, and rescore the story |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B15.1 | Success | The reporter is on Unit A's page, and System 4 is missing | They report the problem "System 4 is missing" | The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified |
| B15.2 | Success | The reporter's problem is open | The product team marks it fixed | The reporter sees it as fixed |
| B15.3 | Failure | The reporter has left the description empty | They send the problem | Sending is refused and the description is asked for. Nothing is recorded |
| B15.4 | In progress | The reporter's problem is open | They open their problems | It shows as open, with when they reported it |
| B15.5 | Reverted | The reporter's problem is open, and they find it was their own mistake | They withdraw it | It shows as withdrawn, and the product team no longer sees it as open |
| B15.6 | Empty | The reporter has never reported a problem | They open their problems | The page says they have reported none |

---

## Backlog 16 — Keep seeing unit status in my command's products when this product changes

**As a** watch officer, **I want** the published dataset to keep the fields my command's products read, whatever changes are made to this product, **so that** I keep seeing unit status without calling units.

**Problem**
Subscribers' own products read the published dataset's fields (see "What subscribers build" in spec.md). After handoff, the product team changes the product with Warp Core's low-code tools. A change that removes, renames or changes the type of a field in the published dataset breaks every product built on it, and the watch officer's view goes stale or empty, so they call units for status. The private dataset keeps most changes away from the published one, but nothing stops a change reaching it (see A31). We believe this, but haven't confirmed it with users.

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
| B16.V1 | Problem is real | Subscribers' development teams, before planning | We ask how often a change to a Warp Core dataset they build on has broken their products, and how they found out | It has happened | Delete the story |
| B16.V2 | Output works | The published dataset's fields at launch | After launch, at each change that goes live, we compare its fields with them | No field was removed, renamed or changed in type | A defect: tell subscribers' development teams which field changed, and restore it |
| B16.V3 | Outcome reached | Subscribers' development teams | After launch, after each change that goes live, we ask whether their products lost unit status | None did | Ask them what broke, and change the story |
| B16.V4 | A31 | The product team's changes during the handover period | We review each one in Warp Core's change history | None removed, renamed or changed the type of a field in the published dataset. Close A31 as confirmed, and rescore the story | Close A31 as disproved, and rescore the story |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B16.1 | Success | The product team adds an optional report field | They make the change live | The published dataset gains the field, and every existing field is unchanged |
| B16.2 | Failure | A change removes the status reason, renames it or changes its type (one case each) | The product team tries to make it live | It does not go live, and they are told it touches the status reason. The published dataset is unchanged |
| B16.3 | In progress | A change that would remove a field has been stopped | Unit A submits a report | The report is published with the current fields |
| B16.4 | Reverted | A change has been stopped | The product team withdraws it | The product and the published dataset are as they were before the change |
| B16.5 | Empty | A change touches only a unit page, not the published dataset | The product team makes it live | It goes live, and the published dataset is unchanged |

---

## Backlog 17 — Get the problems I report fixed after handoff

**As a** unit reporter, **I want** the problems I report to be fixed by the team that runs the product after handoff, **so that** I keep reporting status through the product instead of going back to phone and email.

**Problem**
After handoff, a problem a reporter reports (see Backlog 15) reaches a product team that did not build the product and does not write code (see A29). If they don't know what the product is made of, how to find a problem's cause, what they must never change, or who fixes what they can't, the problem stays open. The reporter works around it by phone and email, and stops trusting the product. Some parts of the product may have nobody to fix them once Rise8 leaves (see A36). We believe this, but haven't confirmed it (see A35).

**Output**
- A map of the product, kept in Warp Core Secret next to it. For everything a reporter sees on a unit page, it shows the Warp Core resource behind it and what that resource does.
- A triage guide, linked from every problem notification (see Backlog 15). For each kind of problem reporters send, it gives the likely cause, where to look and the fix. It also says what must never be changed: a submitted version, a field of the published dataset (see Backlog 16), or a reportable's classification.
- An escalation list naming who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, and whoever owns each part built with code.
- The product team's access, in place before handoff: edit rights on the product, markings for every reportable's classification (see A30), and the problem and publishing-fault notifications (see Backlog 5).
- A handover period in which Rise8 and the product team fix reported problems together, until the product team fixes each kind on its own.

**User outcome**
The reporter's problems keep getting fixed after handoff, so they keep reporting status through the product instead of going back to phone and email.

**Impact**
The product outlives Rise8's part in it. Units keep publishing once, and commands keep one source of unit status.

**Validation signal**

| ID | Signal | Given | When | Then | If not |
|---|---|---|---|---|---|
| B17.V1 | Problem is real | The problems reported during the handover period (see Backlog 15) | We count those the product team could not fix without Rise8, and why (see case B17.4) | Some needed Rise8 | Shorten the handover period, and rescore the story |
| B17.V2 | Output works | The triage guide, the escalation list, and every kind of problem reported | At handoff, we compare them | Every kind of problem has an entry in the triage guide, and everything the product team cannot fix has a named owner | Add the missing entries and owners before the handover period ends |
| B17.V3 | Outcome reached | Each problem's reported and fixed times (see Backlog 15), and reporters' count of reports sent by phone or email because the product went wrong, before handoff | After handoff, over the sample period, we measure both again | The time from reported to fixed stays within the target the product owner sets, and reports by phone or email do not rise | Extend the handover period for the kinds of problem that miss the target |
| B17.V4 | A35 | The fixes recorded during the handover period (see case B17.4) | At the end of the handover period, we check each kind of problem | The product team fixed every kind on its own at least once. Close A35 as confirmed | Close A35 as disproved, and extend the handover period or name an owner for the kinds they cannot fix |
| B17.V5 | A36 | Every part of the product built with code | Before handoff, we ask each part's named owner to agree to fix it | Every part has an owner who agrees. Close A36 as confirmed | Close A36 as disproved, and take each part with no owner to the product owner, to rebuild with low-code tools or keep Rise8 on |
| B17.V6 | A29 | The product team, during the handover period | They make one change in each part of the product the map shows, alone, with Warp Core's low-code tools and their own permissions | Every change is made without code or help. Close A29 as confirmed | Close A29 as disproved, and add the missing permissions to their access or name an owner in the escalation list |
| B17.V7 | A33 | A publishing fault staged during the handover period | The product team fixes it from the notification's steps, with Warp Core's own tools | They fix it without code or Rise8. Close A33 as confirmed | Close A33 as disproved, and name who fixes publishing faults in the escalation list |
| B17.V8 | A30 | The product team's markings, and every reportable's classification | Before handoff, we compare them | Someone on the team holds the markings for every classification. Close A30 as confirmed | Close A30 as disproved, and name who keeps restricted reportables up to date in the escalation list |

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B17.1 | Success | After handoff, a reporter reports "System 4 is missing" | The product team follows the triage guide from the notification | They add System 4 in the Backlog 14 form and mark the problem fixed, without Rise8. The reporter sees it fixed |
| B17.2 | Failure | A reported problem is a permission the shared identity service refuses | The product team looks it up in the triage guide | The guide names the identity service's owners to pass it to, and the problem stays open until they fix it |
| B17.3 | Failure | The quickest fix for a problem would change a submitted version or a field of the published dataset | The product team checks the triage guide | The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field |
| B17.4 | In progress | During the handover period, a reporter reports a problem | Rise8 and the product team fix it together | The fix is recorded with whether the product team could have made it alone, and the triage guide gains an entry if it had none |
| B17.5 | Reverted | The product team's fix breaks Unit A's page | They undo it from the change history in Warp Core | Unit A's page is as it was before the fix, and the problem shows as open again |
| B17.6 | Empty | A problem of a kind the triage guide has no entry for | The product team looks it up | The guide names who to pass unknown problems to, and the team adds an entry once it is fixed |
