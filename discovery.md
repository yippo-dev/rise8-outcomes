# Discovery

The product team's open questions about the epics: whether an epic's problem is real, whether it can be built and kept working, and what it must do. Each is a discovery item, and each proves something about an epic's value to the unit reporter or the watch officer. Its result rescores the epic, closes an assumption, or gives a validation case its baseline. The slices we build, the roadmap epics and the open assumptions are in backlog.md, and the team works this list beside backlog.md's. What the product already does is in spec.md, whose glossary defines the terms used here. Done and withdrawn items are in archive/done-items.md.

It has no links or tables, so it pastes into Palantir Foundry. To find an item, search for its ID exactly as written, such as "Item 15", or jump to its heading in the outline. Items share their numbers with backlog.md's, so an item that isn't here is in backlog.md, as is every epic and assumption.

Delivery is the default: in our world it is often faster to deliver a slice and find out than to ask, so discovery is only for what a slice can't answer safely. Two guides keep the balance. A roadmap epic whose delivery hasn't started has at most one discovery item, the question that could delete it or stop it being built: if it needs more, its first slice is too big, so we find a thinner one that none of the answers can change. And open discovery items should not outnumber the open items in backlog.md. When they do, we turn questions into probes, move those that need the running product into validation cases, and withdraw those whose answer would change nothing we are about to build.

Each discovery item has a kind:

- **Value.** Whether the epic's problem is real, measured against today's reporting. Its result is the baseline for the epic's *Outcome reached* case.
- **Feasibility.** Whether the epic can be built and kept working, asked of the platform owners, the owners of the shared identity service or the product team.
- **Requirement.** What the epic must do, asked of the product owner or read from the governing reporting instruction.

Each also has a gate, which says what waits for it:

- **Before delivery.** The items in backlog.md its answer could change are blocked by it, only because building on a wrong guess would be unsafe or costly to undo: it could expose a reportable to someone not cleared for it, let someone change a unit they have no permission for, or change a field subscribers already build on, or the answer could delete an epic whose thinnest slice costs more than asking. Whenever there are fewer ready items in backlog.md than the team can build at once, a probe starts the highest-scoring roadmap epic that allows one, or the next epic whose *Before delivery* items are done starts its delivery, so engineers learn by building rather than wait.
- **Before launch.** Delivery goes ahead alongside it, but the epic isn't released to users until it is done. Baselines are gated here, because they must be taken before the product changes today's reporting, and so is a question one person can answer within days: the slice is built on the likeliest answer while it is asked.
- **Anytime.** Nothing waits for it, because its epic is already delivered, or its answer changes another epic. An answer that changes a delivered epic adds an item to backlog.md.

## Discovery priority

Score = (Stake × Odds) ÷ Effort, for every item. A discovery item ships nothing, so its Stake (1–5) is the build its answer could save from waste: the epic's Value when the answer could delete or rewrite it, less when it changes only part of it, and never more than the epic's Complexity when the epic's thinnest slice can be undone safely, because a cheap epic is cheaper to deliver and find out. For a delivered epic, it is the size of the change the answer would cause. Odds (1–3) is how likely the answer is to change what we build, and for an assumption it is the assumption's Uncertainty. Effort (1–5) is how long and how many people it takes to get the answer, and is 5 for an item that has to wait for another epic to go live.

We ask in the order of what the answers are worth, on any epic, by score, highest first, so a cheap question about a part of the vision isn't buried behind the hard epic it might lead to. Ties go to an item that blocks another, then the item that can delete its epic, then the higher stake, then the lower effort. No item comes before one it is blocked by. An item is ready when everything it is blocked by is done. The team works this list from the top, beside backlog.md's, taking up as many ready items as it can at once.

**Item 95 — Which unit joins first, and what must it report?** · Score 6.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Requirement · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** A unit added with the wrong reportables or classification could show a reportable to someone not cleared for it, and a kind of reportable the product doesn't offer changes what Epic 32 builds first. Tests A69, *a new unit can report with what the product does today*.
- **Odds 2.** A69's uncertainty: the product offers OPSCAP and SYSCAP reportables, but no unit outside those that publish has been asked what it reports.
- **Effort 1.** Questions to the product owner and the unit.

**Item 44 — Why are reports submitted days to months after the incident?** · Score 6.00
- **Epic** Epic 20 — Get a draft from a system's own status; Epic 17 — See how long a draft has been waiting · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 4.** Epic 20, whose complexity is 5, is rescored or rewritten for the cause reporters name, Epic 17 is deleted if the call comes first, and a cause of recording delay that no epic fixes adds one. It is the one question each epic asks before its delivery starts. Tests A50, *the call comes first*, A51, *the time of incident is the real one*, and A52, *late recording is local*.
- **Odds 3.** The product's data shows most of the wait comes before the status change is recorded, but not why, or how many reports wait longest.
- **Effort 2.** A query of each report's recording delay in the product's data, and questions to reporters at several units.

