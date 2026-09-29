# Backlog

The work on each epic, side by side: the discovery that settles whether its problem is real, whether it can be built and what it must do, and the delivery that builds a roadmap epic in slices or changes a delivered one. Discovery doesn't all have to finish before delivery starts, and sometimes a delivered slice is the discovery. The epics are in [spec.md](spec.md) and [roadmap.md](roadmap.md), terms are defined in the spec.md glossary, and the assumptions the items test are in [assumptions.md](assumptions.md). Done and withdrawn items are in [archive/done-items.md](archive/done-items.md).

Every open item is in one list. The priority table ranks them, discovery and delivery together, and the items follow below it in the same order, so the backlog reads from top to bottom. Each item names its epic in its first line, and keeps its number wherever it sits.

Discovery items prove something about an epic's value to the unit reporter or the watch officer. Each has a kind:

- **Value.** Whether the epic's problem is real, measured against today's reporting. Its result is the baseline for the epic's *Outcome reached* case.
- **Feasibility.** Whether the epic can be built and kept working, asked of the platform owners, the owners of the shared identity service or the product team.
- **Requirement.** What the epic must do, asked of the product owner or read from the governing reporting instruction.

Each discovery item also has a gate, which says what waits for it:

- **Before delivery.** The delivery items its answer could change are blocked by it, because a wrong guess would be costly or unsafe to undo once built, or because asking costs less than rework. A roadmap epic's items are gated here only when they meet these tests, not because its delivery hasn't started. Whenever there are fewer ready delivery items than the team can build at once, a probe starts the highest-scoring roadmap epic that allows one, or the next epic whose *Before delivery* items are done starts its delivery, so engineers learn by building rather than wait.
- **Before launch.** Delivery goes ahead alongside it, but the epic isn't released to users until it is done. Baselines are gated here, because they must be taken before the product changes today's reporting.
- **Anytime.** Nothing waits for it, because its epic is already delivered, or its answer changes another epic. An answer that changes a delivered epic adds a delivery item.

Delivery items are the stories an engineer builds, one slice each: part of a roadmap epic being delivered, or a change to a delivered epic in spec.md. Where the epic stays high level, each delivery item says what exists today, exactly what to build and what not to, the test cases it makes pass, and when it is done. Every test case of a roadmap epic in delivery is covered by exactly one of them. Each has a kind:

- **Delivery.** A slice we build because the epic is being delivered, or a change to a delivered epic.
- **Probe.** A slice we ship because building it answers a question more cheaply or safely than discovery could. It says what it tests, and how the running product shows the answer.

## Priority

Score = (Stake × Odds) ÷ Effort, for every item. Stake (1–5) is how much of the epic's value rides on the item. For a discovery item or probe, it rides on the answer: the epic's Value when the answer could delete or rewrite it, less when it changes only part of it. For a delivery item, it rides on the slice: the epic's Value when the slice delivers what the epic is for, less when it builds only part of it. Odds (1–3) is how likely the item is to change what we or users do. For a discovery item or probe, it is how likely the answer is to change what we build, and for an assumption it is the assumption's Uncertainty. For a delivery item, it is 1, 2 or 3 for its epic's Confidence of 50%, 80% or 100%. Effort (1–5) is how long and how many people it takes to get the answer or build the slice, and is 5 for an item that has to wait for another epic to go live. Gate applies to discovery items only.

Highest score first. Ties go to an item that blocks another, then the item that can delete its epic, then the higher stake, then the lower effort. No item comes before one it is blocked by: an item that would sits directly below the last of its blockers. An item is ready when everything it is blocked by is done. The team works the list from the top, taking up as many ready items, discovery and delivery side by side, as it can at once. Engineers build and test on the copy of the product on NIPR before promoting a slice to Warp Core Secret.

