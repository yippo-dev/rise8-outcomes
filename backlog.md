# Backlog

The work on each epic, side by side: the discovery that settles whether its problem is real, whether it can be built and what it must do, and the delivery that builds it in slices once it is planned. Discovery doesn't all have to finish before delivery starts, and sometimes a delivered slice is the discovery. The epics are in [spec.md](spec.md) and [roadmap.md](roadmap.md), terms are defined in the spec.md glossary, and the assumptions the items test are in [assumptions.md](assumptions.md). Items are grouped under spec.md's themes, in the order of their epics, and keep their numbers wherever they sit.

Discovery items prove something about an epic's value to the unit reporter or the watch officer. Each has a kind:

- **Value.** Whether the epic's problem is real, measured against today's reporting. Its result is the baseline for the epic's *Outcome reached* case.
- **Feasibility.** Whether the epic can be built and kept working, asked of the platform owners, the owners of the shared identity service or the product team.
- **Requirement.** What the epic must do, asked of the product owner or read from the governing reporting instruction.

Each discovery item also has a gate, which says what waits for it:

- **Before delivery.** The delivery items its answer could change are blocked by it, because a wrong guess would be costly or unsafe to undo once built, or because asking costs less than rework. A roadmap epic's items are all gated here, because the epic isn't planned.
- **Before launch.** Delivery goes ahead alongside it, but the epic doesn't launch until it is done. Baselines are gated here, because they must be taken before the product changes today's reporting.
- **Anytime.** Nothing waits for it, because its answer changes another epic, not this one.

Delivery items build one slice of a spec.md epic each, and every test case of a planned epic is covered by exactly one of them. Each has a kind:

- **Delivery.** A slice we build because the epic is planned.
- **Probe.** A slice we ship because building it answers a question more cheaply or safely than discovery could. It says what it tests, and how the running product shows the answer.

## Discovery priority

Score = (Stake × Doubt) ÷ Effort. Stake (1–5) is how much of the epic's value rides on the answer: the epic's Value when the answer could delete or rewrite it, less when it changes only part of it. Doubt (1–3) is how likely the answer is to change what we do. For an assumption it is the assumption's Uncertainty. Effort (1–5) is how long and how many people it takes to get the answer, and is 5 for an item that has to wait for another epic to go live. Highest score first. Ties go to an item that blocks a delivery item, then the item that can delete its epic, then the higher stake, then the lower effort.