**Item 3 — Does the time of incident matter to the commands and other subscribers?** · Score 6.00
- **Epic** Epic 10 — Record a status change · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 4.** Epic 10 is delivered, but if no subscriber needs a report sooner than the days some units take to record it, Epic 20, *Get a draft from a system's own status*, Epic 27, *See the drafts I left waiting*, and Item 44, *Why are reports submitted days to months after the incident?*, lose most of their value. Tests A61, *commands need the current status, not the time of incident*, and A53, *the late reports are the ones commands need*.
- **Odds 3.** A61's and A53's uncertainty: the command with tactical control hears of each change on the unit's call, but one component command's operations cell says a report days late puts the mission at risk.
- **Effort 2.** Questions to the watch officers of the commands with tactical control of the slowest units and of a few other subscribers

**Item 94 — If a unit's data were ready tomorrow, how soon could its reporters try the product?** · Score 4.50
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 3.** The answer rescores Epic 32's complexity and changes which step the product team works on first, but not whether units are added. Tests A68, *the remaining units can be added within quarters*.
- **Odds 3.** A68's uncertainty: nobody has timed adding a unit, or added more than one at a time.
- **Effort 2.** Adding one placeholder unit end to end on the NIPR copy, timed.

**Item 86 — Who should keep units and their reportables up to date?** · Score 3.00
- **Epic** Epic 38 — Add my unit's reportables without the product team · **Kind** Requirement · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 38 is deleted if nobody outside the product team will keep the data, so its whole Value of 2 is at stake, and its form can be taken down again.
- **Odds 3.** Only our belief: the people we meet at commands build views rather than maintain inputs, and the answer is leadership's choice between the options for who maintains the product.
- **Effort 2.** One question to the product owner and to the people they name, but it waits on leadership's steer on the options brief.

**Item 17 — Does any subscriber need to see which reports share an incident?** · Score 3.00
- **Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 19 is deleted if no subscriber does, and its value is small, because subscribers haven't asked for reports to be grouped.
- **Odds 3.** Only our belief.
- **Effort 2.** Questions to watch officers and other subscribers, and a count of status reasons in the published dataset, now that Epic 1, *Report once, reach every subscriber*, is live.

**Item 84 — Do the published reports say what is broken and when it will be back?** · Score 3.00
- **Epic** Epic 37 — See which part of a system is broken · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 37 is deleted if status reasons already name the broken part or watch officers don't need it as its own value, and it adds a field to the published dataset, which can't be taken back once subscribers build on it, so it can't be delivered to find out.
- **Odds 3.** Only one reader has asked for the broken part. Its operations cell asked instead for personnel and maintenance windows, which may add epics rather than change this one.
- **Effort 2.** A count of status reasons in the published dataset, the component command's requirements when they arrive, and questions to watch officers at two commands.

**Item 83 — Where does the component command learn why a unit is down?** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** The answer can't delete Epic 32, but it is the baseline for 32.V3, and a component command that can't build its own view, or reads the status levels differently, adds an epic. Tests A59, *a component command builds its own view of the reports*, and A60, *readers know what each status level means*.
- **Odds 3.** A59's and A60's uncertainty: the operations cell has a small staff, and a reader has already asked what one colour on their own pages means.
- **Effort 2.** A review of the component command's pages from the links its staff send, and questions to its staff and watch officers.

**Item 59 — Can the end-to-end tests run in Warp Core Secret?** · Score 3.00
- **Epic** Epic 34 — Get changes to the product without waiting on manual testing · **Kind** Feasibility · **Gate** Anytime · **Blocked by** nothing
- **Stake 2.** Epic 34 is delivered, and gains a delivery item that runs the tests where reporters use the product if they can. Tests A45, *end-to-end tests can run in Warp Core Secret*.
- **Odds 3.** A45's uncertainty: nobody has tried.
- **Effort 2.** A small script on SIPR that opens a browser, then time carrying the tests' files and dependencies up from NIPR, because SIPR can't download them.

**Item 60 — What is left when submitting in one go fails?** · Score 3.00
- **Epic** Epic 28 — Report an incident's status changes together · **Kind** Feasibility · **Gate** Anytime · **Blocked by** nothing
- **Stake 1.** Epic 28 is delivered, and gains a rule for what a failed submit in one go leaves, and a delivery item if the reporter is left stuck. Tests A48, *a failed submit in one go can be retried*.
- **Odds 3.** A48's uncertainty: nobody knows what is left today.
- **Effort 1.** The product team forces one failed submit on the copy of the product on NIPR.

**Item 26 — Do subscribers call about invalidated reports?** · Score 2.00
- **Epic** Epic 21 — Say why I invalidated a report · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 21 is deleted if not. Its complexity is only 1, but it adds a field to the published dataset, which can't be undone once subscribers build on it, so it can't be delivered to find out.
- **Odds 3.** Only our belief.
- **Effort 3.** Epic 11, *Invalidate a report whose status change was wrong*, is live, so questions to the units that invalidated a report, found in the product's data.

