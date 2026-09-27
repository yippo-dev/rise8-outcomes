# Backlog

Stories we may build later. None of them is planned yet. Terms are defined in the [spec.md](spec.md) glossary. Stories are grouped under the same themes as spec.md, and keep their numbers wherever they sit. To plan one, move it into spec.md under its theme as the next numbered story.

## Priority

Score = (Value × Confidence) ÷ Complexity. Value (1–5) is reach and impact together, Confidence (50%, 80% or 100%) is how sure we are of the other two numbers, and Complexity (1–5) is how hard or risky the story is to build. Highest score first. Every backlog problem is still unconfirmed with users, so every confidence is 50% until its *Problem is real* signal is checked.

| Story | Value | Confidence | Complexity | Score | Notes |
|---|---|---|---|---|---|
| Backlog 8 — See how long a draft has been waiting | 3 | 50% | 1 | 1.50 | • *Value:* every reporter, on every draft, during the incidents where the strictest timing standard of about 5 minutes bites. Addresses A10. • *Confidence:* problem unconfirmed, and its worth depends on the reporter choosing the waiting period (see A10). • *Complexity:* one elapsed time per draft from the product's clock, with no new data. |
| Backlog 9 — Show me how to fix a wrong status change on a draft | 2 | 50% | 1 | 1.00 | • *Value:* only reporters who get a status change wrong, before submitting. Mistakes still get fixed without it, only more slowly. • *Confidence:* problem unconfirmed. • *Complexity:* guidance and a warning on top of the dismiss and record actions that Stories 7 and 10 already give. |
| Backlog 12 — Say why I invalidated a report | 2 | 50% | 1 | 1.00 | • *Value:* only reporters who invalidate a report, which should be rare, and the calls it saves them. Addresses A25. • *Confidence:* problem unconfirmed. • *Complexity:* one required field on the invalid version that Story 11 already saves and publishes. |
| Backlog 6 — See when each report was published | 3 | 50% | 2 | 0.75 | • *Value:* watch officers, only during after-action reviews, but it also shows whether publishing takes a large part of the timing standard, on SECRET at least. Addresses A3. • *Confidence:* problem unconfirmed. • *Complexity:* one more time in the history, read from the published dataset the same way as in Backlog 3. |
| Backlog 5 — Get my report published even when publishing fails | 5 | 50% | 5 | 0.50 | • *Value:* every report to every subscriber. A silent failure means the command never sees the change. Addresses A14. • *Confidence:* we don't know how often publishing fails, or whether Warp Core Secret lets us detect and retry it (see A14). • *Complexity:* retry, notification, and exactly-once publishing in submission order, all on a platform whose failure behaviour we don't know. |
| Backlog 3 — Know my report was published | 3 | 50% | 3 | 0.50 | • *Value:* every reporter after every submission, and fewer duplicate reports for subscribers. Addresses A14. • *Confidence:* problem unconfirmed, and rests on A14 like Backlog 5. • *Complexity:* reads publish state back from the published dataset, and its "Not published yet" state needs the retry from Backlog 5. |
| Backlog 10 — Link a status change to the change that caused it | 3 | 50% | 3 | 0.50 | • *Value:* every incident where one change causes another, which subscribers then see as one incident. Addresses A11 and A24. • *Confidence:* we don't know how often changes are connected, or whether SYSCAP reportables belong to OPSCAP ones (see A24). • *Complexity:* a link between status changes, published with each report, on a model of reportables that changes if A24 is false. |
| Backlog 13 — Keep reporting when permissions can't be checked | 3 | 50% | 4 | 0.38 | • *Value:* every reporter, but only during an identity service outage, when the alternative is phone or email. Addresses A9. • *Confidence:* we don't know how often the shared identity service is unreachable, or whether its owners accept a last-confirmed permission. • *Complexity:* keeping permissions safely, recording which changes used them, and agreement from the identity service's owners. |
| Backlog 7 — Export a unit's history | 2 | 50% | 3 | 0.33 | • *Value:* watch officers, only during after-action reviews, saving copying time rather than enabling something new. • *Confidence:* problem unconfirmed. • *Complexity:* file generation, progress for large exports, and clearance filtering (see Story 9). |
| Backlog 11 — Get a draft from a system's own status | 3 | 50% | 5 | 0.30 | • *Value:* reporters on systems that report their own status, on every change. Addresses A12. • *Confidence:* we don't know which systems report their own status, or whether the product can receive it (see A12). • *Complexity:* an integration for each system, on data and interfaces we haven't seen. |

---

# Reporting a status change

Fewer changes typed by hand, related changes linked, help while a draft waits, confidence that a submitted report reached the published dataset, and a reason for each invalidation.

---

## Backlog 11 — Get a draft from a system's own status

**As a** unit reporter, **I want** a status change that a system reports about itself to arrive as a draft, **so that** I confirm it instead of typing it in.

**Problem**
Some systems may already report their own status. If they do, the reporter types into the product a change it could have received, which uses time against the timing standard and lets mistakes in. We don't know which systems report their own status, or whether the product can receive it (see A12).