| Item | Epic | Gate | Stake | Doubt | Effort | Score | Notes |
|---|---|---|---|---|---|---|---|
| Item 25 — Does publishing fail often enough to handle? | Epic 14 — Get my report published even when publishing fails | Before delivery | 5 | 3 | 1 | 15.00 | • *Stake:* Epic 14 is deleted if publishing rarely fails. • *Doubt:* nobody has asked the platform owners. • *Effort:* one question to the platform owners, asked with Item 24, *Can the product detect and retry a failed publish?* |
| Item 24 — Can the product detect and retry a failed publish? | Epic 13 — Know my report was published • Epic 14 — Get my report published even when publishing fails | Before delivery | 5 | 3 | 1 | 15.00 | • *Stake:* Epic 14 is rewritten and Epic 13 loses a state if not. Tests A14, *a failed publish can be detected and retried*. • *Doubt:* A14's uncertainty. • *Effort:* one question to the platform owners, asked with Item 25, *Does publishing fail often enough to handle?* |
| Item 31 — Do Warp Core markings hide a restricted reportable? | Epic 9 — Show each reportable only to people cleared for it | Before delivery | 4 | 3 | 1 | 12.00 | • *Stake:* Epic 9 cannot be built as written if not. Tests A17, *the product can hide restricted reportables*. • *Doubt:* A17's uncertainty. • *Effort:* one question to the platform owners. |
| Item 33 — How often is the identity service unreachable? | Epic 22 — Keep reporting when permissions can't be checked | Before delivery | 3 | 3 | 1 | 9.00 | • *Stake:* Epic 22 is deleted if outages are rare or its owners refuse a last-confirmed permission. • *Doubt:* only our belief. • *Effort:* one question to the identity service's owners. |
| Item 29 — Is there one unit permission for every change? | Epic 6 — Change only the units I have permission for | Before delivery | 4 | 2 | 1 | 8.00 | • *Stake:* Epic 6's permission check changes, and a user may publish status they shouldn't, if not. Tests A7, *one unit permission covers every change*. • *Doubt:* A7's uncertainty. • *Effort:* one question to the identity service's owners. |
| Item 39 — How often do units' reportables change? | Epic 23 — Report a new reportable without waiting for a release | Before delivery | 4 | 2 | 1 | 8.00 | • *Stake:* Epic 23 is deleted if reportables rarely change. • *Doubt:* the product owner says status-level changes come less than once a quarter, in batches, and take a few days, but not how often units gain or retire reportables. • *Effort:* one question to the product owner. |
| Item 41 — Is the product team cleared for every reportable? | Epic 23 — Report a new reportable without waiting for a release • Epic 26 — Get the problems I report fixed after handoff | Before delivery | 5 | 3 | 2 | 7.50 | • *Stake:* restricted reportables cannot be kept up to date after handoff if not. Tests A30, *the product team is cleared for every reportable*. • *Doubt:* A30's uncertainty. • *Effort:* a comparison of clearances, once the team taking over is named. |
| Item 43 — Does every part built with code have an owner after handoff? | Epic 26 — Get the problems I report fixed after handoff | Before delivery | 5 | 3 | 2 | 7.50 | • *Stake:* parts with no owner stop working after handoff, and the epics resting on them with them. Tests A36, *every part built with code has an owner after handoff*. • *Doubt:* A36's uncertainty. • *Effort:* agreement from several owners. |
| Item 42 — Have dataset changes broken subscribers' products? | Epic 25 — Keep seeing unit status in my command's products when this product changes | Before delivery | 4 | 3 | 2 | 6.00 | • *Stake:* Epic 25 is deleted if it has never happened. • *Doubt:* only our belief. • *Effort:* a question to each subscriber's development team. |
| Item 44 — Why are reports submitted days to months after the incident? | Epic 27 — See the drafts I left waiting | Before delivery | 4 | 3 | 2 | 6.00 | • *Stake:* Epic 27 is deleted or rewritten by the answer. • *Doubt:* the delay is in the product's data, but its cause is only our belief. • *Effort:* a query of the product's data, and questions to reporters at several units. |
| Item 15 — Do any systems report their own status? | Epic 20 — Get a draft from a system's own status | Before delivery | 3 | 2 | 1 | 6.00 | • *Stake:* Epic 20 is deleted if none does. Tests A12, *no system reports its own status*. • *Doubt:* A12's uncertainty. • *Effort:* one question to the product owner. |
| Item 21 — Do reporters misjudge the time since an incident? | Epic 17 — See how long a draft has been waiting | Before delivery | 3 | 3 | 2 | 4.50 | • *Stake:* Epic 17 is deleted if they don't. • *Doubt:* only our belief. • *Effort:* questions to reporters at several units. |
| Item 16 — Can a system be connected without code? | Epic 20 — Get a draft from a system's own status | Before delivery | 3 | 3 | 2 | 4.50 | • *Stake:* Epic 20's complexity rises, and it shrinks to the systems that can be connected, if not. Tests A34, *systems can be connected without code*. • *Doubt:* A34's uncertainty. • *Effort:* a question to the platform owners for each system that Item 15, *Do any systems report their own status?*, finds. |
| Item 30 — Do reporters keep restricted reportables out of normal channels? | Epic 9 — Show each reportable only to people cleared for it | Before delivery | 4 | 2 | 2 | 4.00 | • *Stake:* the product owner may drop Epic 9 if they don't. • *Doubt:* only our belief. • *Effort:* questions to reporters at units with more than one classification. |
| Item 3 — Does the time of incident have a default? | Epic 10 — Record a status change | Before delivery | 2 | 2 | 1 | 4.00 | • *Stake:* Epic 10's form and test cases change if it does. Tests A23, *the time of incident has no default*. • *Doubt:* A23's uncertainty. • *Effort:* one question to the product owner. |
| Item 9 — Do any optional report fields have rules? | Epic 1 — Report once, reach every subscriber | Before delivery | 2 | 2 | 1 | 4.00 | • *Stake:* Epic 1 gains a rule if so. Tests A22, *optional fields have no rules*. • *Doubt:* A22's uncertainty. • *Effort:* one question to the product owner. |
| Item 12 — Must an invalidation be undoable? | Epic 11 — Invalidate a report whose status change was wrong | Anytime | 2 | 2 | 1 | 4.00 | • *Stake:* a new roadmap epic if so. Tests A26, *an invalidation cannot be undone*. • *Doubt:* A26's uncertainty. • *Effort:* one question to the product owner. |
| Item 19 — Can a SYSCAP reportable belong to an OPSCAP one? | Epic 19 — Link a status change to the change that caused it | Before delivery | 2 | 2 | 1 | 4.00 | • *Stake:* Epic 19 is rewritten, and the glossary's model of reportables changes, if it can, but Epic 19's value is small. Tests A24, *a unit may have any number of reportables*. • *Doubt:* A24's uncertainty. • *Effort:* one question to the product owner. |
| Item 14 — How long does typing a self-reported change take? | Epic 20 — Get a draft from a system's own status | Before delivery | 3 | 3 | 3 | 3.00 | • *Stake:* Epic 20 is deleted if the time is small. • *Doubt:* only our belief. • *Effort:* timing reporters, only once Item 15, *Do any systems report their own status?*, names the systems. |
| Item 36 — Do after-action reviews need when a report became visible? | Epic 15 — See when each report was published | Before delivery | 2 | 3 | 2 | 3.00 | • *Stake:* Epic 15 is deleted if not. • *Doubt:* only our belief. • *Effort:* questions to watch officers who write reviews. |
| Item 45 — Why would a report be classified lower than its reportable? | Epic 29 — Warn me before I classify a report lower than its reportable | Before delivery | 2 | 3 | 2 | 3.00 | • *Stake:* Epic 29 is deleted if no report is classified lower by mistake. • *Doubt:* nobody has named a use for it. • *Effort:* a query of the product's data, and questions to its reporters and the product owner. |
| Item 4 — Do false positives reach the commands? | Epic 7 — Hold a status change until it's confirmed | Before launch | 4 | 2 | 3 | 2.67 | • *Stake:* Epic 7 may drop drafts altogether if not. Gated before launch, because Epic 1 needs a draft to gather the report fields either way, so its slices get built whatever the answer. • *Doubt:* the product owner has described the flooding, but it hasn't been counted. • *Effort:* counting a sample period of units' records, and questions to watch officers. |
| Item 13 — Do wrong reports get fixed by follow-up messages? | Epic 8 — Correct a report I got wrong | Before delivery | 3 | 2 | 3 | 2.00 | • *Stake:* the product owner may leave corrections to invalidation if they are rare. • *Doubt:* only our belief. • *Effort:* counting a sample period of units' messages, and questions to watch officers. |
| Item 35 — Do reviews need a report's earlier versions? | Epic 12 — See every version of a report | Before delivery | 2 | 2 | 2 | 2.00 | • *Stake:* the product owner may drop Epic 12, since the published dataset keeps every version anyway. • *Doubt:* only our belief. • *Effort:* questions to watch officers who write reviews. |
| Item 8 — Are required fields needed only to submit? | Epic 1 — Report once, reach every subscriber | Before delivery | 1 | 2 | 1 | 2.00 | • *Stake:* Epic 1 asks for the fields earlier if not. Tests A13, *required fields are needed only to submit*. • *Doubt:* A13's uncertainty. • *Effort:* one question to the product owner. |
| Item 10 — Should the ETRO be offered at FMC? | Epic 1 — Report once, reach every subscriber | Before delivery | 1 | 2 | 1 | 2.00 | • *Stake:* one test case of Epic 1 changes if not. Tests A28, *the ETRO is optional at FMC*. • *Doubt:* A28's uncertainty. • *Effort:* one question to the product owner. |
| Item 38 — Does copying reports into reviews hold them up? | Epic 16 — Export a unit's history | Before delivery | 2 | 3 | 3 | 2.00 | • *Stake:* Epic 16 is deleted if not. • *Doubt:* only our belief. • *Effort:* timing a watch officer copying one event's reports. |
| Item 17 — Does any subscriber need to see which reports share an incident? | Epic 19 — Link a status change to the change that caused it | Before delivery | 2 | 3 | 3 | 2.00 | • *Stake:* Epic 19 is deleted if no subscriber does, and its value is small, because subscribers haven't asked for reports to be grouped. • *Doubt:* only our belief. • *Effort:* questions to watch officers and other subscribers, and a count that waits for Epic 1, *Report once, reach every subscriber*, to go live. |
| Item 28 — Do subscribers need to know who may submit? | Epic 6 — Change only the units I have permission for | Before launch | 4 | 1 | 2 | 2.00 | • *Stake:* the product owner may cut Epic 6 back to the identity service's own check if not. • *Doubt:* a permission check is almost certainly needed either way. • *Effort:* questions to watch officers, and a count from the identity service's owners. |
| Item 40 — Can the team taking over add a reportable without code? | Epic 23 — Report a new reportable without waiting for a release | Before delivery | 4 | 2 | 4 | 2.00 | • *Stake:* the product falls behind the units after handoff if not. Tests A29, *the team taking over uses only low-code tools*. • *Doubt:* A29's uncertainty. • *Effort:* a test copy of the product and the team taking over, before handoff. |
| Item 23 — Do reporters call to check a report went through? | Epic 13 — Know my report was published | Before delivery | 3 | 3 | 5 | 1.80 | • *Stake:* Epic 13 is deleted if not. • *Doubt:* only our belief. • *Effort:* waits for Epic 1, *Report once, reach every subscriber*, to go live. |
| Item 6 — Do reporters send the same status more than once? | Epic 1 — Report once, reach every subscriber | Before launch | 5 | 1 | 3 | 1.67 | • *Stake:* Epic 1 is the product. • *Doubt:* the product owner has described the re-sending, so the answer is unlikely to change the epic, but it gives 1.V1 and 1.V2, the epic's *Outcome reached* cases, their baselines. • *Effort:* shadowing reporters at several units. |
| Item 20 — Do reporters get stuck on a locked draft field? | Epic 18 — Show me how to fix a wrong status change on a draft | Before delivery | 2 | 3 | 5 | 1.20 | • *Stake:* Epic 18 is deleted if not. • *Doubt:* only our belief. • *Effort:* waits for Epic 7, *Hold a status change until it's confirmed*, to go live. |
| Item 26 — Do subscribers call about invalidated reports? | Epic 21 — Say why I invalidated a report | Before delivery | 2 | 3 | 5 | 1.20 | • *Stake:* Epic 21 is deleted if not. • *Doubt:* only our belief. • *Effort:* waits for Epic 11, *Invalidate a report whose status change was wrong*, to go live. |
| Item 1 — Do reporters send statuses a reportable can't have? | Epic 10 — Record a status change | Before launch | 3 | 1 | 3 | 1.00 | • *Stake:* gives 10.V1, the epic's *Outcome reached* case, its baseline. • *Doubt:* the output is kept whatever the answer. • *Effort:* counting a sample period of units' records. |
| Item 11 — Do wrong reports make reporters message subscribers? | Epic 11 — Invalidate a report whose status change was wrong | Before launch | 3 | 1 | 3 | 1.00 | • *Stake:* gives 11.V1, the epic's *Outcome reached* case, its baseline. • *Doubt:* the output is kept whatever the answer, because a wrong status change has no other fix. • *Effort:* counting a sample period of units' records. |
| Item 34 — How long does rebuilding a timeline take today? | Epic 5 — Look back at what was reported | Before launch | 3 | 1 | 3 | 1.00 | • *Stake:* gives 5.V1, the epic's *Outcome reached* case, its baseline. • *Doubt:* the product owner has described the slow rebuilding. • *Effort:* a timed reconstruction of one past event. |
| Item 27 — Can watch officers tell why a report was invalidated? | Epic 21 — Say why I invalidated a report | Before delivery | 2 | 2 | 5 | 0.80 | • *Stake:* Epic 21 is deleted if they can. Tests A25, *invalidating needs no reason*. • *Doubt:* A25's uncertainty. • *Effort:* waits for Epic 11, *Invalidate a report whose status change was wrong*, to go live. |