| Item | Epic | Kind | Gate | Blocked by | Stake | Odds | Effort | Score | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Item 24 — Can the product detect and retry a failed publish? | Epic 13 — Know my report was published • Epic 14 — Get my report published even when publishing fails | Feasibility | Before delivery | nothing | 5 | 3 | 1 | 15.00 | • *Stake:* Epic 14 is rewritten and Epic 13 loses a state if not. Tests A14, *a failed publish can be detected and retried*. • *Odds:* A14's uncertainty. • *Effort:* the product team forces a failed publish on the copy of the product on NIPR, as Item 60 does for a failed submit, while the platform owners at Palantir answer the question they already have. |
| Item 3 — Does the time of incident have a default? | Epic 10 — Record a status change | Requirement | Anytime | nothing | 4 | 3 | 1 | 12.00 | • *Stake:* Epic 10's form and test cases change if it does, and a default of the current time would hide the recording delay in the product's data, which every measure of how up to date reports are rests on. Tests A23, *the time of incident has no default*, and A51, *the time of incident is the real one*. • *Odds:* many status changes in the product's data are recorded within a second or two of their time of incident, which a default of the current time would explain. • *Effort:* one question to the product owner, and a look at the product's own form. |
| Item 70 — Can every reporter send a problem, and what does it record? | Epic 24 — Tell the team that runs the product when something is wrong | Feasibility | Before delivery | nothing | 3 | 3 | 1 | 9.00 | • *Stake:* Items 51 and 52 build on the feedback tool, and if it refuses reporters, Epic 24 gains a fix before either, and faults in recording a status change don't reach the product team (see Epic 30, *Get a failed submission fixed without reporting it*). Tests A54, *every reporter can send a problem*. • *Odds:* A54's uncertainty: it already refuses one signed-in user. • *Effort:* the product team reads the form's parameters in Warp Core and sends a few problems on the test squad. |
| Item 58 — See the status of the unit released to allies | Epic 33 — See the status of units released to allies | Delivery | — | nothing | 3 | 3 | 1 | 9.00 | • *Stake:* the whole of Epic 33, which carries out the order releasing one unit to allies. • *Odds:* Epic 33's confidence is 100%, because the order names the unit. • *Effort:* one change to the unit's and the test squad's reportables, in data where the classification is kept as data and in code where it is set there. |
| Item 43 — Does every part built with code have an owner after handoff? | Epic 26 — Get the problems I report fixed after handoff | Feasibility | Before launch | nothing | 5 | 3 | 2 | 7.50 | • *Stake:* parts with no owner stop working after handoff, and the epics resting on them with them. The answer changes only who the escalation list names, so it gates Epic 26's launch, not its delivery. Tests A36, *every part built with code has an owner after handoff*. • *Odds:* A36's uncertainty: Rise8 recommends keeping the shared services and the parts built with code, leaving the team taking over what is built with low-code tools, but the product owner has not agreed. • *Effort:* a decision from the product owner on Rise8's recommendation, and agreement from the owner of each part Rise8 does not keep. |
| Item 44 — Why are reports submitted days to months after the incident? | Epic 20 — Get a draft from a system's own status • Epic 17 — See how long a draft has been waiting | Value | Before delivery | nothing | 4 | 3 | 2 | 6.00 | • *Stake:* Epic 20 is rescored or rewritten for the cause reporters name, Epic 17 is deleted if the call comes first, and a cause of recording delay that no epic fixes adds one. Tests A50, *the call comes first*, A51, *the time of incident is the real one*, and A52, *late recording is local*. • *Odds:* the product's data shows most of the wait comes before the status change is recorded, but not why, or how many reports wait longest. • *Effort:* a query of each report's recording delay in the product's data, and questions to reporters at several units. |
| Item 60 — What is left when submitting in one go fails? | Epic 28 — Report an incident's status changes together | Feasibility | Anytime | nothing | 2 | 3 | 1 | 6.00 | • *Stake:* Epic 28 gains a rule for what a failed submit in one go leaves, and a delivery item if the reporter is left stuck, but the epic stays. Tests A48, *a failed submit in one go can be retried*. • *Odds:* A48's uncertainty: nobody knows what is left today. • *Effort:* the product team forces one failed submit on the copy of the product on NIPR. |
| Item 62 — What does a reportable missing from the product cost? | Epic 23 — Report a new reportable without waiting for a release | Value | Before delivery | nothing | 5 | 2 | 2 | 5.00 | • *Stake:* Epic 23 is rescored down, or dropped if the product owner no longer needs it, if no change to a reportable must reach the product sooner than an engineer could make it after handoff. • *Odds:* changes are rare, but each command has its own status levels, so a unit moving to a new command's tactical control probably needs them in the product at once. • *Effort:* a question to the product owner, and questions to the reporters and watch officers of the units whose reportables changed most recently. |
| Item 59 — Can the end-to-end tests run in Warp Core Secret? | Epic 34 — Get changes to the product without waiting on manual testing | Feasibility | Anytime | nothing | 3 | 3 | 2 | 4.50 | • *Stake:* Epic 34 gains a delivery item that runs the tests where reporters use the product if they can, and its tests stay on NIPR only if not. Tests A45, *end-to-end tests can run in Warp Core Secret*. • *Odds:* A45's uncertainty: nobody has tried. • *Effort:* a small script on SIPR that opens a browser, then time carrying the tests' files and dependencies up from NIPR, because SIPR can't download them. |
| Item 30 — Do reporters keep restricted reportables out of normal channels? | Epic 9 — Show each reportable only to people cleared for it | Value | Anytime | nothing | 4 | 2 | 2 | 4.00 | • *Stake:* the product owner may drop Epic 9 if they don't. • *Odds:* only our belief. • *Effort:* questions to reporters at units with more than one classification. |
| Item 54 — Does the product team need the unit and page of each problem? | Epic 24 — Tell the team that runs the product when something is wrong | Requirement | Before launch | nothing | 2 | 2 | 1 | 4.00 | • *Stake:* the unit and page are cut from Epic 24 if not, and Item 51, *Report a problem with the unit and page it's about*, withdrawn or taken down, a small change to undo. Tests A40, *the product team needs the unit and page of each problem*. • *Odds:* A40's uncertainty. • *Effort:* the product team reads back the problems reported so far. |
| Item 9 — Do any optional report fields have rules? | Epic 1 — Report once, reach every subscriber | Requirement | Anytime | nothing | 2 | 2 | 1 | 4.00 | • *Stake:* Epic 1 gains a rule if so. Tests A22, *optional fields have no rules*. • *Odds:* A22's uncertainty. • *Effort:* one question to the product owner. |
| Item 12 — Must an invalidation be undoable? | Epic 11 — Invalidate a report whose status change was wrong | Requirement | Anytime | nothing | 2 | 2 | 1 | 4.00 | • *Stake:* a new roadmap epic if so. Tests A26, *an invalidation cannot be undone*. • *Odds:* A26's uncertainty. • *Effort:* one question to the product owner. |
| Item 19 — Can a SYSCAP reportable belong to an OPSCAP one? | Epic 19 — Link a status change to the change that caused it | Requirement | Before delivery | nothing | 2 | 2 | 1 | 4.00 | • *Stake:* Epic 19 is rewritten, and the glossary's model of reportables changes, if it can, but Epic 19's value is small. Tests A24, *a unit may have any number of reportables*. • *Odds:* A24's uncertainty. • *Effort:* one question to the product owner. |
| Item 15 — Do any systems report their own status? | Epic 20 — Get a draft from a system's own status | Feasibility | Before delivery | nothing | 3 | 2 | 2 | 3.00 | • *Stake:* Epic 20 is deleted if none does. Tests A12, *no system reports its own status*, and A47, *a system's own data can fill in report fields*. • *Odds:* A12's uncertainty. • *Effort:* a question to the product owner, and a search of Warp Core Secret with the platform owners for data that already holds any system's own status. |
| Item 63 — See my stale drafts above the list | Epic 27 — See the drafts I left waiting | Probe | — | nothing | 2 | 3 | 2 | 3.00 | • *Stake:* the whole of Epic 27, which is deleted if few drafts were stale before it went live. Tests Problem is real. • *Odds:* only our belief that drafts wait because they are buried. • *Effort:* a small view built with low-code tools, and counts from the product's data before and after it goes live. |
| Item 61 — Did commands need the reports that arrived late? | Epic 27 — See the drafts I left waiting • Epic 20 — Get a draft from a system's own status | Value | Anytime | Item 44, Item 63 | 4 | 3 | 3 | 4.00 | • *Stake:* Epics 27 and 20 are worth only the late reports they remove, and are rescored down if commands didn't need those reports sooner, but neither is deleted. Tests A53, *the late reports are the ones commands need*. • *Odds:* A53's uncertainty: a report can be late because its change mattered little, or be the one a command needed. • *Effort:* questions to watch officers at several commands, once Item 44, *Why are reports submitted days to months after the incident?*, and Item 63, *See my stale drafts above the list*, have their lists of late reports. |
| Item 65 — Find the Warp Core resource behind anything on a unit page | Epic 26 — Get the problems I report fixed after handoff | Delivery | — | nothing | 3 | 2 | 2 | 3.00 | • *Stake:* the map every fix after handoff starts from, and Item 66, *Find the fix for a reported problem from its notification*, points at it. • *Odds:* Epic 26's confidence is 80%. • *Effort:* one entry per thing on a unit page, written with Warp Core's own tools. |
| Item 14 — Do systems' own status changes reach the dataset late, or not at all? | Epic 20 — Get a draft from a system's own status | Value | Before delivery | Item 15 | 3 | 3 | 3 | 3.00 | • *Stake:* Epic 20 is deleted if they reach it promptly. • *Odds:* only our belief. • *Effort:* a comparison, in Warp Core Secret, of each system's own data with the published dataset, only once Item 15, *Do any systems report their own status?*, finds that data. |
| Item 23 — Do reporters call to check a report went through? | Epic 13 — Know my report was published | Value | Before delivery | nothing | 3 | 3 | 3 | 3.00 | • *Stake:* Epic 13 is deleted if not. • *Odds:* only our belief. • *Effort:* Epic 1, *Report once, reach every subscriber*, is live, so a count of duplicate reports in the published dataset, and questions to reporters and commands about calls to check. |
| Item 64 — Be warned before I classify a report lower than its reportable | Epic 29 — Warn me before I classify a report lower than its reportable | Probe | — | nothing | 2 | 3 | 2 | 3.00 | • *Stake:* the whole of Epic 29, which is deleted if no report was classified lower by mistake. Tests Problem is real. • *Odds:* nobody knows why a report would be classified lower on purpose. • *Effort:* a warning on the draft built with low-code tools, and counts from the published dataset before and after it goes live. |
| Item 17 — Does any subscriber need to see which reports share an incident? | Epic 19 — Link a status change to the change that caused it | Value | Before delivery | nothing | 2 | 3 | 2 | 3.00 | • *Stake:* Epic 19 is deleted if no subscriber does, and its value is small, because subscribers haven't asked for reports to be grouped. • *Odds:* only our belief. • *Effort:* questions to watch officers and other subscribers, and a count of status reasons in the published dataset, now that Epic 1, *Report once, reach every subscriber*, is live. |
| Item 16 — Can a system be connected without code? | Epic 20 — Get a draft from a system's own status | Feasibility | Before delivery | Item 15 | 3 | 3 | 3 | 3.00 | • *Stake:* Epic 20's complexity rises, and it shrinks to the systems that can be connected, if not. Tests A34, *systems can be connected without code*. • *Odds:* A34's uncertainty. • *Effort:* a question to the platform owners for each system that Item 15, *Do any systems report their own status?*, finds, so it waits for Item 15. |
| Item 53 — Does the product team see an in-app notification in time? | Epic 24 — Tell the team that runs the product when something is wrong | Feasibility | Before launch | nothing | 2 | 3 | 2 | 3.00 | • *Stake:* Epic 24 gains a notification outside the product if not, a small change. Tests A39, *the product team sees in-app notifications in time*. • *Odds:* A39's uncertainty. • *Effort:* the feedback tool's records against the product team's own, and a question to the team taking over once it is named. |
| Item 71 — Does a field added on SECRET break the dataset on TOP SECRET? | Epic 21 — Say why I invalidated a report • Epic 19 — Link a status change to the change that caused it | Feasibility | Before delivery | nothing | 2 | 3 | 2 | 3.00 | • *Stake:* Epics 21 and 19 each add a field to the published dataset, and gain a deployment order across the two networks if the field breaks the dataset on TOP SECRET, but neither is deleted. No command relies on the dataset on TOP SECRET today, so the stake rises only if a customer that works there, not yet confirmed, joins. Tests A55, *a field added on SECRET reaches TOP SECRET*. • *Odds:* A55's uncertainty: the product team has an open concern that it breaks, but hasn't seen what happens. • *Effort:* a question to the platform owners at Palantir, who already have one from Item 24, *Can the product detect and retry a failed publish?* |
| Item 66 — Find the fix for a reported problem from its notification | Epic 26 — Get the problems I report fixed after handoff | Delivery | — | Item 65 | 4 | 2 | 3 | 2.67 | • *Stake:* the triage guide and escalation list are most of what lets the team taking over fix problems without Rise8. • *Odds:* Epic 26's confidence is 80%. • *Effort:* an entry for each kind of problem reported so far, an escalation list, and a link from each notification. |
| Item 4 — Do false positives reach the commands? | Epic 7 — Hold a status change until it's confirmed | Value | Anytime | nothing | 4 | 2 | 3 | 2.67 | • *Stake:* Epic 7 may drop drafts altogether if not. • *Odds:* the product owner has described the flooding, but it hasn't been counted. • *Effort:* counting a sample period of units' records, and questions to watch officers. |
| Item 41 — Is the team taking over cleared for every reportable? | Epic 23 — Report a new reportable without waiting for a release • Epic 26 — Get the problems I report fixed after handoff | Feasibility | Before launch | nothing | 5 | 2 | 5 | 2.00 | • *Stake:* restricted reportables cannot be kept up to date after handoff if not, and Item 67, *Give the team taking over the access it needs*, waits for it. Tests A30, *the team taking over is cleared for every reportable*. • *Odds:* A30's uncertainty: Rise8, the product team until handoff, is cleared for every reportable, so only the team taking over is in doubt. • *Effort:* nothing can be compared until the product owner names the team taking over, which they have not yet done. |
| Item 67 — Give the team taking over the access it needs | Epic 26 — Get the problems I report fixed after handoff | Delivery | — | Item 41 | 3 | 2 | 2 | 3.00 | • *Stake:* without access, the team taking over can fix nothing once Rise8 leaves. • *Odds:* Epic 26's confidence is 80%. • *Effort:* granting permissions, markings and notifications with Warp Core's and the identity service's own tools, once the team is named and Item 41 is done. |
| Item 52 — See what became of each problem I reported | Epic 24 — Tell the team that runs the product when something is wrong | Probe | — | Item 70 | 2 | 2 | 2 | 2.00 | • *Stake:* the reporter's list is cut from Epic 24 if reporters don't open it, and Items 68 and 69 build on each problem's state. Tests A41, *reporters need to see what became of a problem*. • *Odds:* A41's uncertainty. • *Effort:* a state on each problem and a list for its reporter, built with low-code tools, and a count of follow-up questions from the product team's records. |
| Item 69 — Get a missing reportable added from the triage guide after handoff | Epic 26 — Get the problems I report fixed after handoff | Delivery | — | Item 52, Item 66, Item 62 | 2 | 2 | 1 | 4.00 | • *Stake:* one kind of problem, a missing reportable, though it is the one the feedback tool's problems use as their example. • *Odds:* Epic 26's confidence is 80%. • *Effort:* one guide entry pointing at Epic 23's form, once that form is built. |
| Item 68 — Get each problem fixed with Rise8 during the handover period | Epic 26 — Get the problems I report fixed after handoff | Delivery | — | Item 52, Item 66 | 3 | 2 | 2 | 3.00 | • *Stake:* the handover period is how the team taking over learns each kind of fix, and 26.V1 to 26.V3 count what it records. • *Odds:* Epic 26's confidence is 80%. • *Effort:* two fields on each fix, a reopen action, and guide entries added as fixes are made. |
| Item 26 — Do subscribers call about invalidated reports? | Epic 21 — Say why I invalidated a report | Value | Before delivery | nothing | 2 | 3 | 3 | 2.00 | • *Stake:* Epic 21 is deleted if not. • *Odds:* only our belief. • *Effort:* Epic 11, *Invalidate a report whose status change was wrong*, is live, so questions to the units that invalidated a report, found in the product's data. |
| Item 40 — Can the team taking over add a reportable without code? | Epic 23 — Report a new reportable without waiting for a release | Feasibility | Before delivery | nothing | 5 | 2 | 5 | 2.00 | • *Stake:* the product falls behind the units after handoff if not. Tests A29, *the team taking over uses only low-code tools*. • *Odds:* A29's uncertainty. • *Effort:* a test copy of the product and the team taking over, before handoff, and nothing can start until the product owner names that team, which they have not yet done. |
| Item 28 — Do subscribers need to know who may submit? | Epic 6 — Change only the units I have permission for | Value | Anytime | nothing | 4 | 1 | 2 | 2.00 | • *Stake:* the product owner may cut Epic 6 back to the identity service's own check if not. • *Odds:* a permission check is almost certainly needed either way. • *Effort:* questions to watch officers, and a count from the identity service's owners. |
| Item 13 — Do wrong reports get fixed by follow-up messages? | Epic 8 — Correct a report I got wrong | Value | Anytime | nothing | 3 | 2 | 3 | 2.00 | • *Stake:* the product owner may leave corrections to invalidation if they are rare. • *Odds:* only our belief. • *Effort:* counting a sample period of units' messages, and questions to watch officers. |
| Item 8 — Are required fields needed only to submit? | Epic 1 — Report once, reach every subscriber | Requirement | Anytime | nothing | 1 | 2 | 1 | 2.00 | • *Stake:* Epic 1 asks for the fields earlier if not. Tests A13, *required fields are needed only to submit*. • *Odds:* A13's uncertainty. • *Effort:* one question to the product owner. |
| Item 10 — Should the ETRO be offered at FMC? | Epic 1 — Report once, reach every subscriber | Requirement | Anytime | nothing | 1 | 2 | 1 | 2.00 | • *Stake:* one test case of Epic 1 changes if not. Tests A28, *the ETRO is optional at FMC*. • *Odds:* A28's uncertainty. • *Effort:* one question to the product owner. |
| Item 6 — Do reporters send the same status more than once? | Epic 1 — Report once, reach every subscriber | Value | Anytime | nothing | 5 | 1 | 3 | 1.67 | • *Stake:* Epic 1 is the product. • *Odds:* the product owner has described the re-sending, so the answer is unlikely to change the epic, but it gives 1.V1 and 1.V2, the epic's *Outcome reached* cases, their baselines. • *Effort:* counting a sample period of units' email and chat records. |
| Item 21 — Do reporters misjudge the time since an incident? | Epic 17 — See how long a draft has been waiting | Value | Before delivery | nothing | 1 | 3 | 2 | 1.50 | • *Stake:* Epic 17 is deleted if they don't, but it moves no part of the vision, so little rides on it. • *Odds:* only our belief. • *Effort:* questions to reporters at several units. |
| Item 20 — Do reporters get stuck on a locked draft field? | Epic 18 — Show me how to fix a wrong status change on a draft | Value | Before delivery | nothing | 1 | 3 | 2 | 1.50 | • *Stake:* Epic 18 is deleted if not. • *Odds:* only our belief. • *Effort:* Epic 7, *Hold a status change until it's confirmed*, is live, so the product team's own records of requests for help, and questions to reporters. |
| Item 27 — Can watch officers tell why a report was invalidated? | Epic 21 — Say why I invalidated a report | Requirement | Before delivery | nothing | 2 | 2 | 3 | 1.33 | • *Stake:* Epic 21 is deleted if they can. Tests A25, *invalidating needs no reason*. • *Odds:* A25's uncertainty. • *Effort:* Epic 11, *Invalidate a report whose status change was wrong*, is live, so questions to watch officers at several commands about the reports invalidated so far. |
| Item 1 — Do reporters send statuses a reportable can't have? | Epic 10 — Record a status change | Value | Anytime | nothing | 3 | 1 | 3 | 1.00 | • *Stake:* gives 10.V1, the epic's *Outcome reached* case, its baseline. • *Odds:* the output is kept whatever the answer. • *Effort:* counting a sample period of units' records. |
| Item 11 — Do wrong reports make reporters message subscribers? | Epic 11 — Invalidate a report whose status change was wrong | Value | Anytime | nothing | 3 | 1 | 3 | 1.00 | • *Stake:* gives 11.V1, the epic's *Outcome reached* case, its baseline. • *Odds:* the output is kept whatever the answer, because a wrong status change has no other fix. • *Effort:* counting a sample period of units' records. |
| Item 51 — Report a problem with the unit and page it's about | Epic 24 — Tell the team that runs the product when something is wrong | Delivery | — | Item 70 | 1 | 1 | 1 | 1.00 | • *Stake:* the unit and page save the product team a question, a small part of Epic 24. Item 54, *Does the product team need the unit and page of each problem?*, tests whether they are needed. • *Odds:* Epic 24's confidence is 50%. • *Effort:* two fields the product fills in from where the form was opened. |

