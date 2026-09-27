# Backlog

Stories we may build later. None of them is planned yet. Terms are defined in the [spec.md](spec.md) glossary. Stories are grouped under the same themes as spec.md, and keep their numbers wherever they sit. To plan one, move it into spec.md under its theme as the next numbered story.

## Priority

Score = (Value × Confidence) ÷ Complexity. Value (1–5) is reach and impact together, Confidence (50%, 80% or 100%) is how sure we are of the other two numbers, and Complexity (1–5) is how hard or risky the story is to build. Highest score first. Every backlog problem is still unconfirmed with users, so every confidence is 50% until its *Problem is real* signal is checked.

| Story | Value | Confidence | Complexity | Score |
|---|---|---|---|---|
| Backlog 8 — See how long a draft has been waiting | 3 | 50% | 1 | 1.50 |
| Backlog 9 — Show me how to fix a wrong status change on a draft | 2 | 50% | 1 | 1.00 |
| Backlog 5 — Get my report published even when publishing fails | 5 | 50% | 5 | 0.50 |
| Backlog 3 — Know my report was published | 3 | 50% | 3 | 0.50 |
| Backlog 6 — See when each report was published | 2 | 50% | 2 | 0.50 |
| Backlog 7 — Export a unit's history | 2 | 50% | 3 | 0.33 |

### Backlog 8 — See how long a draft has been waiting

- *Value:* every reporter, on every draft, during the incidents where the strictest timing standard of about 5 minutes bites.
- *Confidence:* problem unconfirmed, and its worth depends on the reporter choosing the waiting period (see A10).
- *Complexity:* one elapsed time per draft from the product's clock, with no new data.

### Backlog 9 — Show me how to fix a wrong status change on a draft

- *Value:* only reporters who get a status change wrong, before submitting. Mistakes still get fixed without it, only more slowly.
- *Confidence:* problem unconfirmed.
- *Complexity:* guidance and a warning on top of the dismiss and record actions that Stories 7 and 10 already give.

### Backlog 5 — Get my report published even when publishing fails

- *Value:* every report to every subscriber. A silent failure means the command never sees the change.
- *Confidence:* we don't know how often publishing fails, or whether Warp Core Secret lets us detect and retry it (see A14).
- *Complexity:* retry, notification, and exactly-once publishing in submission order, all on a platform whose failure behaviour we don't know.

### Backlog 3 — Know my report was published

- *Value:* every reporter after every submission, and fewer duplicate reports for subscribers.
- *Confidence:* problem unconfirmed, and rests on A14 like Backlog 5.
- *Complexity:* reads publish state back from the published dataset, and its "Not published yet" state needs the retry from Backlog 5.

### Backlog 6 — See when each report was published

- *Value:* watch officers, only during after-action reviews.
- *Confidence:* problem unconfirmed.
- *Complexity:* one more time in the history, read from the published dataset the same way as in Backlog 3.

### Backlog 7 — Export a unit's history

- *Value:* watch officers, only during after-action reviews, saving copying time rather than enabling something new.
- *Confidence:* problem unconfirmed.
- *Complexity:* file generation, progress for large exports, and clearance filtering (see Story 9 and A17).

---

# Reporting a status change

Help while a draft waits, and confidence that a submitted report reached the published dataset.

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