## Delivery order

The slices that build spec.md's epics, in the order we build them. Probes come first, then items follow their epics' order in spec.md, and no item comes before one it is blocked by. An item is ready when everything it is blocked by is done. The team works the discovery priority from the top and, at the same time, the first ready item here.

| Item | Epic | Kind | Covers | Blocked by |
|---|---|---|---|---|
| Item 46 — Record a valid status change | Epic 10 — Record a status change | Delivery | 10.1–10.4 | Item 3 |
| Item 47 — Keep a draft waiting until I submit it | Epic 7 — Hold a status change until it's confirmed | Delivery | 7.1, 7.3, 7.5 | Item 46 |
| Item 48 — Dismiss a draft and keep it on record | Epic 7 — Hold a status change until it's confirmed | Delivery | 7.2, 7.4, 7.6, 7.7 | Item 47 |
| Item 49 — Submit a draft once to every subscriber | Epic 1 — Report once, reach every subscriber | Delivery | 1.1, 1.3–1.7 | Item 47 • Item 8 • Item 9 • Item 10 |
| Item 50 — Carry published reports across the diode | Epic 1 — Report once, reach every subscriber | Delivery | 1.2 | Item 49 |
| Item 51 — Check unit permission before every change | Epic 6 — Change only the units I have permission for | Delivery | 6.1–6.7 (6.1 and 6.3 for recording and drafts) | Item 29 • Item 49 |
| Item 52 — Invalidate a wrong report | Epic 11 — Invalidate a report whose status change was wrong | Delivery | 11.1–11.7 • 6.1 and 6.3 for invalidating | Item 51 |
| Item 53 — Correct a published report | Epic 8 — Correct a report I got wrong | Delivery | 8.1–8.7, 8.9 • 6.1 and 6.3 for correcting | Item 13 • Item 51 |
| Item 54 — Record several reportables' status changes at once | Epic 28 — Report an incident's status changes together | Delivery | 28.1, 28.3, 28.4, 28.6 | Item 51 |
| Item 55 — Submit several drafts at once | Epic 28 — Report an incident's status changes together | Delivery | 28.2, 28.5, 28.7 | Item 54 |
| Item 56 — See a unit's history | Epic 5 — Look back at what was reported | Delivery | 5.1–5.6 | Item 52 • Item 53 |
| Item 57 — Show each reportable only to people cleared for it | Epic 9 — Show each reportable only to people cleared for it | Delivery | 9.1–9.7 | Item 30 • Item 31 • Item 56 |
| Item 58 — See every version of a report | Epic 12 — See every version of a report | Delivery | 12.1–12.5 | Item 35 • Item 56 |

---

# Reporting a status change

Whether reporters record, hold, submit, invalidate and correct status changes the way the epics say, what each must do, and the slices that build the planned ones.

---

## Item 1 — Do reporters send statuses a reportable can't have?

**Epic** Epic 10 — Record a status change · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch

**We believe** reporters sometimes send a status their reportable doesn't allow, or a time of incident that cannot be right, and have to put it right later.

**To find out** alongside Epic 10's delivery, before it launches, we take the reports units sent by email, chat or phone over the sample period, from the units' own records. We count those with a status their reportable doesn't allow or a time of incident after the report was sent, and those later put right because their reportable, status or time of incident was wrong, each as a share of all reports.