---

## Item 24 — Can the product detect and retry a failed publish?

**Epic** Epics 13 and 14 — Know my report was published, Get my report published even when publishing fails · **Kind** Feasibility · **For** unit reporter · **Tests** A14, *a failed publish can be detected and retried* · **Gate** Before delivery · **Blocked by** nothing

**We believe** the product can tell when publishing a report from the private dataset to the published dataset fails, retry it, and notify the product team.

**To find out** the product team, on the copy of the product on NIPR with placeholder data, makes publishing a report to the published dataset fail, and looks at whether the product can tell it failed, retry it and notify the product team. The copy on NIPR may not fail the way Warp Core Secret does, so we also ask the platform owners, who already have the question, whether Warp Core Secret behaves the same.

**We'll know** when the product can on NIPR, and the platform owners confirm Warp Core Secret behaves the same. Close A14 as confirmed.

**If not** close A14 as disproved, rewrite Epic 14 around what the platform does give, and drop Epic 13's "Not published yet" state.

---

## Item 3 — Does the time of incident have a default?

**Epic** Epic 10 — Record a status change · **Kind** Requirement · **For** unit reporter · **Tests** A23, *the time of incident has no default*, and A51, *the time of incident is the real one* · **Gate** Anytime · **Blocked by** nothing

**We believe** a status change cannot be recorded until the reporter has chosen both a status and a time of incident, and that the time of incident they choose is when the status actually changed. Yet many status changes in the product's data are recorded within a second or two of their time of incident.

**To find out** we ask the product owner whether the governing reporting instruction gives the time of incident a default, or lets it be left blank, and the product team checks whether the product's form fills it in with the current time.

**We'll know** when neither the instruction nor the form gives it a default. Close A23 as confirmed. A51 stays open for Item 44, *Why are reports submitted days to months after the incident?*, which asks reporters.

**If not** close A23 as disproved, and rewrite Epic 10 and its test cases for the default. If the form fills in the current time, the recording delays in the product's data understate how late reports are, so close A51 as disproved and tell Item 44 before it takes its counts.

---

## Item 70 — Can every reporter send a problem, and what does it record?

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Feasibility · **For** unit reporter · **Tests** A54, *every reporter can send a problem* · **Gate** Before delivery · **Blocked by** nothing

**We believe** every signed-in reporter can send a problem through the feedback tool's "Report Issue", and that it records the details they type with the reporter and the time, and notifies the product team in the product. But it refuses at least one signed-in user of the product team: it shows "The values for these parameters are invalid: Group", and doesn't say what to change. We don't know what the Group parameter is, or whether reporters meet the same refusal.

**To find out** before Item 51, *Report a problem with the unit and page it's about*, and Item 52, *See what became of each problem I reported*, are built, the product team finds the Group parameter in the feedback tool's form in Warp Core Secret, what value it expects and where that value comes from, and compares it with the groups the refused user holds in the shared identity service. They send a problem through "Report Issue" on the test squad as that user, as a user with unit permission for it and as one without, and read back what each records and how the product team is notified. They also count the problems recorded since the feedback tool went live, and when the last one was.

**We'll know** when every signed-in user can send a problem, and we know what it records. Close A54 as confirmed, and correct the glossary's *Feedback tool* entry, and the context of Items 51 and 52, to what it records.

**If not** close A54 as disproved. Add to Epic 24 a test case for the users it refuses, and a delivery item that lets them send a problem, ahead of Items 51 and 52, which it then blocks. If the cause is in the shared identity service, tell its owners, as Item 43, *Does every part built with code have an owner after handoff?*, asks.

---

## Item 58 — See the status of the unit released to allies

**Epic** Epic 33 — See the status of units released to allies · **Kind** Delivery · **For** watch officer · **Covers** 33.1, 33.3–33.8 · **Blocked by** nothing

**As a** watch officer at an allied stakeholder, **I want** every status change of the unit the order names classified SECRET with the REL TO FVEY caveat, **so that** I read them in my own products from the published dataset.

**Context**
Every reportable of two units is classified SECRET with the NOFORN caveat. Each status change has its reportable's classification (see Epic 10, *Record a status change*), and the product hides a reportable, its status changes and its reports from anyone not allowed to see their classification (see Epic 9, *Show each reportable only to people cleared for it*), so allied stakeholders see nothing of the two units. Reporters cannot change a reportable's classification (Epic 9's case 9.4, *a reportable's classification cannot be edited*). The order names only one of the two units, and this slice changes it for that unit. It cannot be released with no caveat, so it is classified SECRET with the REL TO FVEY caveat, as the product team did before for other units whose reports allies could not read. The other unit is not released and keeps the NOFORN caveat, so afterwards every real unit's reportables are SECRET with the REL TO FVEY caveat except that unit's. The slice changes the test squad's reportables the same way, so a problem an allied stakeholder has with a unit's status can be replicated on it. The order covers every status change the released unit has recorded, earlier ones included, but not their reports, which can be at any classification (found by Item 57, *Does the order release what the two units reported before it?*). Letting the product team change a reportable's classification through a form, without code, is Epic 23, *Report a new reportable without waiting for a release*.

**We ship**
- Every reportable of the unit the order names is changed from SECRET with the NOFORN caveat to SECRET with the REL TO FVEY caveat. No other real unit's reportables change, and the other unit with the NOFORN caveat keeps it.
- Every reportable of the test squad is changed the same way. Nothing else about the test squad changes, and it stays open only to the product team.
- Every status change of those reportables takes the new classification, those recorded before the change and those still waiting as drafts included.
- Every report keeps the classification its reporter gave it, and no version is changed.
- Reporters still set each new report's classification. A report classified SECRET with the REL TO FVEY caveat is shown in full to allied stakeholders. A report still carrying the NOFORN caveat shows them its reportable and status change but not its report fields.
- Only the product team makes the change. It is made with Warp Core's low-code tools where the classification is kept as data. Where it is set in code today, Rise8 changes it there, because the order can't wait for Epic 23.

**Out of scope**
- Changing any report's classification: nothing, because the order leaves reports as they are.
- A form to change a reportable's classification without code: Epic 23.
- The other unit with the NOFORN caveat: nothing, because the order does not name it, so it stays hidden from allied stakeholders.
- Any other real unit: nothing, because every other one is already SECRET with the REL TO FVEY caveat.

