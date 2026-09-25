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
| B1.3 | Failure | A user without acknowledge rights | They try to acknowledge | The action is refused and the report stays unacknowledged |
| B1.4 | Failure | A watch officer reads Unit A's report on the TOP SECRET network | They look for a way to acknowledge it | None is offered, and the reporter's view says that TOP SECRET subscribers cannot acknowledge |
| B1.5 | Empty | Nobody has acknowledged the report | The reporter views it | The report says it has no acknowledgements yet |