**We'll know** when some are found. The share put right is the baseline for 10.V1, the epic's *Outcome reached* case.

**If not** keep the output, which recording a status change needs anyway, and drop 10.V1.

---

## Item 3 — Does the time of incident have a default?

**Epic** Epic 10 — Record a status change · **Kind** Requirement · **For** unit reporter · **Tests** A23, *the time of incident has no default* · **Gate** Before delivery

**We believe** a status change cannot be recorded until the reporter has chosen both a status and a time of incident.

**To find out** we ask the product owner whether the governing reporting instruction gives the time of incident a default, or lets it be left blank.

**We'll know** when it does neither. Close A23 as confirmed.

**If not** close A23 as disproved, and rewrite Epic 10 and its test cases for the default.

---

## Item 46 — Record a valid status change

**Epic** Epic 10 — Record a status change · **Kind** Delivery · **For** unit reporter · **Covers** 10.1–10.4 · **Blocked by** Item 3, *Does the time of incident have a default?*

**We ship** the reporter selects a reportable on the unit page, then one of the statuses it allows, then a time of incident that cannot be in the future, and records the status change with the reportable's classification. Recording makes a draft, which Item 47, *Keep a draft waiting until I submit it*, holds. The unit permission check comes with Item 51, *Check unit permission before every change*.

---

## Item 4 — Do false positives reach the commands?

**Epic** Epic 7 — Hold a status change until it's confirmed · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch

**We believe** reporting every change the moment it happens floods the commands with changes that turn out to be false positives.

**To find out** alongside Epic 7's delivery, before it launches, we count the reports units sent over the sample period that were later reversed as false positives, from the units' own records, and ask watch officers how often they acted on one.

**We'll know** when some were reversed, or watch officers acted on some. The share reversed is the baseline for 7.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether reporters should submit a status change as they record it, without a draft, and rewrite Epic 7.

---

## Item 47 — Keep a draft waiting until I submit it

**Epic** Epic 7 — Hold a status change until it's confirmed · **Kind** Delivery · **For** unit reporter · **Covers** 7.1, 7.3, 7.5 · **Blocked by** Item 46, *Record a valid status change*

**We ship** each recorded status change waits on the unit page as a draft, unpublished, with its reportable, status and time of incident locked, while the reporter fills in the report fields. It is still there when the reporter comes back. Dismissing comes with Item 48, *Dismiss a draft and keep it on record*, and submitting with Item 49, *Submit a draft once to every subscriber*.

---

## Item 48 — Dismiss a draft and keep it on record

**Epic** Epic 7 — Hold a status change until it's confirmed · **Kind** Delivery · **For** unit reporter · **Covers** 7.2, 7.4, 7.6, 7.7 · **Blocked by** Item 47, *Keep a draft waiting until I submit it*

**We ship** the reporter dismisses a draft that proved a false positive, or whose status change was wrong, and each draft is dismissed on its own. Nothing is published and the draft leaves the unit page, which says when no drafts are waiting. The dismissed draft is kept in the private dataset as it was when dismissed, with its status change, its report fields, who dismissed it and when, because government data is not deleted. Epic 7's case 7.V1, *fewer false positives reach the commands*, counts dismissals from this record.

---

## Item 6 — Do reporters send the same status more than once?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch

**We believe** reporters re-send the same status to several recipients and channels after calling the command with tactical control, and each copy takes them away from the incident.

**To find out** alongside Epic 1's delivery, before it launches, we shadow reporters at several units during status changes, and record how many recipients and channels they send each status to, and the time from the incident to the last copy sent.

**We'll know** when they send the same status to more than one recipient or channel. The counts and times are the baselines for 1.V1 and 1.V2, the epic's *Outcome reached* cases.

**If not** ask the product owner whether one published dataset is still worth it for subscribers alone, and rewrite Epic 1's user outcome.

---

## Item 8 — Are required fields needed only to submit?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Requirement · **For** unit reporter · **Tests** A13, *required fields are needed only to submit* · **Gate** Before delivery

**We believe** the required report fields are filled in on the draft, and are needed only to submit, not to record the status change.

**To find out** we ask the product owner whether the governing reporting instruction needs them at the moment of change.

**We'll know** when it doesn't. Close A13 as confirmed.

**If not** close A13 as disproved, and rewrite Epic 1 and Epic 10, *Record a status change*, to ask for the fields when the status change is recorded.

---

## Item 9 — Do any optional report fields have rules?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Requirement · **For** unit reporter · **Tests** A22, *optional fields have no rules* · **Gate** Before delivery

**We believe** optional report fields have no rules of their own. Any of them may be left empty at any status.

**To find out** we ask the product owner whether any optional report field becomes required at some status or for some reportable.

**We'll know** when none does. Close A22 as confirmed.

**If not** close A22 as disproved, and add the rule and a test case for it to Epic 1.

---

## Item 10 — Should the ETRO be offered at FMC?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Requirement · **For** unit reporter · **Tests** A28, *the ETRO is optional at FMC* · **Gate** Before delivery

**We believe** at FMC the ETRO is optional: it is offered, and may be left empty.

**To find out** we ask the product owner whether an ETRO at FMC means anything to subscribers.

**We'll know** when it does, so it should be offered. Close A28 as confirmed.

**If not** close A28 as disproved, and change Epic 1 so the ETRO is not offered at FMC (case 1.7, *a report published with the ETRO empty*).

---

## Item 49 — Submit a draft once to every subscriber

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Delivery · **For** unit reporter · **Covers** 1.1, 1.3–1.7 · **Blocked by** Item 47, *Keep a draft waiting until I submit it* · Item 8, *Are required fields needed only to submit?* · Item 9, *Do any optional report fields have rules?* · Item 10, *Should the ETRO be offered at FMC?*

**We ship** the reporter submits a draft once every required report field is filled in, with the ETRO required only when the status is not FMC, and the report is saved in the private dataset and published once to the published dataset on SECRET. Other drafts stay unpublished. Carrying it to the TOP SECRET network comes with Item 50, *Carry published reports across the diode*.

---

## Item 50 — Carry published reports across the diode

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Delivery · **For** unit reporter · **Covers** 1.2 · **Blocked by** Item 49, *Submit a draft once to every subscriber*

**We ship** each report published on SECRET reaches the TOP SECRET network through the one-way diode with the same content, so subscribers there read the same report.

---

## Item 11 — Do wrong reports make reporters message subscribers?

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch

**We believe** reports go out against the wrong reportable, or with the wrong status or time of incident, and reporters then message subscribers to ignore them.

**To find out** alongside Epic 11's delivery, before it launches, we take the reports units sent over the sample period, from the units' own records, and count those that were wrong in one of these ways, and the messages that told subscribers to ignore them.

**We'll know** when some are found. The count of messages is the baseline for 11.V1, the epic's *Outcome reached* case.

**If not** keep the output, because a wrong status change has no other fix, and drop 11.V1.

---

## Item 12 — Must an invalidation be undoable?

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Requirement · **For** unit reporter · **Tests** A26, *an invalidation cannot be undone* · **Gate** Anytime

**We believe** an invalidated report cannot be corrected or restored. A reporter who invalidates one by mistake records and submits a new status change.

**To find out** we ask the product owner whether reporters must be able to undo an invalidation, given that Epic 11 asks them to confirm first (case 11.4).

**We'll know** when they needn't. Close A26 as confirmed.

**If not** close A26 as disproved, and add an epic to the roadmap for undoing an invalidation.

---

## Item 52 — Invalidate a wrong report

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **For** unit reporter · **Covers** 11.1–11.7, and Epic 6's cases 6.1 and 6.3, *a change is allowed or refused by unit permission*, for invalidating · **Blocked by** Item 51, *Check unit permission before every change*

**We ship** the reporter invalidates a published report after confirming, which saves and publishes a last version marked invalid. The report no longer counts toward current status, cannot be corrected or restored, and stays visible with every earlier version.

---

## Item 13 — Do wrong reports get fixed by follow-up messages?

**Epic** Epic 8 — Correct a report I got wrong · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** a wrong report can only be fixed today with another email or call, and subscribers miss the fix or don't know which version is right.

**To find out** before Epic 8 is delivered, we count the follow-up messages units sent over the sample period that correct an earlier report, and ask watch officers whether they missed a correction or acted on the wrong version.

**We'll know** when some are found. The count is the baseline for 8.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether corrections are rare enough to leave to invalidation and a new report (see Epic 11, *Invalidate a report whose status change was wrong*), and delete Epic 8 if they are.

---

## Item 53 — Correct a published report

**Epic** Epic 8 — Correct a report I got wrong · **Kind** Delivery · **For** unit reporter · **Covers** 8.1–8.7, 8.9, and Epic 6's cases 6.1 and 6.3, *a change is allowed or refused by unit permission*, for correcting · **Blocked by** Item 13, *Do wrong reports get fixed by follow-up messages?* · Item 51, *Check unit permission before every change*

**We ship** the reporter edits a published report's fields, but not its reportable, status or time of incident, and submits a new version. Every earlier version is kept under the same status change, and current status comes from the latest version of the report with the latest time of incident.

---

## Item 54 — Record several reportables' status changes at once

**Epic** Epic 28 — Report an incident's status changes together · **Kind** Delivery · **For** unit reporter · **Covers** 28.1, 28.3, 28.4, 28.6 · **Blocked by** Item 51, *Check unit permission before every change*

**We ship** the reporter selects several reportables, chooses one status that all of them allow and one time of incident, and records a status change and a draft for each, each with its own classification. It checks unit permission as Item 51 does. Submitting them together comes with Item 55, *Submit several drafts at once*.

---

## Item 55 — Submit several drafts at once

**Epic** Epic 28 — Report an incident's status changes together · **Kind** Delivery · **For** unit reporter · **Covers** 28.2, 28.5, 28.7 · **Blocked by** Item 54, *Record several reportables' status changes at once*

**We ship** the reporter selects several drafts, fills in the report fields once, and submits them together. Each is published as its own report with the same report field values, and nothing in the published dataset groups them.

---

## Item 14 — How long does typing a self-reported change take?

**Epic** Epic 20 — Get a draft from a system's own status · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** typing in a status change that a system already reports about itself takes enough of the reporter's time during an incident to be worth cutting.

**To find out** once Item 15, *Do any systems report their own status?*, has named the systems that report their own status, we time their reporters recording a status change by hand.

**We'll know** when the product owner judges the time large enough to cut. The time is the baseline for 20.V1, the epic's *Outcome reached* case.

**If not** delete Epic 20.

---

## Item 15 — Do any systems report their own status?

**Epic** Epic 20 — Get a draft from a system's own status · **Kind** Feasibility · **For** unit reporter · **Tests** A12, *no system reports its own status* · **Gate** Before delivery

**We believe** no system sends a machine-readable signal of its own status, such as a fault or health message, that the product could receive. Every status change reaches the product because the reporter notices it and records it.

**To find out** we ask the product owner which of the systems on their list of each unit's systems report their own status.

**We'll know** when none does. Close A12 as confirmed, and delete Epic 20.

**If not** close A12 as disproved, rescore Epic 20 for the systems that do, and do Item 14, *How long does typing a self-reported change take?*, and Item 16, *Can a system be connected without code?*, for them.

---

## Item 16 — Can a system be connected without code?

**Epic** Epic 20 — Get a draft from a system's own status · **Kind** Feasibility · **For** unit reporter · **Tests** A34, *systems can be connected without code* · **Gate** Before delivery

**We believe** a system that reports its own status can be connected to the product with Warp Core's low-code data tools, without writing code.

**To find out** for each system that Item 15, *Do any systems report their own status?*, finds, we ask the platform owners whether it can be connected with Warp Core's low-code data tools.

**We'll know** when every one can. Close A34 as confirmed.

**If not** close A34 as disproved, raise Epic 20's complexity, and connect only the systems that can be.

---

## Item 17 — Does any subscriber need to see which reports share an incident?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery

**We believe** some subscriber needs to see which reports come from the same incident, and today the reporter explains the connection in each status reason or by phone. Reporters already record and submit an incident's changes together (see Epic 28, *Report an incident's status changes together*), but each reaches subscribers as its own report, and subscribers haven't asked for them to be grouped.

**To find out** we ask watch officers and the other subscribers, such as HQ, whether anyone groups reports by incident, for example for later analyses, who does it, why, and what else they would need. Once Epic 1, *Report once, reach every subscriber*, is live, we also count the status reasons in the published dataset over the sample period that refer to another reportable's change.

**We'll know** when a named subscriber groups reports by incident and says why. Their answer names Epic 19's user and what it must do, and the count is the baseline for 19.V1, the epic's *Outcome reached* case.

**If not** delete Epic 19.

---

## Item 19 — Can a SYSCAP reportable belong to an OPSCAP one?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Requirement · **For** unit reporter · **Tests** A24, *a unit may have any number of reportables* · **Gate** Before delivery