**Test cases**
Copied from Epic 33. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 33.1 | Success | Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A | The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat | A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's |
| 33.3 | Failure | Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat | The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset | They see System 1 and its status change, but not the report fields |
| 33.4 | In progress | A draft for Unit A's System 1 was recorded before the change | The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat | Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields |
| 33.5 | Empty | Unit A's System 2 has never had a status change | The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset | There is no status change or report of System 2 for them to see |
| 33.6 | Success | Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat | The product team changes System 1 to SECRET with the REL TO FVEY caveat | Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's current status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields |
| 33.7 | Success | The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat | The product team changes System 9 to SECRET with the REL TO FVEY caveat | System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team |
| 33.8 | Success | Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B | The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat | System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees nothing of Unit B |

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In Secret production, every reportable of the released unit and of the test squad shows SECRET with the REL TO FVEY caveat, and the other unit's reportables still carry the NOFORN caveat, the only ones that do. The released unit's earlier status changes show SECRET with the REL TO FVEY caveat, its reports keep their classification, and the test squad is still open only to the product team.
- An allied stakeholder confirms they see the next status change the released unit publishes, and still see nothing of the other unit.

---

## Item 43 — Does every part built with code have an owner after handoff?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A36, *every part built with code has an owner after handoff* · **Gate** Before launch · **Blocked by** nothing

**We believe** every part of the product that the product team cannot change without code has an owner who will fix it after handoff. Rise8 recommends that it keeps the shared services and every part built with code, and that the team taking over maintains only what is built with Warp Core's low-code tools. The product owner has not agreed to this yet. A part Rise8 does not keep needs an owner outside Rise8, such as the platform owners or the owners of the shared identity service.

**To find out** before handoff, we put Rise8's recommendation to the product owner, and record who owns each part of the product built with code: Rise8, where the product owner agrees it keeps the part, or else a named owner, whom we ask to agree to fix it. The parts include the live permission check of Epic 6, *Change only the units I have permission for*, including who creates the groups and permissions an update to the shared identity service expects, as Rise8 did in summer 2026 while several units could not report for a day or two, the failure notifications of Epic 30, *Get a failed submission fixed without reporting it*, the activity dashboards of Epic 31, *Keep reports reaching my command's network*, if they are built with code, and the end-to-end tests of Epic 34, *Get changes to the product without waiting on manual testing*.

**We'll know** when every part has an owner who agrees, Rise8 or another. Close A36 as confirmed, and if Rise8 keeps any part, correct the glossary's *Product team* entry to say which.

**If not** close A36 as disproved, and take each part with no owner to the product owner, to rebuild with low-code tools or keep Rise8 on for it. Either way, the escalation list from Item 66, *Find the fix for a reported problem from its notification*, names only owners who agreed.

---

## Item 44 — Why are reports submitted days to months after the incident?

**Epic** Epic 20 — Get a draft from a system's own status • Epic 17 — See how long a draft has been waiting · **Kind** Value · **For** unit reporter · **Tests** A50, *the call comes first*, A51, *the time of incident is the real one*, and A52, *late recording is local* · **Gate** Before delivery · **Blocked by** nothing

**We believe** reports reach the published dataset long after the incident because their status change is recorded late. In the product's data from March to July 2026, each unit's median recording delay was typically about 10 minutes, and over an hour in 18 of 108 unit-months, at a few units that recur from month to month. Once a status change was recorded, the typical draft was submitted within about 2 minutes, and publishing took no measurable time. Those are medians, so they hide the reports that waited longest. We believe recording waits because the reporter calls the command with tactical control first (see A50), that the time of incident reporters give is the real one (see A51), and that a few units cause most of the long delays (see A52). Whether drafts then wait because they are buried is Item 63, *See my stale drafts above the list*, a probe for Epic 27, *See the drafts I left waiting*.

**To find out** before Epic 20's delivery starts, we take each report's recording delay from the product's data over the sample period, and count, by unit, those over an hour, a day and a week. Then we ask reporters at the units with the longest recording delays what happened between the incident and recording the change, whether they called the command first, and whether the time of incident they gave is the real one.

**We'll know** when reporters name the cause of each long recording delay. That closes A50, A51 and A52, and says which epic fixes each cause. If the call comes first, no draft exists while the reporter times the call, so delete Epic 17. The late reports it lists are what Item 61, *Did commands need the reports that arrived late?*, asks watch officers about.

**If not** if recording waits for another reason, such as the fault being fixed first or nobody being free to type it, rescore Epic 20 for it, and add an epic to the roadmap for a cause no epic fixes. If reporters give the time they record as the time of incident, close A51 as disproved, and tell the product owner that the product's data understates how late reports are. If the long delays sit with a few units only, ask the product owner whether they are better fixed with those units than in the product.

---

## Item 60 — What is left when submitting in one go fails?

**Epic** Epic 28 — Report an incident's status changes together · **Kind** Feasibility · **For** unit reporter · **Tests** A48, *a failed submit in one go can be retried* · **Gate** Anytime · **Blocked by** nothing

**We believe** that when a reporter records status changes and submits their reports in one go, and submitting fails after the status changes are saved, the reporter can still submit those reports, or nothing is left saved and they record them again.

**To find out** the product team, on the copy of the product on NIPR with placeholder data, records two status changes and submits their reports in one go, makes submitting fail after the status changes are saved, and looks at what the unit page offers the reporter and what the private dataset holds.

**We'll know** when the reporter can submit the reports again, or the private dataset holds no status change from the failed attempt. Close A48 as confirmed, and add to Epic 28's output and test cases what a failed submit in one go leaves.

**If not** close A48 as disproved, ask the product owner what the reporter should be left with, such as a draft for each status change, and add a delivery item to Epic 28 for it.

---

## Item 62 — What does a reportable missing from the product cost?

**Epic** Epic 23 — Report a new reportable without waiting for a release · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** changes to units' reportables are rare, but some must reach the product when they happen, such as the status levels a new command sets when it takes tactical control of a unit. Until the product has them, the reporter reports those reportables the old way, and subscribers reading the published dataset find a reportable missing, or a status in levels the command no longer uses, and call the unit. After handoff, with no engineer on the product team, the wait could last until one is found (see A29, *the team taking over uses only low-code tools*).

**To find out** before Epic 23 is delivered, we ask the product owner which changes to a unit's reportables must reach the product, and by when. We ask the reporters and watch officers of the units whose reportables changed most recently how they reported and read those reportables during the days the product lacked them.

**We'll know** when some changes must reach the product sooner than an engineer could make them after handoff, or reporters reported outside the product and watch officers called the unit while it lacked them. How they reported during that wait is the baseline for 23.V1, the epic's *Outcome reached* case.

**If not** rescore Epic 23 down to the changes that must reach the product, and ask the product owner whether it is still needed.

---

## Item 59 — Can the end-to-end tests run in Warp Core Secret?

**Epic** Epic 34 — Get changes to the product without waiting on manual testing · **Kind** Feasibility · **For** unit reporter · **Tests** A45, *end-to-end tests can run in Warp Core Secret* · **Gate** Anytime · **Blocked by** nothing

**We believe** the end-to-end tests that run on the copy of the product on NIPR can also run against the product in Warp Core Secret, where reporters use it.

**To find out** the product team tries it on SIPR. First a small script checks whether a browser can be opened there to drive the product. If it can, we carry the tests' files and dependencies up from NIPR, because SIPR can't download them as NIPR can, and try a run in Warp Core Secret, with placeholder data kept out of reporters' units.

**We'll know** when a run checks the covered workflows in Warp Core Secret without touching real status data. Close A45 as confirmed, and add a delivery item to run the tests there.

**If not** close A45 as disproved, whether the script can't open a browser or the dependencies can't be brought up. The covered workflows stay checked only on NIPR, as Epic 34's output says, and we ask the product owner whether a change should be checked by hand in Warp Core Secret before it reaches reporters.

---

## Item 30 — Do reporters keep restricted reportables out of normal channels?

**Epic** Epic 9 — Show each reportable only to people cleared for it · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters keep their more restricted reportables out of their normal channels and report them some other way.

**To find out** we ask reporters at units whose reportables have more than one classification which reportables they reported outside their normal channels, before the product was in use, because of their classification.

**We'll know** when some are. Those reportables are the baseline for 9.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether Epic 9 is still needed, since reporters then report restricted reportables through their normal channels anyway.

**If not** ask the product owner whether Epic 9 is still needed.

---

## Item 54 — Does the product team need the unit and page of each problem?

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Requirement · **For** unit reporter · **Tests** A40, *the product team needs the unit and page of each problem* · **Gate** Before launch · **Blocked by** nothing

**We believe** the product team cannot find the cause of many problems sent through the feedback tool without knowing which unit and page they came from, so they have to ask the reporter.

**To find out** before Item 51, *Report a problem with the unit and page it's about*, goes live, the product team reads back the problems reported so far and counts those it had to ask the reporter about, to find the unit or page.

**We'll know** when some needed it. Close A40 as confirmed.

**If not** close A40 as disproved, and cut the unit and page from Epic 24's output. If Item 51 isn't built yet, withdraw it, and move case 24.3, *a problem with no description is refused*, to a delivery item of its own. If it is, take the unit and page off the problem's record, which changes nothing in the published dataset.

---

## Item 9 — Do any optional report fields have rules?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Requirement · **For** unit reporter · **Tests** A22, *optional fields have no rules* · **Gate** Anytime · **Blocked by** nothing

**We believe** optional report fields have no rules of their own. Any of them may be left empty at any status.

**To find out** we ask the product owner whether any optional report field becomes required at some status or for some reportable.

**We'll know** when none does. Close A22 as confirmed.

**If not** close A22 as disproved, and add the rule and a test case for it to Epic 1.

---

## Item 12 — Must an invalidation be undoable?

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Requirement · **For** unit reporter · **Tests** A26, *an invalidation cannot be undone* · **Gate** Anytime · **Blocked by** nothing

**We believe** an invalidated report cannot be corrected or restored. A reporter who invalidates one by mistake records and submits a new status change.

**To find out** we ask the product owner whether reporters must be able to undo an invalidation, given that Epic 11 asks them to confirm first (case 11.4).

**We'll know** when they needn't. Close A26 as confirmed.

**If not** close A26 as disproved, and add an epic to the roadmap for undoing an invalidation.

---