**Output**
- For a system that reports its own status, the product receives each status change and records it, with its reportable, status and time of incident, which drafts a report (see Story 7).
- The reporter fills in the report fields and submits or dismisses the draft like any other. Nothing is published until the reporter submits.

**User outcome**
The reporter confirms the status changes that systems report, instead of typing them in.

**Impact**
Status changes reach the command sooner, with fewer mistakes.

**Validation signal**
- *Problem is real:* find out from the product owner which systems report their own status, and time how long reporters take to record a change by hand.
- *Output works:* every status change a connected system reports becomes one draft with the same reportable, status and time of incident.
- *Outcome reached:* the time from incident to submission falls for connected systems.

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
- *Problem is real:* count the reports whose status reason refers to another reportable's change, and ask reporters how they tell subscribers that changes are connected.
- *Output works:* every link in the published dataset points to a submitted status change of the same unit.
- *Outcome reached:* calls and status reasons that explain a connection between reports fall.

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

**User outcome**
The reporter fixes a wrong status change on a draft themselves, first time, instead of asking someone how.

**Impact**
Wrong status changes are fixed before they are submitted, so fewer mistakes reach subscribers.

**Validation signal**
- *Problem is real:* count how often reporters ask for help, or submit a draft they know is wrong, because they could not change its status change.
- *Output works:* every attempt to change a locked field shows the guidance.
- *Outcome reached:* reporters dismiss and re-record wrong drafts without help.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B9.1 | Success | A draft for a status change of System 1 to NMC | The reporter tries to change its reportable, status or time of incident (one case each) | The draft says to dismiss it and record a new status change, and offers both |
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
- *Problem is real:* ask reporters how they track the time since an incident today, and how often they misjudge it.
- *Output works:* the elapsed time on every draft matches the time since its time of incident.
- *Outcome reached:* fewer reports miss the timing standard.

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
- *Problem is real:* count how often reporters call a command or re-submit to check that a report went through, over a sample period.
- *Output works:* every submitted report shows the state that matches the published dataset.
- *Outcome reached:* confirmation calls and duplicate submissions fall after launch.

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
A submitted report is saved in the private dataset and then published to the published dataset. If publishing fails, the reporter has no way to know it or fix it, so the command may never see the change. We don't know how publishing fails today, or whether the platform lets us detect and retry a failure (see A14).

**Output**
- If a submitted report cannot be published, the product keeps retrying on the reporter's behalf. The report stays in the private dataset and is never lost.
- If retrying keeps failing, the product team is notified with the report and the failure, so they can fix it and get the report to subscribers as soon as possible.
- Reports for the same reportable are published in the order they were submitted, so a retried report never replaces a later one.

**User outcome**
The reporter submits once and returns to the incident, even when publishing fails. They don't re-submit or fall back to email, chat or phone.

**Impact**
A publishing fault doesn't stop a status change reaching the command, and it is fixed sooner.

**Validation signal**
- *Problem is real:* find out from the platform owners how and how often publishing to a Warp Core Secret dataset fails.
- *Output works:* every submitted report reaches the published dataset exactly once, or the product team is notified.
- *Outcome reached:* no report is re-submitted or sent through a side channel because publishing failed.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B5.1 | Success | Publishing Unit A's report fails once | The product retries | The report appears in the published dataset exactly once. The reporter does nothing |
| B5.2 | Failure | Publishing Unit A's report keeps failing | Retrying does not succeed | The product team is notified with the report and the failure. The report stays in the private dataset |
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
- *Problem is real:* count the calls and messages units get asking about a report they took back.
- *Output works:* every invalid version in the published dataset has a reason.
- *Outcome reached:* calls about invalidated reports fall.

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
- *Problem is real:* ask the owners of the shared identity service how often and for how long it is unreachable.
- *Output works:* every change made during an outage was made by a user whose permission was confirmed within the set time, and is recorded as made without a live check.
- *Outcome reached:* no report goes by phone or email because permissions could not be checked.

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
- *Problem is real:* ask watch officers whether their after-action reviews need the time a report became visible, and how they find it today.
- *Output works:* every published report in the history shows a publish time that matches the published dataset.
- *Outcome reached:* after-action reviews cite publish times from the history.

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
- *Problem is real:* time how long it takes to copy one event's reports into an after-action review today.
- *Output works:* every export holds exactly the reports in its range, with none missing or altered.
- *Outcome reached:* after-action reviews use exported histories instead of hand-copied ones.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B7.1 | Success | Unit A has reports inside and outside a chosen date range | The watch officer exports that range | The file holds exactly the reports in the range |
| B7.2 | Failure | The export cannot be generated | The watch officer asks for it | They are told it failed and can try again. No partial file is offered |
| B7.3 | In progress | A large export is being generated | The watch officer waits | Progress is shown, and the file is offered when it is ready |
| B7.4 | Empty | Unit A has no reports in the chosen date range | The watch officer exports that range | They are told there are no reports in the range, and no empty file is offered |
