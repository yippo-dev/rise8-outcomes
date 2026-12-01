# Invalid reports: states and user flows

Draft, 4 November 2026. For the product team and subscribers' development teams. invalid-reports-states-and-flows.html beside it shows the same flows step by step.

A reporter invalidates a published report whose reportable, status or time of incident was wrong. The product publishes a last version of the report, marked *invalid*, which becomes the report's latest version. Commands read a new published output, *current reports*: each report's latest version, and only if it is valid. So a command never sees an invalidated report as current and needs no filter of its own. The full record, mistakes included, stays in the published reports.

This draft follows spec.md's glossary (*Status report*, *Draft*, *Version*, *Invalidation*, *Reported status*, *Working status*, *Published dataset*), Epic 7, *Hold a status change until it's confirmed*, Epic 28, *Report an incident's status changes together*, and Epic 11, *Invalidate a report whose status change was wrong*, with its Item 103. The current reports output is new and not yet in the spec (see *Spec changes this needs*). It uses placeholder statuses and reportables only.

---

## Three published outputs

| Output | Holds | Who reads it | Today |
| --- | --- | --- | --- |
| Published reportables | Each reportable with its reported status, leaving invalid reports out | Anyone who wants a status | Exists |
| Published reports | Every version of every report, mistakes included. Each report's latest version is marked *latest*, and an invalidation's version *invalid* | Anyone auditing what was reported and when | Exists. The *invalid* field is new |
| Current reports | Each report's latest version, only if it is not invalid | Commands, for report data | New |

Nothing is hidden or deleted. The current reports are a view of the published reports with the same fields, so a command gets a clean picture without the record losing anything. Each command decides which it reads: everything, or only the active reports. An invalidated report leaves the current reports as soon as its invalid version is published.

---

## The three statuses

- **Working status**, the *current* status. It comes from the latest status change recorded, whether its report is a draft or published. The unit page shows it as *Status*. It is never published.
- **Reported status**, the *last reported* status. It comes from the latest valid published report. The unit page shows it as *Reported Status*, and the published reportables carry it.
- **What a command sees.** For each reportable, the report in the current reports with the latest time of incident. On a tie, the status change recorded later wins, as in the product (Epic 8's case 8.10, *the status change recorded later gives the reported status*). It always matches the reported status.

---

## Report states

```mermaid
stateDiagram-v2
    [*] --> Draft: Record a status change
    [*] --> Valid: Quick report (record and submit in one go)
    Draft --> Dismissed: Dismiss, with or without a revert
    Draft --> Valid: Submit (version 1)
    Valid --> Valid: Correct the report fields (version n+1)
    Valid --> Confirming: Choose to invalidate
    Confirming --> Valid: Cancel
    Confirming --> Invalid: Confirm, alone or with a replacement (last version, marked invalid)
    Dismissed --> [*]
    Invalid --> [*]
```

- **Draft** and **Dismissed** live only in the private dataset. Commands never see them.
- **Confirming** exists only on screen and saves nothing.
- **Valid** reports are in the published reports and the current reports. **Invalid** reports are in the published reports only.
- **Dismissed** and **Invalid** are final. An invalid report can't be corrected, invalidated again or restored.

---

## State transitions

Every transition is made by a user with unit permission for the unit, and the product checks that permission on the change itself.

| From | Event | To | Published reports | Current reports | Working status | Reported status |
| --- | --- | --- | --- | --- | --- | --- |
| (none) | Record a status change | Draft | Nothing | Unchanged | Takes the new status | Unchanged |
| (none) | Quick report | Valid | Version 1, latest | Report added | Takes the new status | Takes the new status |
| Draft | Submit | Valid | Version 1, latest | Report added | Unchanged | Takes the new status |
| Draft | Dismiss with a revert | Dismissed | Nothing | Unchanged | Back to the latest status change left | Unchanged |
| Draft | Dismiss without a revert | Dismissed | Nothing | Unchanged | Stays at the draft's status | Unchanged |
| Valid | Correct the report fields | Valid | Version n+1, latest | Report's row replaced by the new version | Unchanged | Unchanged |
| Valid | Choose to invalidate | Confirming | Nothing | Unchanged | Unchanged | Unchanged |
| Confirming | Cancel | Valid | Nothing | Unchanged | Unchanged | Unchanged |
| Confirming | Confirm | Invalid | Last version, latest, marked invalid | Report removed | Back to the latest status change left | Back to the latest valid report left, or none |
| Confirming | Confirm with a replacement | Invalid, and the replacement Valid | Last version marked invalid, and the replacement's version 1, in one step | Report removed, replacement added | Takes the replacement's status | Takes the replacement's status |
| Invalid | Correct, invalidate again or restore | Refused | Nothing | Unchanged | Unchanged | Unchanged |

---

## The flows, in order

The five flows tell one story. A dismissed draft is harmless. A wrong submitted report leaves a gap when it is invalidated. A batch widens the gap. A quick report makes it stranger. Invalidating with a replacement closes it.

In every table, *L* is latest, *I* is invalid and *C* is in the current reports. "Command sees" is the winning report in the current reports, which always matches the reported status.

---

## Flow 1: dismiss, not a big deal

A draft is never published, so a false positive is dismissed before any command sees it, and there is nothing to invalidate.

Start: System 1 of Unit A has report R1 at FMC, 08:00.

| Step | Reporter does | Published reports after the step | Working status | Reported status | Command sees |
| --- | --- | --- | --- | --- | --- |
| 1 | Records System 1 at NMC, 09:00 | R1 v1 (L, C) | NMC | FMC | FMC (R1) |
| 2 | Finds it was a false positive, and dismisses the draft with a revert | R1 v1 (L, C) | FMC | FMC | FMC (R1) |

The published reports never changed, so commands never saw the mistake. Dismissing without a revert would leave the working status at NMC.

---

## Flow 2: submit, the problem

Once a wrong report is published, invalidating it on its own drops the reportable back to its earlier status until the corrected report arrives. Commands see a status that was never true.

Start: System 1 has report R1 at FMC, 08:00.

| Step | Reporter does | Published reports after the step | Working status | Reported status | Command sees |
| --- | --- | --- | --- | --- | --- |
| 1 | Records System 1 at NMC, 09:00 | R1 v1 (L, C) | NMC | FMC | FMC (R1) |
| 2 | Fills in the report fields and submits R2 | R1 v1 (L, C) · R2 v1 NMC 09:00 (L, C) | NMC | NMC | NMC (R2) |
| 3 | Learns System 1 was really PMC, and invalidates R2 on its own | R1 v1 (L, C) · R2 v1 · R2 v2 NMC 09:00 (L, I) | FMC | FMC | FMC (R1), but really PMC |
| 4 | Records System 1 at PMC with the same time, 09:00, and submits the corrected report R3 | R1 v1 (L, C) · R2 v1 · R2 v2 (L, I) · R3 v1 PMC 09:00 (L, C) | PMC | PMC | PMC (R3) |

At step 3, R2 v2 becomes R2's latest version, and it is invalid, so R2 leaves the current reports. Everything falls back to R1, not to R2 v1, because invalidating marks the whole of R2 as wrong. R2 v1 stays on the record.

**The gap.** Between steps 3 and 4, every command sees System 1 at FMC, although it is really PMC. The gap lasts as long as the reporter takes to submit the correction.

Step 4 is what reporters do today: the correction keeps the wrong report's time of incident. A wrong reportable works the same way, except the corrected report is for the other reportable (Epic 11's case 11.1, *a report against the wrong reportable*).