**Item 56 — Which operational units, and which of their statuses, does each command need?** · Score 2.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 3.** The answer decides which units, and which of their statuses, Epic 32 adds first, and is the baseline for 32.V1 and 32.V5. It doesn't decide whether Epic 32 is built, because the product owner confirmed on 6 October 2026 that every operational unit must publish.
- **Odds 2.** Every operational unit must join, but each command may need only some of its units' statuses, or statuses they don't report today.
- **Effort 3.** Meetings with each command the units are presented to or retained by, starting with the component commands MD3's units are presented to.

**Item 97 — How do reporters feel about reporting through the product?** · Score 2.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 2.** The answer adds epics for what frustrates reporters, but doesn't change Epic 32. Tests A67, *reporters keep using the product they report through*.
- **Odds 2.** A67's uncertainty: reporters have used the feedback tool to report problems, but nobody has asked how they feel about reporting.
- **Effort 2.** Questions to reporters at the units that publish today, with Sagar.

**Item 43 — Does every part built with code have an owner after handoff?** · Score 1.50
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 1.** The answer changes only who Epic 26's escalation list names, not what is built, and handoff is quarters away, though a part with no owner stops working after it. Tests A36, *every part built with code has an owner after handoff*.
- **Odds 3.** A36's uncertainty: S9LA's leadership has not chosen among the owners the options brief sets out.
- **Effort 2.** A decision from S9LA's leadership, and agreement from each owner it names.

**Item 6 — Do reporters send the same status more than once?** · Score 1.00
- **Epic** Epic 1 — Report once, reach every subscriber · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 3.** Epic 1 is the product and is delivered, so the answer changes nothing we build, but it gives 1.V1 and 1.V2, the epic's *Outcome reached* cases, their baselines, the evidence leadership needs that the product changed reporting.
- **Odds 1.** The product owner has described the re-sending, so the answer is unlikely to change the epic.
- **Effort 3.** Counting a sample period of units' email and chat records.

**Item 62 — What does a reportable missing from the product cost?** · Score 1.00
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** Epic 23 is rescored down if no change to a reportable must reach the product sooner than a change in code and a release could make it, but it is kept whatever the answer, because keeping reportables as data is needed whoever maintains the product. Its complexity is 1, so little build is at risk.
- **Odds 1.** Changes are rare, and moving reportables into data is worth doing whatever a missing one costs, so the answer changes the epic's score, not whether we build it.
- **Effort 2.** A question to the product owner, and questions to the reporters and watch officers of the units whose reportables changed most recently.

**Item 93 — Can CSpOC build the view it needs in OPS 360 from the published data?** · Score 1.00
- **Epic** Epic 40 — Open the OPSCAP dashboard at the tab I need · **Kind** Feasibility · **Gate** Anytime · **Blocked by** nothing
- **Stake 1.** Epic 40 is delivered, and the most the answer changes in it is whether its links stay, which are undone in under 10 minutes, though the answer also shows whether a subscriber can build its own view from the published dataset.
- **Odds 2.** A66, *CSpOC builds its own view of the reports*, has Uncertainty 2.
- **Effort 2.** A few working sessions with OPS 360's developer on SIPR, then a question to its watch officers.

**Item 41 — Is the team taking over cleared for every reportable?** · Score 0.80
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** Restricted reportables cannot be kept up to date after handoff if not, and Item 67, *Give the team taking over the access it needs*, waits for it, but Epic 26's Value is 2 now handoff is quarters away. Tests A30, *the team taking over is cleared for every reportable*.
- **Odds 2.** A30's uncertainty: Rise8, the product team until handoff, is cleared for every reportable, so only the team taking over is in doubt.
- **Effort 5.** Nothing can be compared until the product owner names the team taking over, which they have not yet done.

**Item 88 — Does the team taking over know Palantir Foundry?** · Score 0.80
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** The triage guide is written for a reader who knows Foundry, so if the team doesn't, the guide and the handover period change, though not the map, and Epic 26's Value is 2 now handoff is quarters away. Tests A64, *the team taking over knows Palantir Foundry*.
- **Odds 2.** A64's uncertainty: Foundry experience is the least we take the team to have, but nobody can check it until the product owner names the team.
- **Effort 5.** Nothing can be asked until the product owner names the team taking over, which they have not yet done.

---

## Item 95 — Which unit joins first, and what must it report?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Requirement · **For** unit reporter · **Tests** A69, *a new unit can report with what the product does today* · **Gate** Before delivery · **Blocked by** nothing

**We believe** the product owner can name the first of the operational units that don't publish yet, and that its reportables are OPSCAP and SYSCAP reportables like those the product already offers, each with status levels and a classification, so it can join with what the product does today (see A69).

**To find out** before Item 96, *Try reporting my unit's status through the product*, starts, we ask the product owner which unit joins first and which commands it is presented to or retained by, and ask the unit for each of its reportables: its kind, the status levels it allows and its classification, and who its reporters are.

**We'll know** when the first unit and each of its reportables are named, with kind, status levels and classification, and every kind is one the product already offers. Item 96 then adds the unit. The real status levels and the command with tactical control are entered only in Secret production.