## Item 19 — Can a SYSCAP reportable belong to an OPSCAP one?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Requirement · **For** unit reporter · **Tests** A24, *a unit may have any number of reportables* · **Gate** Before delivery · **Blocked by** nothing

**We believe** a unit may have any number of OPSCAP and SYSCAP reportables, including none of either, and none belongs to another.

**To find out** we ask the product owner whether a SYSCAP reportable can belong to an OPSCAP one, and whether every unit has exactly one OPSCAP reportable.

**We'll know** when neither is true. Close A24 as confirmed.

**If not** close A24 as disproved, change the glossary's reportables, and rewrite Epic 19 so the link comes from which OPSCAP reportable a SYSCAP one belongs to.

---

## Item 15 — Do any systems report their own status?

**Epic** Epic 20 — Get a draft from a system's own status · **Kind** Feasibility · **For** unit reporter · **Tests** A12, *no system reports its own status*, and A47, *a system's own data can fill in report fields* · **Gate** Before delivery · **Blocked by** nothing

**We believe** no system sends a machine-readable signal of its own status, such as a fault or health message, that the product could receive, and that none is already kept in Warp Core Secret. Every status change reaches the product because the reporter notices it and records it. If one does, we believe its data holds more than the status, such as a description of the fault, that could fill in report fields.

**To find out** we ask the product owner which of the systems on their list of each unit's systems report their own status. With the platform owners, the product team searches Warp Core Secret for datasets that already hold any system's own status, faults or health messages. For each one found, we note which reportable it matches and which report fields its data could fill in, and ask the product owner whether each match is right.

**We'll know** when no system reports its own status and no dataset holds it. Close A12 as confirmed, withdraw A47, and delete Epic 20.

**If not** close A12 as disproved, and close A47 as confirmed or disproved by what the data holds, removing case 20.6, *a report field is filled in from the system's data*, and the output's prefilled fields if it holds none. Rescore Epic 20 for the systems found, and do Item 14, *Do systems' own status changes reach the dataset late, or not at all?*, and Item 16, *Can a system be connected without code?*, for them.

---

## Item 63 — See my stale drafts above the list

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Probe · **For** unit reporter · **Covers** 27.1–27.7 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** my unit's stale drafts shown above its list of drafts, oldest first, and counted while the list is collapsed, **so that** I submit or dismiss each one instead of losing it under newer drafts.

**Context**
Recording a status change drafts a report (see Epic 7, *Hold a status change until it's confirmed*), and the unit page lists drafts newest first, in a list that can be collapsed, so a draft left waiting sinks under newer ones. The product already records who recorded each status change, and who submitted or dismissed each draft, and when (Epic 6's case 6.1, *each allowed change is recorded with the user and when*), so how long each draft waited can be counted from the product's data, before and after this slice. This slice builds the whole of Epic 27 as a probe. Whether old drafts wait because they are buried is only our belief, and showing them to reporters answers it more cheaply than asking about each one, with a view that can be taken down again. Whether commands needed the late reports sooner is Item 61, *Did commands need the reports that arrived late?*. Why status changes are recorded late, which holds up most reports, is Item 44, *Why are reports submitted days to months after the incident?*, for Epic 20, *Get a draft from a system's own status*.

**We ship**
- A draft is stale once it has waited unsubmitted for more than 5 minutes, the time the product owner set for the glossary's *Stale draft*, because in the product's data the typical draft is submitted within about 2 minutes of its status change.
- The unit page shows the unit's stale drafts above its list of drafts, oldest first. The list itself stays newest first, and a draft that is not yet stale is shown only in the list.
- While the list is collapsed, it still shows how many stale drafts the unit has. With none, nothing is shown above the list, and the collapsed list shows no count.
- A stale draft that is submitted or dismissed is no longer shown or counted as stale. Submitting and dismissing work as they do today.
- Only drafts the user may see are shown or counted (see Epic 9, *Show each reportable only to people cleared for it*).
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Notifying anyone of a stale draft: nothing, because flagging overdue status is subscribers' to build (see *What subscribers build* in spec.md).
- Recording status changes sooner after the incident: Item 44 asks why they are late, and its answer decides which epic, if any, changes that.

**Test cases**
Copied from Epic 27. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 27.1 | Success | Unit A has a stale draft for System 1 and a newer draft for System 2 | The reporter opens Unit A's page | The System 1 draft is shown above the list as stale, and the list still shows System 2 first |
| 27.2 | Success | Unit A has three stale drafts, and its list of drafts is collapsed | The reporter opens Unit A's page | The collapsed list says three drafts are stale |
| 27.3 | In progress | A draft for System 1 has not yet waited long enough to be stale | The reporter opens Unit A's page | It is shown only in the list, not as stale |
| 27.4 | Failure | Unit A has a stale draft for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification | They open Unit A's page | The System 3 draft is neither shown nor counted |
| 27.5 | Success | Unit A has a stale draft for System 1 | The reporter submits it | The report is published, and the draft is no longer shown or counted as stale |
| 27.6 | Reverted | Unit A has a stale draft for System 1 | The reporter dismisses it | Nothing is published, and the draft is no longer shown or counted as stale |
| 27.7 | Empty | Unit A has drafts, none of them stale | The reporter opens Unit A's page | Nothing is shown above the list, and the collapsed list shows no stale count |

**We believe** reporters leave old drafts waiting because each new draft buries them under newer ones, in a list that can be collapsed, not because they mean to.

**To find out** before it goes live, we count from the product's data, by unit, the reports submitted over the sample period after their draft became stale, and the drafts that are stale on the day it goes live. Once it is live, we count the same over the sample period, and ask the reporter of each draft that stays stale, or is submitted stale, why it waited.

**We'll know** when reporters submit or dismiss the stale drafts once they see them, and fewer drafts wait. That confirms the problem, and the counts before it went live are the baselines for 27.V1 and 27.V2, Epic 27's *Outcome reached* cases.

**If not** if few drafts were stale before it went live, take the view down and delete Epic 27. If reporters say stale drafts wait for another reason, such as report fields that aren't known until later, rewrite Epic 27 for that reason with the product owner.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a unit page with a stale draft shows it above the list, and its collapsed list shows the count.
- The baselines are counted from the product's data before it goes live.

---

## Item 61 — Did commands need the reports that arrived late?

**Epic** Epic 27 — See the drafts I left waiting • Epic 20 — Get a draft from a system's own status · **Kind** Value · **For** watch officer · **Tests** A53, *the late reports are the ones commands need* · **Gate** Anytime · **Blocked by** Item 44, *Why are reports submitted days to months after the incident?*, Item 63, *See my stale drafts above the list*

**We believe** most reports reach the published dataset within minutes, but the few that arrive hours or days after the incident include status changes a command needed to plan, task or brief. A high share of reports on time can then still leave a command deciding on an old status.

**To find out** once Item 44, *Why are reports submitted days to months after the incident?*, has its list of reports recorded late, and Item 63, *See my stale drafts above the list*, its list of reports submitted after their draft became stale, we ask watch officers at the commands those units report to, named by the product owner, which of those status changes they needed sooner, and how they learned of them.

**We'll know** when watch officers name late reports they needed sooner. Close A53 as confirmed, and judge Epics 27 and 20 by the late reports they remove, not by the share of reports on time.

**If not** close A53 as disproved, rescore Epics 27 and 20 down, and ask the product owner whether the typical time alone is enough to call the published dataset up to date.

---

## Item 65 — Find the Warp Core resource behind anything on a unit page

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.7 · **Blocked by** nothing

**As a** unit reporter, **I want** the team that runs the product to have a map from everything on a unit page to the Warp Core resource behind it, **so that** the problems I report get fixed after handoff by a team that didn't build the product.

**Context**
Rise8 built the product and knows which Warp Core resource lies behind each part of a unit page. The team taking over did not build it, and changes it only with Warp Core's low-code tools (see A29, *the team taking over uses only low-code tools*), so it has to find each problem's cause without asking Rise8. This slice writes the map. The triage guide and escalation list are Item 66, *Find the fix for a reported problem from its notification*, the team's access is Item 67, *Give the team taking over the access it needs*, and the handover period is Items 68 and 69, *Get each problem fixed with Rise8 during the handover period* and *Get a missing reportable added from the triage guide after handoff*.

**We ship**
- A map of the product, kept in Warp Core Secret next to it and written with Warp Core's own tools, so the product team can keep it up to date after handoff without code.
- An entry for everything a reporter sees on a unit page, such as its reportables and their current status, its drafts, its history and the feedback tool. Each entry names the Warp Core resource behind it, such as a dataset, pipeline, form or page, and says what that resource does.
- Each entry is kept as a record, so a test can check that nothing on a unit page lacks one.
- It describes resources, not status data, so it holds no reportable's status.

**Out of scope**
- The triage guide and escalation list: Item 66.
- Checking the map automatically each time the product changes: nothing in Epic 26 asks for it.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 26.7 | Success | Unit A's page shows its reportables, its drafts and the feedback tool | The product team looks each of them up in the map | Each has an entry naming the Warp Core resource behind it and what that resource does |

**Done when**
- An automated test for 26.7, citing its ID, fails against a stub map missing an entry and passes against the map, for Unit A's page on the copy of the product on NIPR.
- In Secret production, the map sits next to the product, and a member of the product team who didn't build a part finds the resource behind it from the map alone.

---

## Item 14 — Do systems' own status changes reach the dataset late, or not at all?

**Epic** Epic 20 — Get a draft from a system's own status · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** Item 15, *Do any systems report their own status?*

**We believe** a system's own status changes reach the published dataset hours or days after the system reported them, or never, because each waits for a reporter to notice it and type it in, report fields and all.

**To find out** once Item 15, *Do any systems report their own status?*, has found the systems whose own status is in Warp Core Secret, we compare each change in that data, over the sample period, with the reports published for the same reportable. We take the time from the system's change to the report's submission, and the share of the system's changes that no report followed.

**We'll know** when the product owner judges the delay, or the share never reported, large enough to cut. The time and the share are the baseline for 20.V1, the epic's *Outcome reached* case.

**If not** delete Epic 20 if the changes reach the dataset promptly. If most unreported changes are ones reporters rightly leave out, such as faults that don't change the status, rewrite Epic 20 with the product owner to draft only the changes that do.

---

## Item 23 — Do reporters call to check a report went through?

**Epic** Epic 13 — Know my report was published · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** after submitting, reporters cannot tell whether a report reached the published dataset, so they call a command to check or submit it again.