---

## Flow 3: batch submit, a bigger problem

A batch reports several reportables at once, but it is fixed one report at a time, because Epic 11 has no batch invalidation. When more than one report was wrong, each invalidation opens its own gap, and they stay open until every correction is in.

Start: Systems 1, 2 and 3 of Unit A have reports A1, A2 and A3, all FMC at 08:00. Each system's cell shows working status / what a command sees.

| Step | Reporter does | Published reports added | System 1 | System 2 | System 3 |
| --- | --- | --- | --- | --- | --- |
| 1 | Batch-records Systems 1, 2 and 3 at NMC, 11:00 | Nothing: drafts D1, D2, D3 | NMC / FMC | NMC / FMC | NMC / FMC |
| 2 | Dismisses D3 with a revert, because System 3 recovered | Nothing | NMC / FMC | NMC / FMC | FMC / FMC |
| 3 | Batch-submits D1 and D2 with one set of report fields | R1 v1 NMC 11:00 (L, C) · R2 v1 NMC 11:00 (L, C) | NMC / NMC (R1) | NMC / NMC (R2) | FMC / FMC (A3) |
| 4 | Learns both were really only PMC, and invalidates R1 | R1 v2 (L, I) | FMC / FMC (A1), really PMC | NMC / NMC (R2) | FMC / FMC (A3) |
| 5 | Invalidates R2 | R2 v2 (L, I) | FMC / FMC (A1), really PMC | FMC / FMC (A2), really PMC | FMC / FMC (A3) |
| 6 | Batch-records Systems 1 and 2 at PMC, 11:00, and submits the corrected reports R3 and R4 | R3 v1 PMC 11:00 (L, C) · R4 v1 PMC 11:00 (L, C) | PMC / PMC (R3) | PMC / PMC (R4) | FMC / FMC (A3) |

**Two gaps.** After step 5, commands see Systems 1 and 2 at FMC, so the whole incident looks over, although both are really PMC. The gaps close only once the last correction is in.

A batch quick report skips steps 1 and 2: Systems 1, 2 and 3 go straight to NMC, and a wrong one can only be invalidated.

---

## Flow 4: quick report, weirder yet