**We believe** a unit may have any number of OPSCAP and SYSCAP reportables, including none of either, and none belongs to another.

**To find out** we ask the product owner whether a SYSCAP reportable can belong to an OPSCAP one, and whether every unit has exactly one OPSCAP reportable.

**We'll know** when neither is true. Close A24 as confirmed.

**If not** close A24 as disproved, change the glossary's reportables, and rewrite Epic 19 so the link comes from which OPSCAP reportable a SYSCAP one belongs to.

---

## Item 20 — Do reporters get stuck on a locked draft field?

**Epic** Epic 18 — Show me how to fix a wrong status change on a draft · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** a reporter who finds a draft's reportable, status or time of incident locked doesn't know that the fix is to dismiss the draft and record a new status change.

**To find out** once Epic 7, *Hold a status change until it's confirmed*, is live, we count the product team's requests for help with a locked field over the sample period, and ask reporters whether they submitted a draft they knew was wrong because they could not change it.

**We'll know** when some are found. The count of requests is the baseline for 18.V1, the epic's *Outcome reached* case.

**If not** delete Epic 18.

---

## Item 21 — Do reporters misjudge the time since an incident?

**Epic** Epic 17 — See how long a draft has been waiting · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** during a busy incident reporters lose track of how long it has been since the incident, and call the command with tactical control too early or too late for the timing standard.

**To find out** we ask reporters at several units how they track the time since an incident, and how often they misjudge it.

**We'll know** when they misjudge it, or track it by hand during incidents.

**If not** delete Epic 17.

---

## Item 23 — Do reporters call to check a report went through?

**Epic** Epic 13 — Know my report was published · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** after submitting, reporters cannot tell whether a report reached the published dataset, so they call a command to check or submit it again.

**To find out** once Epic 1, *Report once, reach every subscriber*, is live, we count over the sample period the calls reporters make to commands to check that a report went through, and the reports in the published dataset submitted twice for the same reportable, status and time of incident.

**We'll know** when some are found. The counts are the baselines for 13.V1, the epic's *Outcome reached* case.

**If not** delete Epic 13.

---

## Item 24 — Can the product detect and retry a failed publish?

**Epic** Epics 13 and 14 — Know my report was published, Get my report published even when publishing fails · **Kind** Feasibility · **For** unit reporter · **Tests** A14, *a failed publish can be detected and retried* · **Gate** Before delivery

**We believe** the product can tell when publishing a report from the private dataset to the published dataset fails, retry it, and notify the product team.

**To find out** we ask the platform owners whether Warp Core Secret lets the product detect a failed publish, retry it and notify the product team.

**We'll know** when it does. Close A14 as confirmed.

**If not** close A14 as disproved, rewrite Epic 14 around what the platform does give, and drop Epic 13's "Not published yet" state.

---

## Item 25 — Does publishing fail often enough to handle?

**Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** publishing to the published dataset sometimes fails, and when it does no subscriber sees the change.

**To find out** we ask the platform owners how, and how often, publishing to a dataset in Warp Core Secret fails.

**We'll know** when it fails often enough that the product owner wants it handled.

**If not** delete Epic 14.

---

## Item 26 — Do subscribers call about invalidated reports?

**Epic** Epic 21 — Say why I invalidated a report · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** subscribers cannot tell why a report was invalidated, or whether a replacement is coming, and call the unit to ask in the middle of the incident.

**To find out** once Epic 11, *Invalidate a report whose status change was wrong*, is live, we count over the sample period the calls and messages that units which invalidated a report got asking about it.

**We'll know** when some are found. The count is the baseline for 21.V1, the epic's *Outcome reached* case.

**If not** delete Epic 21.

---

## Item 27 — Can watch officers tell why a report was invalidated?

**Epic** Epic 21 — Say why I invalidated a report · **Kind** Requirement · **For** unit reporter · **Tests** A25, *invalidating needs no reason* · **Gate** Before delivery

**We believe** invalidating a report needs no reason from the reporter.

**To find out** once Epic 11, *Invalidate a report whose status change was wrong*, is live, we ask watch officers, about reports invalidated without a reason, whether they could tell why, and whether a replacement was coming.

**We'll know** when they could. Close A25 as confirmed, and delete Epic 21.

**If not** close A25 as disproved, and rescore Epic 21.

---

## Item 44 — Why are reports submitted days to months after the incident?

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** the product's data shows reports submitted days, weeks and sometimes months after the incident, long after the call to the command with tactical control. Drafts are listed newest first in a list that can be collapsed, so each new draft buries the older ones. We believe most old drafts are real changes the reporter lost sight of, not false positives nobody dismissed.

**To find out** before Epic 27 is planned, we take from the product's data, over the sample period, each report's time from incident to submission, and count how many were submitted within hours, days, weeks and months. We also count the drafts that are stale today. Then we ask reporters at several units about their oldest drafts: whether each was a real change, and why it wasn't submitted.

**We'll know** when reporters say old drafts were real changes they lost sight of under newer ones. The times and the count of stale drafts are the baselines for 27.V1 and 27.V2, the epic's *Outcome reached* cases.

**If not** delete Epic 27 if most reports are submitted within hours and few drafts are stale. If old drafts are mostly false positives nobody dismissed, or wait for another reason, such as report fields that aren't known until later, rewrite Epic 27 for that reason with the product owner.

---

# Who may change and see a unit's data

Whether subscribers need the trust that unit permission and classification give, whether the platform and the identity service can give it, and the slices that build it.

---

## Item 28 — Do subscribers need to know who may submit?

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch

**We believe** subscribers could not trust a report if anyone who can see a unit could change it, and some people act for several units.

**To find out** alongside Epic 6's delivery, before it launches, we ask watch officers whether they would act on a status without knowing who may submit it, and the owners of the shared identity service how many users it permits for more than one unit.

**We'll know** when watch officers say they would not, and some users are permitted for more than one unit. Those users are the baseline for 6.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether any check is needed beyond the identity service's own.

---

## Item 29 — Is there one unit permission for every change?

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Feasibility · **For** unit reporter · **Tests** A7, *one unit permission covers every change* · **Gate** Before delivery

**We believe** the shared identity service grants one unit permission per unit, covering every change: recording status changes, changing, dismissing and submitting drafts, and correcting and invalidating published reports.

**To find out** we ask the owners of the shared identity service whether it grants one permission per unit, or a separate one for each action.

**We'll know** when it grants one per unit. Close A7 as confirmed.

**If not** close A7 as disproved, and rewrite Epic 6 to check the permission for each action.

---

