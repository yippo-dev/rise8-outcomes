# Assumptions

What the spec takes as true without proof. The stories in [spec.md](spec.md) are built on them, and each one needs confirming with users, the product owner or the platform owners. Terms are defined in the spec.md glossary.

- **Assumption.** Something taken for granted or accepted as true without formal proof.
- **Risk.** A future uncertain event that, if it occurs, will have a negative impact if the assumption is wrong.
- **Severity (1–3).** The degree or magnitude of impact if the risk actually occurs.
- **Uncertainty (1–3).** The level of uncertainty or distrust we have in our data, assumptions or estimates.
- **Priority.** Severity × Uncertainty.
- **Date closed.** When the assumption was confirmed, disproved or withdrawn. Blank while it is open.
- **Disposition.** How it closed: *Confirmed*, *Disproved* or *Withdrawn*, then who settled it and where the answer now lives in the spec. Blank while it is open.

Open rows come first, sorted by priority, highest first. Ties go to the higher severity, then the older date. Closed rows follow, most recently closed first.

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A3 | 2026-09-25 | The product takes only a small part of the change-reporting time, from submission to a subscriber seeing the report, including the trip across the diode. | Publishing through Warp Core Secret and the diode takes long enough that units miss the strictest change-reporting time of about 5 minutes. | 3 | 3 | 9 |  |  |
| A5 | 2026-09-25 | Subscribers view the published dataset on the product's own board (Stories 2 and 3), on both SECRET and TOP SECRET. | Subscribers use their own Foundry tools instead, so we build a board nobody uses, and nothing exists to view status on TOP SECRET. | 3 | 3 | 9 |  |  |
| A14 | 2026-09-25 | The product can tell when publishing a report from the private dataset to the published dataset fails, retry it, and notify the product team. | Warp Core Secret gives no way to detect or retry a failed publish, so a report sits unpublished, nobody knows, and the command never sees the change. | 3 | 3 | 9 |  |  |
| A7 | 2026-09-25 | The shared identity service grants one unit permission per unit, covering every change: recording status changes, changing, dismissing and submitting drafts, and submitting corrections. | The service has a separate permission for each action, and a user permitted only to record status changes can also publish a unit's status. | 3 | 2 | 6 |  |  |
| A9 | 2026-09-25 | Refusing every change while the shared identity service is unreachable is acceptable (Story 6, case 6.5). | An identity service outage during an incident stops units reporting within the change-reporting time. | 3 | 2 | 6 |  |  |
| A1 | 2026-09-25 | Standby needs no reason or ETRO. | Reporters cannot explain a move to Standby, and subscribers cannot tell why a reportable is on Standby or when it will return. | 2 | 3 | 6 |  |  |
| A2 | 2026-09-25 | The set of status levels each reportable allows is unclassified and can be kept in the product's own configuration. | The sets are owned or classified elsewhere, so the form offers the wrong levels and the configuration has to be rebuilt. | 2 | 3 | 6 |  |  |
| A10 | 2026-09-25 | The reporter decides how long each waiting period lasts. The product enforces none and never submits a draft on its own. | The waiting period is a rule for each reportable that the product should apply, or reporters wait too long and miss the change-reporting time. | 2 | 3 | 6 |  |  |
| A11 | 2026-09-25 | Each status change drafts its own report, holding just that change. | Units need to report several changes together, such as an OPSCAP drop and the system that caused it, and separate reports split one incident into several reports. | 2 | 3 | 6 |  |  |
| A4 | 2026-09-25 | Commands such as CSpOC and NSDC, and HQ, are the main subscribers, and the watch officer stories meet their needs. The full list of subscribers is still being gathered. | Subscribers we don't know about yet need something different, and the stories miss them. | 2 | 2 | 4 |  |  |
| A6 | 2026-09-25 | A subscription belongs to one watch officer and covers a whole unit. | Watch floors share one view and lose their subscriptions at shift change, or subscribers need to follow single reportables. | 2 | 2 | 4 |  |  |
| A12 | 2026-09-25 | The unit reporter records each status change by hand. | Status changes come from the systems themselves, so manual entry duplicates data the product could receive automatically. | 2 | 2 | 4 |  |  |
| A13 | 2026-09-25 | The reason and ETRO are added on the draft, and are needed only to submit, not to record the status change. | The governing instruction needs them at the moment of change, so drafts without them are not acceptable. | 1 | 2 | 2 |  |  |
| A8 | 2026-09-25 | Clearing an alert needs no unit permission. Any watch officer following the unit may clear it, and it clears only for their own watch floor. | Clearing needs unit permission that command watch officers don't have, so nobody at a command can clear an alert. Or clearing is shared, and one command hides a degradation from another. | 3 | 3 | 9 | 2026-09-25 | Withdrawn by the product owner: the product has no alerts. Alerts moved to backlog.md as Backlog 4. Reopen if Backlog 4 is planned. |