**If not** if the unit needs a kind of reportable, or something else, the product doesn't offer, close A69 as disproved for that need, add it to Epic 32 or a new epic, with a delivery item, and ask the product owner whether another unit that needs nothing new should join first.

---

## Item 44 — Why are reports submitted days to months after the incident?

**Epic** Epic 20 — Get a draft from a system's own status • Epic 17 — See how long a draft has been waiting · **Kind** Value · **For** unit reporter · **Tests** A50, *the call comes first*, A51, *the time of incident is the real one*, and A52, *late recording is local* · **Gate** Before delivery · **Blocked by** nothing

**We believe** reports reach the published dataset long after the incident because their status change is recorded late. In the product's data from March to July 2026, each unit's median recording delay was typically about 10 minutes, and over an hour in 18 of 108 unit-months, at a few units that recur from month to month. Once a status change was recorded, the typical draft was submitted within about 2 minutes, and publishing took no measurable time. Those are medians, so they hide the reports that waited longest. We believe recording waits because the reporter calls the command with tactical control first (see A50), that the time of incident reporters give is the real one (see A51), and that a few units cause most of the long delays (see A52). Whether drafts then wait because they are buried is Item 63, *See my stale drafts above the list*, a probe for Epic 27, *See the drafts I left waiting*.

**To find out** before Epic 20's delivery starts, we take each report's recording delay from the product's data over the sample period, and count, by unit, those over an hour, a day and a week. Then we ask reporters at the units with the longest recording delays what happened between the incident and recording the change, whether they called the command first, and whether the time of incident they gave is the real one.

**We'll know** when reporters name the cause of each long recording delay. That closes A50, A51 and A52, and says which epic fixes each cause. If the call comes first, no draft exists while the reporter times the call, so delete Epic 17.

**If not** if recording waits for another reason, such as the fault being fixed first or nobody being free to type it, rescore Epic 20 for it, and add an epic to the roadmap for a cause no epic fixes. If reporters give the time they record as the time of incident, close A51 as disproved, and tell the product owner that the product's data understates how late reports are. If the long delays sit with a few units only, ask the product owner whether they are better fixed with those units than in the product.

---

## Item 3 — Does the time of incident matter to the commands and other subscribers?

**Epic** Epic 10 — Record a status change · **Kind** Value · **For** watch officer · **Tests** A61, *commands need the current status, not the time of incident*, and A53, *the late reports are the ones commands need* · **Gate** Anytime · **Blocked by** nothing

**We believe** the command with tactical control, the subscriber that matters most, needs each unit's current status rather than the exact time it changed (see A61), and hears of each change on the unit's call within the timing standard, so a report recorded days after the incident may cost it nothing, and may even be what the command expects. But no subscriber sees a change in the published dataset until the unit submits its report, so a report recorded days late leaves every subscriber that didn't get the call on the old status for days, and those may be the changes a command needed sooner (see A53). In the product's data from March to July 2026, a few units typically recorded a change hours or days after the incident, one of them about 5 days. The time of incident starts empty and must be chosen, so the many status changes recorded within a second or two of their time of incident were given that time by their reporters. Whether it is the real one is Item 44's question (see A51, *the time of incident is the real one*).

**To find out** alongside Item 44, *Why are reports submitted days to months after the incident?*, and before its answer decides what we build, the product team lists the units with the longest recording delays from the product's data, and the command with tactical control of each from the activity dashboard in production, keeping both out of this repo. For each, it picks that unit's latest late reports, such as a handful recorded about a week after their incident, and asks the watch officers of that command, and of a few other subscribers that read the unit, such as HQ: did it matter that the report reached you that long after the incident, did you hear of the change sooner some other way, and do you read its time of incident, and for what? We also ask each command with tactical control when it expects the unit's report after the call, since that is the command's to set, not S9LA's. That says whether a report days later is what the command asked for.

**We'll know** when the commands with tactical control of the slowest units, and the other subscribers asked, say whether those late reports and their times of incident mattered to them, and why. Their answers are what S9LA's leadership needs to set how up to date the published dataset must be. If they need only each unit's current status, close A61 as confirmed. If any of them needed a late report sooner, close A53 as confirmed. If a command expects the report by a set time after the call, the delays that matter to it are the ones past that time.

**If not** if subscribers read the time of incident itself, close A61 as disproved, and tell Item 44 that a wrong time of incident misleads them as well as our measures. If none of them needed the late reports sooner, close A53 as disproved, rescore Epics 20 and 27 and Item 44 down, and ask the product owner whether Item 44 is still needed.

---

## Item 94 — If a unit's data were ready tomorrow, how soon could its reporters try the product?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Feasibility · **For** unit reporter · **Tests** A68, *the remaining units can be added within quarters* · **Gate** Before launch · **Blocked by** nothing

**We believe** that once a unit's reportables are known, the product team can add it and put the product in its reporters' hands quickly enough to add the roughly 20 operational units that don't publish yet within months to quarters, as the product owner plans (see A68).