## Item 51 — Check unit permission before every change

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Delivery · **For** unit reporter · **Covers** 6.1–6.7, with 6.1 and 6.3 for recording a status change and changing, dismissing and submitting a draft · **Blocked by** Item 29, *Is there one unit permission for every change?* · Item 49, *Submit a draft once to every subscriber*

**We ship** before each change on a unit page, the product asks the shared identity service whether the user has unit permission. Each allowed change is recorded with the user and when it was permitted. On a unit the user has no permission for, the page is read-only. While the identity service cannot be reached, every change is refused and the refusal recorded, and the data can still be read. Every later slice that adds a change checks permission the same way: Item 52, *Invalidate a wrong report*, and Item 53, *Correct a published report*, add their own cases of 6.1 and 6.3.

---

## Item 30 — Do reporters keep restricted reportables out of normal channels?

**Epic** Epic 9 — Show each reportable only to people cleared for it · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** reporters keep their more restricted reportables out of their normal channels and report them some other way.

**To find out** before Epic 9 is delivered, we ask reporters at units whose reportables have more than one classification which reportables they report outside their normal channels because of their classification.

**We'll know** when some are. Those reportables are the baseline for 9.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether Epic 9 is still needed.

---

## Item 31 — Do Warp Core markings hide a restricted reportable?

**Epic** Epic 9 — Show each reportable only to people cleared for it · **Kind** Feasibility · **For** unit reporter · **Tests** A17, *the product can hide restricted reportables* · **Gate** Before delivery

**We believe** the product can find out which classifications each user may see, and can hide reportables from users on its own pages and in the published dataset, for example through Warp Core markings.

**To find out** before Epic 9 is delivered, we ask the platform owners whether markings hide a reportable from users not allowed to see its classification, on the product's pages and in the published dataset.

**We'll know** when they do. Close A17 as confirmed.

**If not** close A17 as disproved. Epic 9 cannot be built as written, so take it to the product owner before any restricted reportable goes in the product.

---

## Item 57 — Show each reportable only to people cleared for it

**Epic** Epic 9 — Show each reportable only to people cleared for it · **Kind** Delivery · **For** unit reporter · **Covers** 9.1–9.7 · **Blocked by** Item 30, *Do reporters keep restricted reportables out of normal channels?* · Item 31, *Do Warp Core markings hide a restricted reportable?* · Item 56, *See a unit's history*

**We ship** reportables, their status changes and drafts are shown only to users allowed to see their classification, and each report only to users allowed to see the report's, on unit pages, in the history and in the published dataset. Neither classification can be edited by the reporter. Until this ships, no restricted reportable goes in the product.

---

## Item 33 — How often is the identity service unreachable?

**Epic** Epic 22 — Keep reporting when permissions can't be checked · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** the shared identity service is sometimes unreachable during an incident, and every change is then refused (see Epic 6, *Change only the units I have permission for*).

**To find out** we ask the owners of the shared identity service how often and for how long it is unreachable, and whether they accept a last-confirmed permission.

**We'll know** when it is unreachable often enough that the product owner wants it handled, and the owners accept it.

**If not** delete Epic 22.

---

## Item 45 — Why would a report be classified lower than its reportable?

**Epic** Epic 29 — Warn me before I classify a report lower than its reportable · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** no reporter means to classify a report lower than its reportable, so each one that is was a mistake, and left subscribers allowed to see only the report's classification with the report text but not the status change.

**To find out** before Epic 29 is planned, we count the published reports in the product's data that are classified lower than their reportable, ask the reporters who submitted them whether they meant it and why, and ask the product owner whether the governing reporting instruction calls for it.

**We'll know** when some were submitted and none was meant. The count is the baseline for 29.V1, the epic's *Outcome reached* case.

**If not** delete Epic 29 if none were submitted, or if every one was meant, and put the reason in Epic 9, *Show each reportable only to people cleared for it*.

---

# Looking back

Whether watch officers' after-action reviews need what the history epics give, and the slices that build the history.

---

## Item 34 — How long does rebuilding a timeline take today?

**Epic** Epic 5 — Look back at what was reported · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before launch

**We believe** rebuilding a timeline after an event from inboxes, chat logs and spreadsheets is slow and incomplete.

**To find out** alongside Epic 5's delivery, before it launches, a watch officer reconstructs the status timeline of one past event, chosen by watch officers, from email, chat and spreadsheets while we time it, and we note what they could not find.

**We'll know** when watch officers say the time or the gaps hold up their after-action reviews. The time and gaps are the baseline for 5.V1, the epic's *Outcome reached* case.

**If not** ask watch officers whether the history is still worth building for trends alone.

---

## Item 56 — See a unit's history

**Epic** Epic 5 — Look back at what was reported · **Kind** Delivery · **For** watch officer · **Covers** 5.1–5.6 · **Blocked by** Item 52, *Invalidate a wrong report* · Item 53, *Correct a published report*

**We ship** a history for each unit lists every report newest submission first, each as its latest version, with invalidated reports still listed and marked invalid. It says when there are none, while it is loading, and when it could not be loaded. Selecting a report to see its versions comes with Item 58, *See every version of a report*.

---

## Item 35 — Do reviews need a report's earlier versions?

**Epic** Epic 12 — See every version of a report · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery

**We believe** when a report was corrected, an after-action review needs what it said before, because decisions were made on the earlier version.

**To find out** before Epic 12 is delivered, we ask watch officers who write after-action reviews how often a review needs what a report said before it was corrected.

**We'll know** when some reviews need it.

**If not** ask the product owner whether Epic 12 is still needed, since every version is in the published dataset anyway.

---

## Item 58 — See every version of a report

**Epic** Epic 12 — See every version of a report · **Kind** Delivery · **For** watch officer · **Covers** 12.1–12.5 · **Blocked by** Item 35, *Do reviews need a report's earlier versions?* · Item 56, *See a unit's history*

**We ship** selecting a report in a unit's history lists every version newest submission first, with the latest marked as the one subscribers see, and an invalidation as the latest version.

---

## Item 36 — Do after-action reviews need when a report became visible?

**Epic** Epic 15 — See when each report was published · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery

**We believe** an after-action review needs the time a change became visible to subscribers, which the history does not show.

**To find out** we ask watch officers who write after-action reviews whether their reviews need the time a report became visible, and how they find it today.

**We'll know** when they need it.

**If not** delete Epic 15.

---

## Item 38 — Does copying reports into reviews hold them up?

**Epic** Epic 16 — Export a unit's history · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery

**We believe** copying reports out of the history into an after-action review by hand is slow and error-prone.

