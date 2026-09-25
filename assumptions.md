# Assumptions

What the spec takes as true without proof. The stories in [spec.md](spec.md) are built on them, and each one needs confirming with users, the product owner or the platform owners. Terms are defined in the spec.md glossary.

- **Assumption.** Something taken for granted or accepted as true without formal proof.
- **Risk.** A future uncertain event that, if it occurs, will have a negative impact if the assumption is wrong.
- **Severity (1–3).** The degree or magnitude of impact if the risk actually occurs.
- **Uncertainty (1–3).** The level of uncertainty or distrust we have in our data, assumptions or estimates.
- **Priority.** Severity × Uncertainty.
- **Date closed.** When the assumption was confirmed, disproved or withdrawn. Blank while it is open.
- **Disposition.** How it closed: *Confirmed*, *Disproved* or *Withdrawn*, then who settled it and where the answer now lives in the spec. Blank while it is open.

Open assumptions are grouped by theme, in one table per theme, each sorted by priority, highest first. Ties go to the higher severity, then the older date. Closed assumptions are in the last table, most recently closed first.

## Reportables and status changes

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A2 | 2026-09-25 | The set of status levels each reportable allows is unclassified and can be kept in the product's own configuration. | The sets are owned or classified elsewhere, so the form offers the wrong levels and the configuration has to be rebuilt. | 2 | 3 | 6 |  |  |
| A12 | 2026-09-25 | The unit reporter records each status change by hand. | Status changes come from the systems themselves, so manual entry duplicates data the product could receive automatically. | 2 | 2 | 4 |  |  |
| A23 | 2026-09-25 | A status change cannot be recorded until the reporter has chosen both a status and a time of incident. | The time of incident has a default or can be left blank, so status changes are recorded with the wrong time. | 2 | 2 | 4 |  |  |
| A24 | 2026-09-25 | A unit may have any number of OPSCAP and SYSCAP reportables, including none of either. | Every unit has exactly one OPSCAP reportable, or each SYSCAP reportable belongs to an OPSCAP one, and the product models units the wrong way. | 2 | 2 | 4 |  |  |

## Drafts and report fields

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A10 | 2026-09-25 | The reporter decides how long each waiting period lasts. The product enforces none and never submits a draft on its own. | The waiting period is a rule for each reportable that the product should apply, or reporters wait too long and miss the timing standard. | 2 | 3 | 6 |  |  |
| A11 | 2026-09-25 | Each status change drafts its own report, holding just that change. | Units need to report several changes together, such as an OPSCAP reportable dropping because of a SYSCAP one, and separate reports split one incident into several reports. | 2 | 3 | 6 |  |  |
| A20 | 2026-09-25 | A dismissed draft is never submitted, so it does not need to be kept or shown to anyone. | Because everything must stay visible, including mistakes, dismissed drafts must also be kept and shown, and dismissing a draft becomes a way to hide one. | 2 | 2 | 4 |  |  |
| A22 | 2026-09-25 | Optional report fields have no rules of their own. Any of them may be left empty at any status. | Some optional fields become required at certain statuses or for certain reportables, and reports go out without them. | 2 | 2 | 4 |  |  |
| A13 | 2026-09-25 | The required report fields are filled in on the draft, and are needed only to submit, not to record the status change. | The governing instruction needs them at the moment of change, so drafts without them are not acceptable. | 1 | 2 | 2 |  |  |
| A28 | 2026-09-25 | At FMC the ETRO is optional: it is offered, and may be left empty. | An ETRO at FMC means nothing, so it should not be offered, or a stray one is read by subscribers as a pending outage. | 1 | 2 | 2 |  |  |

## Corrections, invalidation and versions

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A25 | 2026-09-25 | Invalidating a report needs no reason from the reporter. | Subscribers cannot tell why a report was invalidated, or whether a replacement is coming, and keep calling the unit to ask. | 2 | 2 | 4 |  |  |
| A26 | 2026-09-25 | An invalidated report cannot be corrected or restored. A reporter who invalidates one by mistake records and submits a new status change. | Reporters invalidate the wrong report by mistake often enough that they need to undo it, and re-reporting loses time against the timing standard. | 2 | 2 | 4 |  |  |
| A27 | 2026-09-25 | A report's submission time is that of its first version, so a correction does not move the report in the history or change which report wins a tie for current status. | Subscribers expect a corrected report to show as the newest, and miss corrections to older reports. | 2 | 2 | 4 |  |  |