**To find out** alongside Epic 32's delivery, the product team adds a placeholder unit on the copy of the product on NIPR, end to end: its reportables, its command, its reporters' permissions, its page and the release. It times each step, the way units are added today and again once Item 87, *Get a new reportable offered without waiting on an engineer*, and Item 91, *Report from a page generated for my unit*, are done, and lists what it needs from each unit before it can start.

**We'll know** when we know how long one unit takes from its data to its reporters trying the product, which step takes longest, and what each unit must supply. If 20 units fit the product owner's plan, close A68 as confirmed.

**If not** close A68 as disproved, rescore Epic 32's complexity, raise the work on the step that takes longest, such as Item 91's generated page, and ask the product owner which units come first.

---

## Item 86 — Who should keep units and their reportables up to date?

**Epic** Epic 38 — Add my unit's reportables without the product team · **Kind** Requirement · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** the product owner will name people outside the product team, at the command with tactical control or at the unit, to add units and their reportables and change the status levels they allow, so that the published dataset grows without the product team as the gate. Which of the options for who maintains the product leadership chooses decides it (see the options brief).

**To find out** before Epic 38's delivery starts, once S9LA's leadership has given its steer on the options brief, we ask the product owner whether anyone outside the product team will keep units and reportables up to date, who, and for which units, and we ask those people whether they would.

**We'll know** when the product owner names at least one person outside the product team, and that person says they would make the changes for their units. Who they are, and how their units' changes reach the product today, is the baseline for 38.V1, the epic's *Outcome reached* case.

**If not** delete Epic 38: the product team keeps the data with Warp Core's own tools under Epic 23, *Keep each unit's list of systems as data, not code*, and no form is needed.

---

## Item 17 — Does any subscriber need to see which reports share an incident?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** some subscriber needs to see which reports come from the same incident, and today the reporter explains the connection in each status reason or by phone. Reporters already record and submit an incident's changes together (see Epic 28, *Report an incident's status changes together*), but each reaches subscribers as its own report, and subscribers haven't asked for them to be grouped.

**To find out** we ask watch officers and the other subscribers, such as HQ, whether anyone groups reports by incident, for example for later analyses, who does it, why, and what else they would need. Epic 1, *Report once, reach every subscriber*, is live, so we also count the status reasons in the published dataset over the sample period that refer to another reportable's change.

**We'll know** when a named subscriber groups reports by incident and says why. Their answer names Epic 19's user and what it must do, and the count is the baseline for 19.V1, the epic's *Outcome reached* case.

**If not** delete Epic 19.

---

## Item 84 — Do the published reports say what is broken and when it will be back?

**Epic** Epic 37 — See which part of a system is broken · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** watch officers need to know which part of a system is broken, when it will be back and what is being done, and that the report fields give them the last two, in the ETRO and the actions taken, but not the first as a value their products can show. SPACEFOR-NORTH, a component command, asked on 30 September 2026 to go from a system's status to which part is broken, the fix time and its maintenance history. Its staff are writing down, with the units being presented to it, what they need reported, and agreed to send it to the product team. In a follow-up, its new operations cell asked, at the most basic level, for OPSCAP and SYSCAP, personnel and maintenance windows, and the component command will send example dashboards before saying what data it needs.

**To find out** before Epic 37's delivery starts, we read SPACEFOR-NORTH's requirements and example dashboards when they arrive. We count, from the published dataset over the sample period, the reports of SYSCAP reportables below FMC whose status reason names a part of the system. We ask watch officers at SPACEFOR-NORTH and at CSpOC to read a sample of published reports and say what is missing, how often they asked a unit or CSpOC which part was broken, and what they mean by a system's maintenance history, personnel and maintenance windows.

**We'll know** when watch officers say which part is broken is what the reports leave out, and few status reasons name it. That confirms Epic 37's problem, and the share and the count of questions are the baselines for 37.V1, the epic's *Outcome reached* case.

**If not** if status reasons already name the part, or watch officers don't need it as its own value, delete Epic 37. If by maintenance history they mean a reportable's earlier reports, show them where those are in the published reports. If they mean records kept in a maintenance system, add an epic to the roadmap to publish them. If they need the status of a unit's personnel, or its planned maintenance windows, add an epic to the roadmap for each.

---

## Item 83 — Where does the component command learn why a unit is down?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** watch officer · **Tests** Problem is real, A59, *a component command builds its own view of the reports*, and A60, *readers know what each status level means* · **Gate** Before launch · **Blocked by** nothing

**We believe** a component command building on Maven can show that a unit's reportable is down but not why, and learns why second-hand. SPACEFOR-NORTH, a component command, told us on 30 September 2026 that its products show only a colour for a unit's status, and that it learns why from CSpOC, second-hand reporting and status scraped from another command's page. Its staff agreed to send links to its page on Maven and to the page it scrapes. In a follow-up, its staff said they pull unit status from many places, including chat, three times a week to brief their commander, and its new operations cell, which has a small staff, said it updates its status page on Maven by hand from each status email. We also believe the component command's own team would add the published reports to its products once they reach Maven (see A59), and that watch officers read each status level as the unit that reported it meant it (see A60), though the command with tactical control sets the levels, and SPACEFOR-NORTH's staff asked what a white status is.