**To find out** we time a watch officer copying one event's reports into an after-action review, and count the copying mistakes.

**We'll know** when watch officers say the time or the mistakes hold up their reviews. The time is the baseline for 16.V1, the epic's *Outcome reached* case.

**If not** delete Epic 16.

---

# Keeping the product working after handoff

Whether the team taking over the product can keep it matching the units and fixed, and whether subscribers' products are at risk from its changes.

---

## Item 39 — How often do units' reportables change?

**Epic** Epic 23 — Report a new reportable without waiting for a release · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery

**We believe** units gain, retire and change reportables often enough that waiting for a release would leave some out of the product. The product owner says the command with tactical control of a unit sets which status levels its reportables allow, has changed them before, and that each change took a few days to reach the product. Such requests come less than once a quarter, usually as a batch when a unit moves to a new command's tactical control.

**To find out** we ask the product owner how often units gain, retire or change a reportable.

**We'll know** when it is often enough that waiting for a release would leave reportables out of the product.

**If not** delete Epic 23.

---

## Item 40 — Can the team taking over add a reportable without code?

**Epic** Epic 23 — Report a new reportable without waiting for a release · **Kind** Feasibility · **For** unit reporter · **Tests** A29, *the team taking over uses only low-code tools* · **Gate** Before delivery

**We believe** the team taking over the product are Warp Core users, not engineers, who hold the permissions to change its data, forms, pages and pipelines, and change it only with Warp Core's low-code tools.

**To find out** before handoff, the team taking over adds a reportable to a test copy of the product with only Warp Core's low-code tools and their own permissions.

**We'll know** when they add it without code or help. Close A29 as confirmed.

**If not** close A29 as disproved, and give them the permissions or tools they lack before handoff (see Epic 26, *Get the problems I report fixed after handoff*).

---

## Item 41 — Is the product team cleared for every reportable?

**Epic** Epics 23 and 26 — Report a new reportable without waiting for a release, Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A30, *the product team is cleared for every reportable* · **Gate** Before delivery

**We believe** the product team is cleared for every reportable's classification, so it can add and change restricted reportables.

**To find out** once the team taking over is named, we compare their clearances and markings with every reportable's classification.

**We'll know** when someone on the team holds the markings for every classification. Close A30 as confirmed.

**If not** close A30 as disproved, and name who adds and keeps restricted reportables up to date after handoff, in Epic 26's escalation list.

---

## Item 42 — Have dataset changes broken subscribers' products?

**Epic** Epic 25 — Keep seeing unit status in my command's products when this product changes · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery

**We believe** a change that removes, renames or changes the type of a field in a Warp Core dataset breaks the products built on it, and watch officers lose unit status.

**To find out** we ask subscribers' development teams how often a change to a Warp Core dataset they build on has broken their products, and how they found out.

**We'll know** when it has happened.

**If not** delete Epic 25.

---

## Item 43 — Does every part built with code have an owner after handoff?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A36, *every part built with code has an owner after handoff* · **Gate** Before delivery

**We believe** every part of the product that the product team cannot change without code has an owner outside Rise8 who will fix it after handoff, such as the platform owners or the owners of the shared identity service.

**To find out** before handoff, we ask the named owner of each part of the product built with code, such as the live permission check of Epic 6, *Change only the units I have permission for*, to agree to fix it.

**We'll know** when every part has an owner who agrees. Close A36 as confirmed.

**If not** close A36 as disproved, and take each part with no owner to the product owner, to rebuild with low-code tools or keep Rise8 on.

---

## Done

| Item | Date done | Result |
|---|---|---|
| Item 5 — Must dismissed drafts be kept? | 2026-09-27 | The product owner: yes, kept but not shown. A dismissed draft stays in the private dataset, because government data is not deleted, and is never shown or published. Closed A20, *dismissed drafts need not be kept*, as disproved, and rewrote Epic 7's output and case 7.7. |
| Item 32 — Can a report's classification be lower than its reportable's? | 2026-09-27 | The product owner: yes, a report may have any classification. Its status change keeps the reportable's, so a subscriber allowed to see only the report's classification sees the report text but not the published status change. Closed A18, *a report is classified no lower than its reportable*, as disproved, changed Epic 9's rule and case 9.3, and added Epic 29, *Warn me before I classify a report lower than its reportable*, with Item 45, *Why would a report be classified lower than its reportable?* |
| Item 18 — Are separate reports with a link enough for connected changes? | 2026-09-27 | The product owner: units do report an incident's changes together, and the product already lets them record one status and time of incident for several reportables and submit several drafts at once. Each is still its own report, and subscribers haven't asked for them to be grouped. Closed A11, *each report holds one status change*, as confirmed, added Epic 28, *Report an incident's status changes together*, to spec.md, rewrote Item 17 to find who would use grouping, and rescored Epic 19. |
| Item 22 — Does the reporting instruction set a waiting period? | 2026-09-27 | The product owner: the governing reporting instruction sets a waiting period for certain reportables, and its length differs by reportable. Nobody has collected them all, and the government customer could supply them. The product enforces none, and that has not been a problem: the product's data shows reports submitted days, weeks and sometimes months after the incident, far beyond any waiting period. A10, *the reporter sets the waiting period*, closed as disproved, and the glossary's waiting period rewritten. Epic 17, *See how long a draft has been waiting*, is not rewritten to show the time left in the waiting period, since reporters are late, not early. It still rests on Item 21, *Do reporters misjudge the time since an incident?*, and its score is unchanged at 0.75. |
| Item 2 — Are status levels unclassified and ours to keep? | 2026-09-27 | The product owner: the command with tactical control of each unit sets which status levels its reportables allow. The real levels are classified and kept only in Secret production, and the repo uses the placeholders FMC, PMC, NMC and Standby. When a command changes them it asks the product team, and the change has taken a few days. A2, *status levels are ours to configure*, closed as disproved. Epic 10, *Record a status change*, unchanged. The evidence moved to Epic 23, *Report a new reportable without waiting for a release*, and Item 39 rescored 12.00 -> 8.00. |
| Item 7 — Does publishing count as reporting to the command? | 2026-09-27 | The product owner: a published report counts as reported to the command with tactical control, but not for the timing standard, so units still call the command to meet it. For now the product does not replace phone, email or chat. A19, *publishing counts as reporting to the command*, closed as disproved. Epic 1, *Report once, reach every subscriber*, rewritten to keep the call, and A37, *stakeholders stop asking for their own copy*, opened for the copies it still aims to replace. A3, *publishing takes little of the timing standard*, withdrawn, and Item 37, *How long does a report take to reach TOP SECRET?*, deleted with it. |