A quick report skips the draft, so there is no chance to dismiss it. When the time of incident itself is wrong, the correction can't reuse it, and today a reporter can't fix it at all.

Start: System 1 has report R1 at FMC, 08:00.

| Step | Reporter does | Published reports after the step | Working status | Reported status | Command sees |
| --- | --- | --- | --- | --- | --- |
| 1 | Records System 1 at NMC, 10:15, and submits in one go as R2 | R1 v1 (L, C) · R2 v1 NMC 10:15 (L, C), report state *submitted quick report* | NMC | NMC | NMC (R2) |
| 2 | Finds the time of incident should have been 09:40, and invalidates R2 | R1 v1 (L, C) · R2 v1 · R2 v2 NMC 10:15 (L, I) | FMC | FMC | FMC (R1), but really NMC |
| 3 | Quick-reports System 1 at NMC, 09:40, as R3 | R1 v1 (L, C) · R2 v1 · R2 v2 (L, I) · R3 v1 NMC 09:40 (L, C) | NMC | NMC | NMC since 09:40 (R3) |

Today, without invalidation, R2's later 10:15 would keep winning over any correction at 09:40. With it, R3 wins although its time is earlier, because R2 is out of the current reports (Epic 11's case 11.2, *the right report counts although its time of incident is earlier*). Between steps 2 and 3, the same gap opens as in Flow 2.

---

## Flow 5: invalidate with a replacement, closing the gap

The reporter invalidates the wrong report and submits the corrected one in a single step, so commands go straight from the wrong status to the right one. It works for every flow above: in Flow 3, each wrong report is replaced in its own step, so no gap opens. This is Item 128, *Invalidate a wrong report and submit its replacement in one step* (Epic 11's cases 11.12–11.16). Invalidating on its own stays, for a status change that never happened, because then the earlier status is the right one.

Start: System 1 has report R1 at FMC, 08:00, and report R2 at NMC, 09:00, which was wrong.

| Step | Reporter does | Published reports after the step | Working status | Reported status | Command sees |
| --- | --- | --- | --- | --- | --- |
| 1 | Chooses to invalidate R2 with a replacement, and fills in System 1 at PMC, 09:00, with its report fields | R1 v1 (L, C) · R2 v1 (L, C) | NMC | NMC | NMC (R2) |
| 1r | Or cancels | Unchanged | NMC | NMC | NMC (R2) |
| 2 | Confirms | R1 v1 (L, C) · R2 v1 · R2 v2 (L, I) · R3 v1 PMC 09:00 (L, C) | PMC | PMC | PMC (R3) |

Nothing is saved or published while the reporter fills in the replacement. On confirming, R2 v2 and R3 are published in the same step, or neither is, so no command ever sees System 1 at FMC. If the replacement is refused, for example because a required report field is empty, R2 stays valid.

---

## Rollout

1. **Before release.** Reporters can't invalidate. Commands read the published reports and see every report as valid.
2. **Release.** The *invalid* field and the current reports output go out together. The product team tells each subscriber's development team about both before release. The product owner names the subscribers.
3. **Commands choose what they see.** A command that wants only active reports points its product at the current reports instead of the published reports. The current reports have the same fields as the published reports, so the command repoints without remapping anything. A command that wants everything, mistakes included, stays on the published reports and sees an invalidated report tagged *latest* and *invalid*. Each command makes the change on its own schedule, because its development team controls its product. A command reading the published reportables is right from release with no change.

How the current reports are built is for the engineers to decide: a separate dataset, or another schema on the same one. Either way the user flow is the same.

---

## Spec changes this needs

- **Current reports.** Now Epic 49, *Read only the reports that still stand, without my command building a filter*, in backlog.md. Item 130 builds it, after Item 103. Item 129 asks subscribers' development teams which products need it, before launch. A82, *commands repoint without remapping*, holds the no-remapping assumption.
- **Published dataset**, in the glossary: names the current reports as a third part, not yet delivered.
- Nothing changes to the *Version* rule: every version stays in the published reports, unchanged.

---

## Open questions

- **No remapping for subscribers.** We assume the current reports keep exactly the published reports' fields, so a command only repoints. Confirm with the first subscriber's development team before release.
- **Report state of the invalid version.** The published dataset adds no value to a fixed set, so the invalid version keeps one of *initial*, *submitted* and *submitted quick report*. Which one: the previous version's? The product owner decides.
- **How the current reports reach Maven and Top Secret.** It is a new output, so it needs the same check as the published reports: does it reach Maven Secret on its own, and does it cross to Maven Top Secret (see A55, *a field added on SECRET reaches TOP SECRET*)?
- **Batch invalidation.** Epic 11 invalidates one report at a time. Does a wrong batch quick report need several at once, as dismissing does? Ask reporters after launch.
- **Spec wording.** spec.md's Epic 34 says the published report state has four values, but the glossary and Epic 1's case 1.8, *each version's report state is one of three*, say three. One needs fixing.