**To find out** alongside Epic 32's delivery, and before it launches, the product team reviews SPACEFOR-NORTH's pages from the links its staff send, and lists where each shows unit status and its reasons from. It asks SPACEFOR-NORTH's staff who builds their page on Maven and whether they could add the published reports to it, and whether the operations cell could build its status page on the published dataset instead of by hand. It lists every colour or level their pages show, and asks their watch officers which status level each stands for and what it means, to compare with the levels the reportables allow.

**We'll know** when the product team has the list of SPACEFOR-NORTH's sources for unit status and its reasons. If they are second-hand, the problem is confirmed, and the list is the baseline for 32.V3, the epic's *Outcome reached* case for the component commands. If SPACEFOR-NORTH's team says it can add the reports to its page, close A59 as confirmed. If their watch officers read each level as the reportables define it, close A60 as confirmed.

**If not** if SPACEFOR-NORTH already learns why from the published reports, drop 32.V3 from Epic 32. If their team cannot build a view of them, close A59 as disproved and ask the product owner what the component command needs, since *What subscribers build* in spec.md leaves the view to subscribers. If their watch officers read the levels differently, close A60 as disproved and add an epic to the roadmap to publish what each status level means, with its classification.

---

## Item 59 — Can the end-to-end tests run in Warp Core Secret?

**Epic** Epic 34 — Get changes to the product without waiting on manual testing · **Kind** Feasibility · **For** unit reporter · **Tests** A45, *end-to-end tests can run in Warp Core Secret* · **Gate** Anytime · **Blocked by** nothing

**We believe** the end-to-end tests that run on the copy of the product on NIPR can also run against the product in Warp Core Secret, where reporters use it.

**To find out** the product team tries it on SIPR. First a small script checks whether a browser can be opened there to drive the product. If it can, we carry the tests' files and dependencies up from NIPR, because SIPR can't download them as NIPR can, and try a run in Warp Core Secret, with placeholder data kept out of reporters' units. We don't know the exact commands that let a script run on a SIPR machine, so trying a few is part of the work. Record which ones worked.

1. On base, open this item and copy it, so it can be followed on a SIPR machine without this repo.
2. On the SIPR machine, save this script as `Open-Browser.ps1`:

```powershell
param (
    [Parameter(Mandatory=$true)]
    [string]$Url,

    [Parameter(Mandatory=$false)]
    [ValidateSet('chrome', 'edge', 'firefox')]
    [string]$Browser = 'chrome'
)

switch ($Browser) {
    'chrome'  { Start-Process "chrome.exe" $Url }
    'edge'    { Start-Process "msedge.exe" $Url }
    'firefox' { Start-Process "firefox.exe" $Url }
}
```

3. Run it with the product's address in Warp Core Secret, and each browser the machine has, from PowerShell: `powershell -ExecutionPolicy Bypass -File .\Open-Browser.ps1 -Url <address> -Browser edge`
4. If PowerShell won't run it, save this beside it as `Open-Browser.cmd`, the same wrapper as the tests' `Run-Tests.cmd`, and run `Open-Browser.cmd -Url <address> -Browser edge` from a command prompt:

```bat
@echo off
rem Runs Open-Browser.ps1 on machines that don't allow PowerShell scripts. The execution policy is set to Bypass for
rem this one PowerShell process only; the machine's execution policy doesn't change. Takes the same arguments as
rem Open-Browser.ps1 and exits with its exit code.
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Open-Browser.ps1" %*
exit /b %ERRORLEVEL%
```

5. If a browser opens on the product, carry the tests' files and dependencies up from NIPR and run them in Warp Core Secret with `Run-Tests.cmd`, against placeholder units only.

The try succeeds step by step when:

- **Given** This item, opened on base · **When** The product team copies it to a SIPR machine · **Then** They can follow every step there without this repo
- **Given** `Open-Browser.ps1` saved on a SIPR machine · **When** They run it from PowerShell with `-ExecutionPolicy Bypass` and the product's address · **Then** A browser opens on the product
- **Given** `Open-Browser.cmd` saved beside `Open-Browser.ps1` · **When** They run it from a command prompt with the product's address · **Then** A browser opens on the product

**We'll know** when a run checks the covered workflows in Warp Core Secret without touching real status data. Close A45 as confirmed, and add a delivery item to run the tests there, with the commands that worked.

**If not** close A45 as disproved, whether the script can't open a browser or the dependencies can't be brought up. The covered workflows stay checked only on NIPR, as Epic 34's output says, and we ask the product owner whether a change should be checked by hand in Warp Core Secret before it reaches reporters.

---

## Item 60 — What is left when submitting in one go fails?

**Epic** Epic 28 — Report an incident's status changes together · **Kind** Feasibility · **For** unit reporter · **Tests** A48, *a failed submit in one go can be retried* · **Gate** Anytime · **Blocked by** nothing