## Publishing and subscribers

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A3 | 2026-09-25 | The product takes only a small part of the timing standard, from submission to the command with tactical control seeing the report, including the trip across the diode. | Publishing through Warp Core Secret and the diode takes long enough that units miss the strictest timing standard of about 5 minutes. | 3 | 3 | 9 |  |  |
| A14 | 2026-09-25 | The product can tell when publishing a report from the private dataset to the published dataset fails, retry it, and notify the product team. | Warp Core Secret gives no way to detect or retry a failed publish, so a report sits unpublished, nobody knows, and the command never sees the change. | 3 | 3 | 9 |  |  |
| A19 | 2026-09-25 | Publishing a report to the published dataset counts as reporting it to the command with tactical control, for the timing standard. | The command must receive it some other way to meet the timing standard, so reporters still have to phone or email it and Story 1 does not remove the side channel. | 3 | 3 | 9 |  |  |
| A21 | 2026-09-25 | The product works out each reportable's current status and publishes it with the reports, so subscribers don't apply the rule themselves. | Subscribers work out the current status their own way, such as by latest submission time only, and show a different status from the unit's. | 3 | 3 | 9 |  |  |
| A4 | 2026-09-25 | Commands such as CSpOC and NSDC, and HQ, are the main subscribers, and the published dataset holds what their own products need. The full list of subscribers is still being gathered. | Subscribers' products need fields, formats or timing the published dataset does not give, so they cannot use it and go back to asking units directly. | 3 | 2 | 6 |  |  |

## Permissions and classification

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A17 | 2026-09-25 | The product can find out which classifications each user may see, and can hide reportables from users on its own pages and in the published dataset, for example through Warp Core markings. | Neither the shared identity service nor Warp Core Secret tells us what a user may see, so restricted reportables are exposed or cannot be put in the product at all. | 3 | 3 | 9 |  |  |
| A7 | 2026-09-25 | The shared identity service grants one unit permission per unit, covering every change: recording status changes, changing, dismissing and submitting drafts, and correcting and invalidating published reports. | The service has a separate permission for each action, and a user permitted only to record status changes can also publish a unit's status. | 3 | 2 | 6 |  |  |
| A9 | 2026-09-25 | Refusing every change while the shared identity service is unreachable is acceptable (Story 6, case 6.5). | An identity service outage during an incident stops units reporting within the timing standard. | 3 | 2 | 6 |  |  |
| A18 | 2026-09-25 | A report's classification can be no lower than its reportable's classification. | The rule is different, so the product either blocks correct reports or lets a report expose a restricted reportable. | 3 | 2 | 6 |  |  |

## Closed

| ID | Date opened | Assumption | Risk | Severity | Uncertainty | Priority | Date closed | Disposition |
|---|---|---|---|---|---|---|---|---|
| A15 | 2026-09-25 | Every report needs every required report field, whatever its status, including an ETRO for a report at FMC. | Some fields mean nothing at some statuses, such as an ETRO at FMC, so reporters fill them with filler and subscribers stop trusting them. | 2 | 2 | 4 | 2026-09-25 | Disproved by the product owner: the ETRO is required only when the status is not FMC. Every other required report field is needed at every status. Answer moved to the glossary (report fields) and Story 1. See A28 for the ETRO at FMC. |
| A16 | 2026-09-25 | A correction changes only the report fields. A wrong reportable, status or time of incident is fixed by recording a new status change. | Reporters need to correct the status change itself, for example a wrong time of incident, and the history keeps showing the wrong one. | 2 | 3 | 6 | 2026-09-25 | Confirmed by the product owner: everything but the status change can be corrected. A wrong reportable, status or time of incident needs a new status change with the same time of incident, so mistakes stay visible. Answer moved to the glossary (correction, current status) and Story 8. Amended 2026-09-25: a new status change alone leaves a wrong reportable or a later time of incident current, so the wrong report is invalidated first (glossary: invalidation; Story 11). |
| A5 | 2026-09-25 | Subscribers view the published dataset on the product's own board (Stories 2 and 3), on both SECRET and TOP SECRET. | Subscribers use their own Foundry tools instead, so we build a board nobody uses, and nothing exists to view status on TOP SECRET. | 3 | 3 | 9 | 2026-09-25 | Disproved by the product owner: subscribers' own development teams build dashboards and products on the published dataset. Stories 2 and 3 removed. See "What subscribers build" in spec.md. |
| A6 | 2026-09-25 | A subscription belongs to one watch officer and covers a whole unit. | Watch floors share one view and lose their subscriptions at shift change, or subscribers need to follow single reportables. | 2 | 2 | 4 | 2026-09-25 | Withdrawn: subscriptions belong to subscribers' own products, not to this product. |
| A1 | 2026-09-25 | Standby needs no reason or ETRO. | Reporters cannot explain a move to Standby, and subscribers cannot tell why a reportable is on Standby or when it will return. | 2 | 3 | 6 | 2026-09-25 | Disproved by the product owner: every report needs every required report field, including a status reason and an ETRO, whatever its status. Answer moved to the glossary (status report, report fields). Amended 2026-09-25: the ETRO is required only when the status is not FMC (see A15). |
| A8 | 2026-09-25 | Clearing an alert needs no unit permission. Any watch officer following the unit may clear it, and it clears only for their own watch floor. | Clearing needs unit permission that command watch officers don't have, so nobody at a command can clear an alert. Or clearing is shared, and one command hides a degradation from another. | 3 | 3 | 9 | 2026-09-25 | Withdrawn by the product owner: the product has no alerts. Alerts moved to backlog.md as Backlog 4, which was later deleted because alerts are subscribers' to build (see "What subscribers build" in spec.md). |