**To find out** now that Epic 1, *Report once, reach every subscriber*, is live, we count over the sample period the calls reporters make to commands to check that a report went through, and the reports in the published dataset submitted twice for the same reportable, status and time of incident.

**We'll know** when some are found. The counts are the baselines for 13.V1, the epic's *Outcome reached* case.

**If not** delete Epic 13.

---

## Item 64 — Be warned before I classify a report lower than its reportable

**Epic** Epic 29 — Warn me before I classify a report lower than its reportable · **Kind** Probe · **For** unit reporter · **Covers** 29.1–29.6 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** to be warned when I set a report's classification lower than its reportable's, **so that** I don't hide its status change from subscribers by mistake.

**Context**
A status change has its reportable's classification, and the reporter sets the report's own classification as one of the report fields. It may be lower than its reportable's, and then a subscriber allowed to see only the report's classification sees the report fields but not the status change (see the glossary's *Classification*). Nothing warns the reporter today. The published dataset holds each report's classification and its status change's, so the reports classified lower can be counted before and after this slice (case 29.2 asserts it). This slice builds the whole of Epic 29 as a probe. Nobody has named a reason to classify a report lower on purpose, and a warning the reporter may override shows whether they mean it more cheaply than asking about each report, and can be taken down again. It replaces Item 45, *Why would a report be classified lower than its reportable?*

**We ship**
- When the reporter sets a report classification lower than its reportable's, the draft warns that subscribers allowed to see only that classification will see the report text but not the status change. At the reportable's classification or higher, no warning is shown.
- When several drafts are submitted together with one classification (see Epic 28, *Report an incident's status changes together*), the warning names each draft whose reportable is classified higher.
- Raising the report classification to the reportable's removes the warning, and the draft keeps its other report fields.
- The reporter may still submit. The report is published with its own classification, and its status change keeps its reportable's.
- If the reportable's classification cannot be loaded, the draft says the classification could not be checked, and never shows it as safe.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Refusing a report classified lower than its reportable: only if 29.V1, *reports classified lower after launch*, finds reporters still do it by mistake, and the product owner asks for Epic 9, *Show each reportable only to people cleared for it*, to refuse it.
- Warning when a report is classified higher than its reportable: only if Epic 33's 33.V2, *the released unit's reports that still carry the NOFORN caveat*, finds reporters keep the caveat (see A44, *reporters drop the NOFORN caveat on the released units' reports*).

**Test cases**
Copied from Epic 29. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 29.1 | Success | A draft for System 3 | The reporter sets a report classification lower than System 3's | The draft warns that subscribers allowed to see only that classification will see the report text but not the status change |
| 29.2 | Success | A draft for System 3 shows the warning | The reporter submits anyway | The report is published with its own classification, and its status change keeps System 3's |
| 29.3 | Failure | System 3's classification cannot be loaded | The reporter sets a report classification | The draft says the classification could not be checked. It does not show the classification as safe |
| 29.4 | Empty | A draft for System 3 | The reporter sets a report classification the same as or higher than System 3's | No warning is shown |
| 29.5 | In progress | The reporter has selected drafts for System 1 and System 3, and System 3 is classified higher than System 1 | They set one report classification at System 1's | The warning names System 3's draft only |
| 29.6 | Reverted | A draft for System 3 shows the warning | The reporter raises the report classification to System 3's | The warning goes away, and the draft keeps its other report fields |

**We believe** no reporter means to classify a report lower than its reportable, so each one that is was a mistake, and left subscribers allowed to see only the report's classification with the report text but not the status change.

**To find out** before it goes live, we count the published reports classified lower than their reportable in the product's data over the sample period, ask the reporters who submitted them whether they meant it and why, and ask the product owner whether the governing reporting instruction ever calls for it. Once it is live, we count the same over the sample period, and ask the reporter of each one submitted despite the warning whether they meant it.

**We'll know** when some were submitted before it went live, none was meant, and fewer are submitted after. The count before it went live is the baseline for 29.V1, the epic's *Outcome reached* case.

**If not** if none was submitted before it went live, or every one was meant, take the warning down, delete Epic 29, and put the reason in Epic 9.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a draft with a report classification lower than its reportable's shows the warning, and still submits.
- The baseline is counted from the product's data before it goes live.

---

## Item 17 — Does any subscriber need to see which reports share an incident?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** some subscriber needs to see which reports come from the same incident, and today the reporter explains the connection in each status reason or by phone. Reporters already record and submit an incident's changes together (see Epic 28, *Report an incident's status changes together*), but each reaches subscribers as its own report, and subscribers haven't asked for them to be grouped.

**To find out** we ask watch officers and the other subscribers, such as HQ, whether anyone groups reports by incident, for example for later analyses, who does it, why, and what else they would need. Epic 1, *Report once, reach every subscriber*, is live, so we also count the status reasons in the published dataset over the sample period that refer to another reportable's change.

**We'll know** when a named subscriber groups reports by incident and says why. Their answer names Epic 19's user and what it must do, and the count is the baseline for 19.V1, the epic's *Outcome reached* case.

**If not** delete Epic 19.

---

## Item 16 — Can a system be connected without code?

**Epic** Epic 20 — Get a draft from a system's own status · **Kind** Feasibility · **For** unit reporter · **Tests** A34, *systems can be connected without code* · **Gate** Before delivery · **Blocked by** Item 15, *Do any systems report their own status?*

**We believe** a system that reports its own status can be connected to the product with Warp Core's low-code data tools, without writing code.

**To find out** for each system that Item 15, *Do any systems report their own status?*, finds, we ask the platform owners whether it can be connected with Warp Core's low-code data tools.

**We'll know** when every one can. Close A34 as confirmed.

**If not** close A34 as disproved, raise Epic 20's complexity, and connect only the systems that can be.

---

## Item 53 — Does the product team see an in-app notification in time?

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Feasibility · **For** unit reporter · **Tests** A39, *the product team sees in-app notifications in time* · **Gate** Before launch · **Blocked by** nothing

**We believe** the product team sees each problem sent through the feedback tool soon enough from its notification in the product, without being told any other way. When submitting broke, reporters' problems waited several days, because only one person with access to Warp Core Secret checked the tool, two days a week. Three more of the product team are getting laptops that reach Warp Core Secret.

**To find out** alongside Epic 24's delivery, we compare the time of each problem in the feedback tool's records with when the product team picked it up, from the product team's own records. Once the team taking over is named, we ask them whether they will watch the product's notifications.

**We'll know** when every problem was picked up within the time the product owner accepts, and the team taking over will watch the notifications. Close A39 as confirmed.

**If not** close A39 as disproved, and add a delivery item to Epic 24 that also notifies the product team outside the product, in a way the platform owners offer.

---

## Item 71 — Does a field added on SECRET break the dataset on TOP SECRET?

**Epic** Epic 21 — Say why I invalidated a report • Epic 19 — Link a status change to the change that caused it · **Kind** Feasibility · **For** watch officer · **Tests** A55, *a field added on SECRET reaches TOP SECRET* · **Gate** Before delivery · **Blocked by** nothing

**We believe** when the published dataset in Warp Core Secret gains a field that its copy in Warp Core Top Secret doesn't have yet, reports keep crossing the diode and arrive there with the new field, whichever network gets the change first.

**To find out** before either epic's delivery, we ask the platform owners at Palantir what the diode's transfer does with a field the dataset on the TOP SECRET network doesn't have yet, and whether the change must reach Warp Core Top Secret first. A field added to the published dataset can't be taken back once subscribers build on it, so we ask before building one.

**We'll know** when the platform owners confirm that reports and the new field cross the diode whichever network gets the change first. That closes A55 as confirmed, and Epics 21 and 19 add their fields as written.

**If not** close A55 as disproved, add to Epics 21 and 19 the order the platform owners give for deploying a new field on the two networks, with a test case for it, and rescore both.

---

## Item 66 — Find the fix for a reported problem from its notification

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.2, 26.3, 26.6 · **Blocked by** Item 65, *Find the Warp Core resource behind anything on a unit page*

**As a** unit reporter, **I want** each problem I report to reach the team that runs the product with a guide to fixing it, **so that** it is fixed after handoff without Rise8.

**Context**
The feedback tool records each problem a reporter sends and notifies the product team in the product (see Epic 24, *Tell the team that runs the product when something is wrong*). Nothing tells the product team how to fix a problem, or who fixes what they can't: today Rise8 knows. This slice writes the triage guide and its escalation list, and links the guide from each problem notification. Its entries point at the map from Item 65, *Find the Warp Core resource behind anything on a unit page*, which blocks it. Whether each owner the escalation list names agrees to fix their part is Item 43, *Does every part built with code have an owner after handoff?*, before launch. Recording each fix during the handover period is Item 68, *Get each problem fixed with Rise8 during the handover period*.

**We ship**
- A triage guide, kept in Warp Core Secret next to the product and written with Warp Core's own tools, so the product team can keep it up to date after handoff without code.
- An entry for each kind of problem reporters have sent through the feedback tool, giving its likely cause, where to look, naming the resource in the map, and the fix. Each entry is kept as a record with those parts, so a test can check that none is missing.
- Entries for what must never be changed, each with its safe fix: a submitted version, which is fixed by a correction or an invalidation instead (see Epic 8, *Correct a report I got wrong*, and Epic 11, *Invalidate a report whose status change was wrong*), a field of the published dataset, which gains a new field instead (see *Published dataset* in the spec.md glossary, and A55, *a field added on SECRET reaches TOP SECRET*), and a reportable's classification, which changes only on an order (see Epic 33, *See the status of units released to allies*).
- An escalation list in the guide, naming who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, including who creates the groups and permissions an update to it expects, and the owner of each part built with code. A problem that goes to them stays open until they fix it.
- An entry for a problem of a kind the guide has none for, naming who to pass it to, and saying to add an entry once it is fixed.
- Each problem notification from the feedback tool links to the guide.

**Out of scope**
- The map: Item 65.
- Agreement from each owner the escalation list names: Item 43, before launch.
- Steps for fixing a failed publish: Epic 14, *Get my report published even when publishing fails*, which puts them in its own notification.
- An entry for a missing reportable that uses the form from Epic 23, *Report a new reportable without waiting for a release*: Item 69.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 26.2 | Failure | A reported problem is a permission the shared identity service refuses | The product team looks it up in the triage guide | The guide names the identity service's owners to pass it to, and the problem stays open until they fix it |
| 26.3 | Failure | The quickest fix for a problem would change a submitted version or a field of the published dataset | The product team checks the triage guide | The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field |
| 26.6 | Empty | A problem of a kind the triage guide has no entry for | The product team looks it up | The guide names who to pass unknown problems to, and the team adds an entry once it is fixed |

**Done when**
- An automated test for each case above, citing its ID, fails against a stub guide missing the entry and passes against the guide.
- In the running product, a problem notification opens the guide, and a member of the product team who didn't fix an earlier problem finds its fix, or who to pass it to, from the guide alone.
- Item 43 is done before the guide is handed over, and the escalation list names only owners who agreed.

---

## Item 4 — Do false positives reach the commands?

**Epic** Epic 7 — Hold a status change until it's confirmed · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reporting every change the moment it happens floods the commands with changes that turn out to be false positives.

**To find out** we count the reports units sent over a sample period before the product was in use that were later reversed as false positives, from the units' own records, and ask watch officers how often they acted on one.

**We'll know** when some were reversed, or watch officers acted on some. The share reversed is the baseline for 7.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether reporters should submit a status change as they record it, without a draft, and rewrite Epic 7.

---

## Item 41 — Is the team taking over cleared for every reportable?

**Epic** Epics 23 and 26 — Report a new reportable without waiting for a release, Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A30, *the team taking over is cleared for every reportable* · **Gate** Before launch · **Blocked by** nothing

**We believe** the team taking over the product at handoff is cleared for every reportable's classification, so it can add and change restricted reportables. Rise8, the product team until then, is cleared for every one, so nothing built before handoff is at risk.

**To find out** once the product owner names the team taking over, which they have not yet done, we compare their clearances and markings with every reportable's classification.

**We'll know** when someone on the team holds the markings for every classification. Close A30 as confirmed.

**If not** close A30 as disproved, and name who adds and keeps restricted reportables up to date after handoff, in Epic 26's escalation list.

---

## Item 67 — Give the team taking over the access it needs

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.8 · **Blocked by** Item 41, *Is the team taking over cleared for every reportable?*

**As a** unit reporter, **I want** the team taking over the product to hold every permission, marking and notification it needs before handoff, **so that** my problems don't wait on access once Rise8 has left.

**Context**
The product team is Rise8 until leadership hands the product to another team, which the product owner has not yet named. Warp Core markings hide a reportable from anyone without the marking for its classification (see Epic 9, *Show each reportable only to people cleared for it*). This slice gives each member of the team taking over edit rights on the product, the markings for its reportables, and the product's notifications. Item 41 blocks it, because a marking given to someone not cleared for it would expose a restricted reportable.

**We ship**
- Each member of the team taking over, as the product owner names them, gets edit rights on the product in Warp Core Secret, the markings for every reportable's classification they are cleared for, and the problem notifications from the feedback tool and the failed-submission notifications from Epic 30, *Get a failed submission fixed without reporting it*.
- Nobody gets a marking they are not cleared for. A reportable whose classification nobody on the team is cleared for is named to the product owner, and its owner is added to the escalation list from Item 66, *Find the fix for a reported problem from its notification*.
- Access is granted with Warp Core's and the shared identity service's own tools, so the team taking over can grant it to the people who join it later.

**Out of scope**
- Notifications of a failed publish: Epic 14, *Get my report published even when publishing fails*, once it is built.
- Running the end-to-end tests: Epic 34, *Get changes to the product without waiting on manual testing*, and A46, *the team taking over can run the end-to-end tests*.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 26.8 | Success | The product owner has named Team B to take over the product, and Team B is cleared for every classification of Unit A's reportables | Before handoff, each member of Team B opens Unit A's page, and a reporter sends a problem and a submission fails | Each member can edit the product, sees every reportable of Unit A, and receives the problem notification and the failed-submission notification |

**Done when**
- An automated test for 26.8, citing its ID, fails against a stub that withholds one permission, marking or notification, and passes against the product, for a placeholder team on the copy of the product on NIPR.
- In Secret production, each named member of the team taking over opens a unit page, sees every reportable they are cleared for, and receives a test problem notification.

---

## Item 52 — See what became of each problem I reported

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Probe · **For** unit reporter · **Covers** 24.2, 24.4, 24.5, 24.6 · **Blocked by** Item 70, *Can every reporter send a problem, and what does it record?* · **Tests** A41, *reporters need to see what became of a problem*

**As a** unit reporter, **I want** to see whether each problem I reported is open, fixed or withdrawn, and to withdraw one that was my own mistake, **so that** I know when I can rely on that part of the product again without asking the product team.

**Context**
The feedback tool on every unit page records each problem sent through its "Report Issue" with the reporter and the time, and notifies the product team in the product. Once sent, the reporter can't see the problem again. What's new tells every user what was released and fixed. This slice gives each problem a state that the product team and the reporter change, and a list where the reporter sees their own problems. Recording the unit and page is Item 51, *Report a problem with the unit and page it's about*. This slice is also a probe of A41: whether reporters need to see what became of a problem is only our belief, and shipping the list and counting how often reporters open it answers that more cheaply than asking each of them, with a list that can be taken down again. It replaces Item 55, *Do reporters ask what became of a problem they reported?* It waits for Item 70, which finds out why the feedback tool refuses a signed-in user, because a reporter it refuses has no problems to see.

**We ship**
- Each problem has a state: open when it is sent, then fixed or withdrawn.
- The product team marks an open problem fixed.
- The reporter opens a list of the problems they reported, showing for each one when they reported it and its state. They see only their own problems. Each time a reporter opens the list, the product records it with the reporter and the time.
- The reporter withdraws an open problem. It shows as withdrawn to them, and the product team no longer sees it as open.
- When the reporter has reported no problem, the list says they have reported none.
- None of this changes a unit's data or needs unit permission (see Epic 6, *Change only the units I have permission for*).
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Recording the unit and page of a problem: Item 51.
- Reopening a problem whose fix is undone: Item 68, *Get each problem fixed with Rise8 during the handover period*, for Epic 26, *Get the problems I report fixed after handoff*.
- Reopening a withdrawn problem, or a reply from the product team to the reporter: nothing asks for them.

**Test cases**
Copied from Epic 24. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 24.2 | Success | The reporter's problem is open | The product team marks it fixed | The reporter sees it as fixed |
| 24.4 | In progress | The reporter's problem is open | They open their problems | It shows as open, with when they reported it, and the product records that they opened the list, and when |
| 24.5 | Reverted | The reporter's problem is open, and they find it was their own mistake | They withdraw it | It shows as withdrawn, and the product team no longer sees it as open |
| 24.6 | Empty | The reporter has never reported a problem | They open their problems | The page says they have reported none |

**We believe** a reporter who reported a problem through the feedback tool can't tell from What's new whether it was fixed, because it is written for every user rather than for them, and says nothing of a problem still open, so they ask the product team, or stop using the product for the part that broke.

**To find out** before it is built, we count from the product team's records the follow-up questions about problems already reported, and for each, whether What's new had already listed its fix. Once it is live, over the sample period, we count how many of the reporters who reported a problem open their list, which case 24.4 asserts the product records, and the follow-up questions again.

**We'll know** when reporters open their list after reporting a problem, and follow-up questions fall. Close A41 as confirmed.

**If not** close A41 as disproved, and cut the reporter's list from Epic 24's output. If no reporter asked a follow-up before it is built, or only about fixes What's new had listed, What's new is enough: withdraw this item, and rewrite Item 68, *Get each problem fixed with Rise8 during the handover period*, which builds on the problem's state. If the list is live, take it down.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a reporter sees a problem move from open to fixed when the product team marks it, and can withdraw one.
- The follow-up questions before it was built are counted from the product team's records, with whether What's new had listed each fix.
- The feedback tool's glossary entry in spec.md no longer says the reporter cannot see what became of a problem.

---

## Item 69 — Get a missing reportable added from the triage guide after handoff

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.1 · **Blocked by** Item 52, *See what became of each problem I reported*, Item 66, *Find the fix for a reported problem from its notification*, Item 62, *What does a reportable missing from the product cost?*

**As a** unit reporter, **I want** a reportable missing from my unit's page to be added by the team that runs the product, from the triage guide, **so that** I report it through the product after handoff without waiting for Rise8.

**Context**
A missing reportable is the example the feedback tool's problems use (see case 24.1, *a problem recorded with its unit and page*). Adding one takes code today, and the form that adds it without code is Epic 23, *Report a new reportable without waiting for a release*. Its delivery starts once Item 62 is done, and its delivery items then replace Item 62 in this item's *Blocked by*. This slice adds the triage guide's entry for a missing reportable, which points at that form, and checks that the product team can follow it from the problem to the fix.

**We ship**
- The triage guide's entry for a missing reportable, or a missing status level of one, says to add it in the form from Epic 23, and who may use the form.
- The product team adds the reportable in the form and marks the problem fixed, and the reporter sees the problem fixed and can record a status change of the new reportable.
- The entry is written with Warp Core's own tools, like the rest of the guide.

**Out of scope**
- The form itself: Epic 23.
- A reportable whose classification nobody on the product team is cleared for: Item 67, *Give the team taking over the access it needs*, names its owner instead.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 26.1 | Success | After handoff, a reporter reports "System 4 is missing" | The product team follows the triage guide from the notification | They add System 4 in the form from Epic 23, *Report a new reportable without waiting for a release*, and mark the problem fixed, without Rise8. The reporter sees it fixed |

**Done when**
- An automated test for 26.1, citing its ID, fails against a stub guide with no entry for a missing reportable and passes against the product.
- In the running product, a member of the team taking over adds a missing reportable from the guide's entry, without Rise8, and its reporter sees the problem fixed.

---

## Item 68 — Get each problem fixed with Rise8 during the handover period

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.4, 26.5 · **Blocked by** Item 52, *See what became of each problem I reported*, Item 66, *Find the fix for a reported problem from its notification*

**As a** unit reporter, **I want** Rise8 and the team taking over to fix my problems together until that team can fix each kind alone, **so that** my problems keep getting fixed once Rise8 leaves.

**Context**
Item 52 gives each problem a state, open, fixed or withdrawn, that the product team changes and the reporter sees, but a fixed problem can't be reopened. Item 66 writes the triage guide. This slice records, for each fix, when it was made and whether the product team could have made it without Rise8, which 26.V1 to 26.V3, Epic 26's validation cases, count. It also reopens a problem whose fix is undone, and adds a guide entry for each kind of problem the guide lacked. The handover period ends when the team taking over has fixed each kind on its own (26.V3), and its length rests on A35, *the product team can learn to fix problems without Rise8*.

**We ship**
- When the product team marks a problem fixed, the product records when, and whether the product team could have made the fix without Rise8. The reporter still sees it as fixed, as Item 52 shows it.
- A fix of a kind the triage guide had no entry for adds an entry to the guide.
- When the product team undoes a fix from Warp Core's change history, they reopen its problem, and the reporter sees it as open again.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Deciding when the handover period ends: 26.V3 measures it.
- A reply from the product team to the reporter, or reopening a withdrawn problem: nothing in Epic 26 asks for them.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 26.4 | In progress | During the handover period, a reporter reports a problem | Rise8 and the product team fix it together | The fix is recorded with when it was fixed and whether the product team could have made it alone, and the triage guide gains an entry if it had none |
| 26.5 | Reverted | The product team's fix breaks Unit A's page | They undo it from the change history in Warp Core | Unit A's page is as it was before the fix, and the problem shows as open again |

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a problem marked fixed shows when and whether the product team could have fixed it alone, and a problem whose fix is undone shows as open again to its reporter.

---

## Item 26 — Do subscribers call about invalidated reports?

**Epic** Epic 21 — Say why I invalidated a report · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** subscribers cannot tell why a report was invalidated, or whether a replacement is coming, and call the unit to ask in the middle of the incident.

**To find out** now that Epic 11, *Invalidate a report whose status change was wrong*, is live, we count over the sample period the calls and messages that units which invalidated a report got asking about it.

**We'll know** when some are found. The count is the baseline for 21.V1, the epic's *Outcome reached* case.

**If not** delete Epic 21.

---

## Item 40 — Can the team taking over add a reportable without code?

**Epic** Epic 23 — Report a new reportable without waiting for a release · **Kind** Feasibility · **For** unit reporter · **Tests** A29, *the team taking over uses only low-code tools* · **Gate** Before delivery · **Blocked by** nothing

**We believe** the team taking over the product are Warp Core users, not engineers, who hold the permissions to change its data, forms, pages and pipelines, and change it only with Warp Core's low-code tools.

**To find out** before handoff, once the product owner names the team taking over, which they have not yet done, that team adds a reportable to a test copy of the product with only Warp Core's low-code tools and their own permissions.

**We'll know** when they add it without code or help. Close A29 as confirmed.

**If not** close A29 as disproved, and give them the permissions or tools they lack before handoff (see Epic 26, *Get the problems I report fixed after handoff*).

---

## Item 28 — Do subscribers need to know who may submit?

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** subscribers could not trust a report if anyone who can see a unit could change it, and some people act for several units.

**To find out** we ask watch officers whether they would act on a status without knowing who may submit it, and the owners of the shared identity service how many users it permits for more than one unit.

**We'll know** when watch officers say they would not, and some users are permitted for more than one unit. Those users are the baseline for 6.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether any check is needed beyond the identity service's own.

---

## Item 13 — Do wrong reports get fixed by follow-up messages?

**Epic** Epic 8 — Correct a report I got wrong · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** a wrong report can only be fixed today with another email or call, and subscribers miss the fix or don't know which version is right.

**To find out** we count the follow-up messages units sent over a sample period before the product was in use that correct an earlier report, and ask watch officers whether they missed a correction or acted on the wrong version.

**We'll know** when some are found. The count is the baseline for 8.V1, the epic's *Outcome reached* case.

**If not** ask the product owner whether corrections are rare enough to leave to invalidation and a new report (see Epic 11, *Invalidate a report whose status change was wrong*), and delete Epic 8 if they are.

---

## Item 8 — Are required fields needed only to submit?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Requirement · **For** unit reporter · **Tests** A13, *required fields are needed only to submit* · **Gate** Anytime · **Blocked by** nothing

**We believe** the required report fields are filled in on the draft, and are needed only to submit, not to record the status change.

**To find out** we ask the product owner whether the governing reporting instruction needs them at the moment of change.

**We'll know** when it doesn't. Close A13 as confirmed.

**If not** close A13 as disproved, and rewrite Epic 1 and Epic 10, *Record a status change*, to ask for the fields when the status change is recorded.

---

## Item 10 — Should the ETRO be offered at FMC?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Requirement · **For** unit reporter · **Tests** A28, *the ETRO is optional at FMC* · **Gate** Anytime · **Blocked by** nothing

**We believe** at FMC the ETRO is optional: it is offered, and may be left empty.

**To find out** we ask the product owner whether an ETRO at FMC means anything to subscribers.

**We'll know** when it does, so it should be offered. Close A28 as confirmed.

**If not** close A28 as disproved, and change Epic 1 so the ETRO is not offered at FMC (case 1.7, *a report published with the ETRO empty*).

---

## Item 6 — Do reporters send the same status more than once?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters re-send the same status to several recipients and channels after calling the command with tactical control, and each copy takes them away from the incident.

**To find out** we take the units' own email and chat records over a sample period before the product was in use, and count how many recipients and channels each status was sent to after the call to the command with tactical control, and the time from the incident to the last copy. Copies sent by phone aren't in the records, so the counts are a floor.

**We'll know** when they send the same status to more than one recipient or channel. The counts and times are the baselines for 1.V1 and 1.V2, the epic's *Outcome reached* cases.

**If not** ask the product owner whether one published dataset is still worth it for subscribers alone, and rewrite Epic 1's user outcome.

---

## Item 21 — Do reporters misjudge the time since an incident?

**Epic** Epic 17 — See how long a draft has been waiting · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** during a busy incident reporters lose track of how long it has been since the incident, and call the command with tactical control too early or too late for the timing standard.

**To find out** we ask reporters at several units how they track the time since an incident, and how often they misjudge it.

**We'll know** when they misjudge it, or track it by hand during incidents.

**If not** delete Epic 17.

---

## Item 20 — Do reporters get stuck on a locked draft field?

**Epic** Epic 18 — Show me how to fix a wrong status change on a draft · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** a reporter who finds a draft's reportable, status or time of incident locked doesn't know that the fix is to dismiss the draft and record a new status change.

**To find out** now that Epic 7, *Hold a status change until it's confirmed*, is live, we count the product team's requests for help with a locked field over the sample period, and ask reporters whether they submitted a draft they knew was wrong because they could not change it.

**We'll know** when some are found. The count of requests is the baseline for 18.V1, the epic's *Outcome reached* case.

**If not** delete Epic 18.

---

## Item 27 — Can watch officers tell why a report was invalidated?

**Epic** Epic 21 — Say why I invalidated a report · **Kind** Requirement · **For** unit reporter · **Tests** A25, *invalidating needs no reason* · **Gate** Before delivery · **Blocked by** nothing

**We believe** invalidating a report needs no reason from the reporter.

**To find out** now that Epic 11, *Invalidate a report whose status change was wrong*, is live, we ask watch officers, about reports invalidated without a reason, whether they could tell why, and whether a replacement was coming.

**We'll know** when they could. Close A25 as confirmed, and delete Epic 21.

**If not** close A25 as disproved, and rescore Epic 21.

---

## Item 1 — Do reporters send statuses a reportable can't have?

**Epic** Epic 10 — Record a status change · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters sometimes send a status their reportable doesn't allow, or a time of incident that cannot be right, and have to put it right later.

**To find out** we take the reports units sent by email, chat or phone over a sample period before the product was in use, from the units' own records. We count those with a status their reportable doesn't allow or a time of incident after the report was sent, and those later put right because their reportable, status or time of incident was wrong, each as a share of all reports.

**We'll know** when some are found. The share put right is the baseline for 10.V1, the epic's *Outcome reached* case.

**If not** keep the output, which recording a status change needs anyway, and drop 10.V1.

---

## Item 11 — Do wrong reports make reporters message subscribers?

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reports go out against the wrong reportable, or with the wrong status or time of incident, and reporters then message subscribers to ignore them.

**To find out** we take the reports units sent over a sample period before the product was in use, from the units' own records, and count those that were wrong in one of these ways, and the messages that told subscribers to ignore them.

**We'll know** when some are found. The count of messages is the baseline for 11.V1, the epic's *Outcome reached* case.

**If not** keep the output, because a wrong status change has no other fix, and drop 11.V1.

---

## Item 51 — Report a problem with the unit and page it's about

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Delivery · **For** unit reporter · **Covers** 24.1, 24.3 · **Blocked by** Item 70, *Can every reporter send a problem, and what does it record?*

**As a** unit reporter, **I want** each problem I send through the feedback tool to say which unit and page I sent it from, **so that** the product team can find the cause without asking me.

**Context**
The feedback tool on every unit page is live (Item 50, *Report a problem from any unit page*, shipped it as a probe). Its "Report Issue" records the details the reporter types with the reporter and the time, and notifies the product team in the product. It doesn't record the unit or page, so the product team has to ask the reporter where the problem was. This slice adds them. It waits for Item 70, which finds out why the feedback tool refuses a signed-in user, and what it records today. Showing the reporter what became of a problem is Item 52, *See what became of each problem I reported*.

**We ship**
- When a reporter sends a problem from a unit page, the product records the unit and the page it was sent from, alongside the description, the reporter and the time it records today. The reporter doesn't type the unit or page: the product takes them from where the form was opened.
- The product team is notified of each problem as it is today, and sees its unit and page with it.
- A problem with an empty description is refused, and the description is asked for. Nothing is recorded. "Report Issue" already requires its details, so this needs only its test, unless the test finds something recorded.
- Sending a problem never changes the unit's data, and needs no unit permission (see Epic 6, *Change only the units I have permission for*). A reporter without permission for the unit can still send one.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- The reporter's list of their problems, marking a problem fixed and withdrawing one: Item 52.
- Whether the product team needs the unit and page at all: Item 54, *Does the product team need the unit and page of each problem?*, before this slice goes live.
- Notifying the product team outside the product: only if Item 53, *Does the product team see an in-app notification in time?*, finds the in-app notification too slow.

**Test cases**
Copied from Epic 24. The epic owns them, so a change is made there first.

| ID | State | Given | When | Then |
|---|---|---|---|---|
| 24.1 | Success | The reporter is on Unit A's page, and System 4 is missing | They report the problem "System 4 is missing" | The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified |
| 24.3 | Failure | The reporter has left the description empty | They send the problem | Sending is refused and the description is asked for. Nothing is recorded |

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a problem sent from a unit page shows its unit and page to the product team, and an empty one is refused.
- The feedback tool's glossary entry in spec.md no longer says it doesn't record the unit or page.