**We believe** that when a reporter records status changes and submits their reports in one go, and submitting fails after the status changes are saved, the reporter can still submit those reports, or nothing is left saved and they record them again.

**To find out** the product team, on the copy of the product on NIPR with placeholder data, records two status changes and submits their reports in one go, makes submitting fail after the status changes are saved, and looks at what the unit page offers the reporter and what the private dataset holds.

**We'll know** when the reporter can submit the reports again, or the private dataset holds no status change from the failed attempt. Close A48 as confirmed, and add to Epic 28's output and test cases what a failed submit in one go leaves.

**If not** close A48 as disproved, ask the product owner what the reporter should be left with, such as a draft for each status change, and add a delivery item to Epic 28 for it.

---

## Item 26 — Do subscribers call about invalidated reports?

**Epic** Epic 21 — Say why I invalidated a report · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** subscribers cannot tell why a report was invalidated, or whether a replacement is coming, and call the unit to ask in the middle of the incident.

**To find out** now that Epic 11, *Invalidate a report whose status change was wrong*, is live, we count over the sample period the calls and messages that units which invalidated a report got asking about it.

**We'll know** when some are found. The count is the baseline for 21.V1, the epic's *Outcome reached* case.

**If not** delete Epic 21.

---

## Item 56 — Which operational units, and which of their statuses, does each command need?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before launch · **Blocked by** nothing

**We believe** the commands that CFC's operational units are presented to or retained by depend on the status of the units that don't publish to the published dataset yet, starting with the component commands that Mission Delta 3's (MD3's) units are presented to. Their watch officers get it second-hand, by phone, chat, email or from other commands' pages, so each of those units is asked for its status by every command that needs it, and the status they get may be late or wrong. The product owner confirmed on 6 October 2026 that every operational unit must publish, and the talks with the component commands so far are promising.

**To find out** alongside Epic 32's delivery, and before each unit launches, we keep meeting the commands its units are presented to or retained by, starting with the component commands MD3's units are presented to, such as SPACEFOR-NORTH. We ask their watch officers which units they need status from, which of those units' statuses they need, how they get each one's status today, how often they call or message it, how up to date and how accurate that status is, whether it is enough to decide on, and whether they would read it from the published dataset in their own products.

**We'll know** when each command has named the units and statuses it needs, and says it would read them from the published dataset. The units, their statuses, and how often each is called or messaged, are the baseline for 32.V1, the epic's *Outcome reached* case, and the order in which Epic 32 adds units. How up to date and accurate their status is today, and whether it is enough to decide on, is the baseline for 32.V5.

**If not** if a command needs none of its units' status, we leave it out of 32.V1. If none of them does, we rescore Epic 32 and ask the product owner which units should still join the product.

---

## Item 97 — How do reporters feel about reporting through the product?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** unit reporter · **Tests** A67, *reporters keep using the product they report through* · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters at the units that publish today find the product easy enough to keep reporting through it, rather than avoiding it and reporting by phone or email (see A67). If they avoid it, the published status falls out of date and stops being worth deciding on, however many units join.

**To find out** with Sagar, we ask reporters at the units that publish today how frustrating they find reporting through the product, and for a sentiment score, and ask them again once new units join, so the first answers are the baseline.

**We'll know** when we have the baseline, and reporters say they choose the product over phone or email. Close A67 as confirmed.

**If not** close A67 as disproved, list what frustrates reporters most, and add an epic to the roadmap for each frustration that makes them avoid the product.

---

## Item 43 — Does every part built with code have an owner after handoff?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A36, *every part built with code has an owner after handoff* · **Gate** Before launch · **Blocked by** nothing

**We believe** every part of the product that the product team cannot change without code has an owner who will fix it after handoff. Who that is, is a decision for S9LA's leadership, set out in the options brief: the engineers S9LA contracts, Rise8 or another firm, maintaining it alongside their other projects, the platform developers who already build CSpOC's and NSDC's products, or a named owner for each part, such as the platform owners or the owners of the shared identity service.

**To find out** before handoff, we ask S9LA's leadership, with the options brief, who owns each part of the product built with code, and ask each owner it names to agree to fix their part. The parts include the live permission check of Epic 6, *Change only the units I have permission for*, including who creates the groups and permissions an update to the shared identity service expects, as Rise8 did in summer 2026 while several units could not report for a day or two, the failure notifications of Epic 30, *Get a failed submission fixed without reporting it*, the activity dashboards of Epic 31, *Keep reports reaching my command's network*, if they are built with code, and the end-to-end tests of Epic 34, *Get changes to the product without waiting on manual testing*.

**We'll know** when every part has an owner who agrees, Rise8 or another. Close A36 as confirmed, and if Rise8 keeps any part, correct the glossary's *Product team* entry to say which.

**If not** close A36 as disproved, and take each part with no owner back to S9LA's leadership, to rebuild with low-code tools or name another owner from the options brief. Either way, the escalation list from Item 66, *Find the fix for a reported problem from its notification*, names only owners who agreed.

