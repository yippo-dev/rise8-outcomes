# Backlog

Stories we may build later. None of them is planned yet. Terms are defined in the [spec.md](spec.md) glossary. To plan one, move it into spec.md as the next numbered story.

---

## Backlog 1 — Know my report was seen

**As a** unit reporter, **I want** to see that a subscriber has acknowledged my report, **so that** I don't have to call to confirm that a command saw a change.

**Problem**
Today nobody acknowledges a status report. After a serious change, the reporter cannot tell whether anyone at a command has seen it, and may call to check. We believe this, but haven't confirmed it with users.

**Output**
- A watch officer acknowledges a report with one action.
- The reporter sees each acknowledgement on the report, with the subscriber, the officer's name and the time.
- The report notes that subscribers on the TOP SECRET network cannot acknowledge, because the diode carries nothing back down.

**User outcome**
The reporter checks the report instead of calling. They follow up only when an acknowledgement they expect doesn't arrive.

**Impact**
Fewer confirmation calls between units and commands, and a record of when each command knew about each change.

**Validation signal**
- *Problem is real:* log how often reporters call a command to confirm a status change over a sample period.
- *Output works:* every acknowledgement on SECRET shows on the report with who made it and when.
- *Outcome reached:* confirmation calls fall after launch.

**Test cases**

| ID | State | Given | When | Then |
|---|---|---|---|---|
| B1.1 | Success | CSpOC follows Unit A, and Unit A publishes a report | The CSpOC watch officer acknowledges it | The reporter sees "Acknowledged by CSpOC" with the officer's name and the time |
| B1.2 | In progress | CSpOC and NSDC follow Unit A, and only CSpOC has acknowledged | The reporter views the report | CSpOC shows as acknowledged. NSDC does not |
| B1.3 | Failure | A user whom the shared identity service does not permit to acknowledge Unit A's reports | They try to acknowledge | The action is refused and the report stays unacknowledged |
| B1.4 | Failure | A watch officer reads Unit A's report on the TOP SECRET network | They look for a way to acknowledge it | None is offered, and the reporter's view says that TOP SECRET subscribers cannot acknowledge |
| B1.5 | Empty | Nobody has acknowledged the report | The reporter views it | The report says it has no acknowledgements yet |

---

## Backlog 2 — Spot units that have gone quiet

**As a** watch officer, **I want** anything that hasn't been reported within its reporting interval flagged as overdue, **so that** I never mistake old status for current status.

**Problem**
A missing report looks the same as a unit that has nothing to report. The watch officer may be briefing a status that is hours or days old without knowing.

**Output**
- A reporting interval for each reportable: the longest it may go without a report. The product has none today. The real values would be classified, so they would stay out of this repo and tests would use placeholders.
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
| B2.1 | Success | Every reportable of Unit A was reported within its interval | The board is viewed | Nothing of Unit A's is marked Overdue |
| B2.2 | Failure | System 1 and System 2 of Unit A have different intervals. System 1's last report is older than its interval, and System 2's is not | The board is viewed | System 1 is marked Overdue with the time of its last report. System 2 is not |
| B2.3 | In progress | A reportable of Unit A is close to its due time | The reporter signs in | The reporter sees a reminder naming the reportable and the time its report is due |
| B2.4 | Success | Unit A's System 1 is Overdue | Unit A submits a report | The Overdue mark clears |
| B2.5 | Empty | A reportable has no reporting interval set | The board is viewed | It is never marked Overdue |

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
| B3.2 | Failure | Warp Core Secret cannot be reached | The reporter submits | The report shows "Not published yet" and that it is being retried |
| B3.3 | In progress | The reporter has submitted, and Warp Core Secret has not yet confirmed it | The reporter views the report | It shows "Publishing" until the dataset confirms it, then "Published" with the time |
| B3.4 | Empty | Unit A has not submitted any reports | The reporter opens its reports | The page says there are no submitted reports |