---

## Item 6 — Do reporters send the same status more than once?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters re-send the same status to several recipients and channels after calling the command with tactical control, and each copy takes them away from the incident.

**To find out** we take the units' own email and chat records over a sample period before the product was in use, and count how many recipients and channels each status was sent to after the call to the command with tactical control, and the time from the incident to the last copy. Copies sent by phone aren't in the records, so the counts are a floor.

**We'll know** when they send the same status to more than one recipient or channel. The counts and times are the baselines for 1.V1 and 1.V2, the epic's *Outcome reached* cases.

**If not** ask the product owner whether one published dataset is still worth it for subscribers alone, and rewrite Epic 1's user outcome.

---

## Item 62 — What does a reportable missing from the product cost?

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch · **Blocked by** nothing

**We believe** changes to units' reportables are rare, but some must reach the product when they happen, such as the status levels a new command sets when it takes tactical control of a unit. Until the product has them, the reporter reports those reportables the old way, and subscribers reading the published dataset find a reportable missing, or a status in levels the command no longer uses, and call the unit. Whoever maintains the product, a change that needs code waits longest, and with no engineer on the product team it could wait until one is found (see A29, *the team taking over uses only low-code tools*).

**To find out** before Epic 23 launches, so the baseline comes from today's reporting, we ask the product owner which changes to a unit's reportables must reach the product, and by when. We ask the reporters and watch officers of the units whose reportables changed most recently how they reported and read those reportables during the days the product lacked them.

**We'll know** when some changes must reach the product sooner than a change in code and a release could make them, or reporters reported outside the product and watch officers called the unit while it lacked them. How they reported during that wait is the baseline for 23.V1, the epic's *Outcome reached* case.

**If not** rescore Epic 23 down: keeping reportables as data is needed whoever maintains the product, so its Value falls to what a change without code saves.

---

## Item 93 — Can CSpOC build the view it needs in OPS 360 from the published data?

**Epic** Epic 40 — Open the OPSCAP dashboard at the tab I need · **Kind** Feasibility · **For** watch officer · **Tests** A66, *CSpOC builds its own view of the reports* · **Gate** Anytime · **Blocked by** nothing

**We believe** CSpOC's development team can build the view its watch officers need in OPS 360 from the published dataset and the views Warp Core already has for reading reports, and keep it up, because CSpOC's choice of which systems and statuses it wants changes rarely. CSpOC's team already reads the published dataset, but didn't know about those views, and worries a view of its own would be hard to keep up. S9LA's leadership agreed that the product team helps CSpOC build it, alongside Epic 40's links.

**To find out** now that Epic 40's links are released, the product team works with OPS 360's developer on SIPR. It shows them the published dataset and the platform's views for reading reports, and records which parts of the view CSpOC's watch officers need those give, which they don't, and what the developer builds in OPS 360. Over the sample period after the view is built, we ask the developer each time it needed a change, and why.

**We'll know** CSpOC's watch officers read the view in OPS 360, and it needs changing only when CSpOC changes which systems or statuses it wants. That closes A66 as confirmed, and we ask the product owner whether Epic 40's links should stay.

**If not** we list what the view needs that the published dataset doesn't hold, and add an epic to the roadmap for anything only the product can publish. We close A66 as disproved, and rescore Epic 40, since the OPSCAP dashboard would stay where CSpOC reads the detail.

---

## Item 41 — Is the team taking over cleared for every reportable?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A30, *the team taking over is cleared for every reportable* · **Gate** Before launch · **Blocked by** nothing

**We believe** the team taking over the product at handoff is cleared for every reportable's classification, so it can add and change restricted reportables. Rise8, the product team until then, is cleared for every one, so nothing built before handoff is at risk.

**To find out** once the product owner names the team taking over, which they have not yet done, we compare their clearances and markings with every reportable's classification.

**We'll know** when someone on the team holds the markings for every classification. Close A30 as confirmed.

**If not** close A30 as disproved, and name who adds and keeps restricted reportables up to date after handoff, in Epic 26's escalation list.

---

## Item 88 — Does the team taking over know Palantir Foundry?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A64, *the team taking over knows Palantir Foundry* · **Gate** Before launch · **Blocked by** nothing

**We believe** that, at minimum, the team taking over the product has experience with Palantir Foundry, the platform Warp Core runs on. The product team judges that most triage needs coding experience, so the triage guide from Item 66, *Find the fix for a reported problem from its notification*, is written for a reader who knows Foundry, and passes fixes that need code to the escalation list.

**To find out** once the product owner names the team taking over, which they have not yet done, we ask each member what they have built or changed in Foundry, alongside the check of their clearances in Item 41, *Is the team taking over cleared for every reportable?*

**We'll know** when each member who will triage problems has built or changed resources in Foundry, such as datasets, pipelines, forms or pages. Close A64 as confirmed.

**If not** close A64 as disproved, add teaching Foundry to the handover period from Item 68, *Get each problem fixed with Rise8 during the handover period*, and rescore Epic 26.
