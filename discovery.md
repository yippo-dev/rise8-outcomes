# Discovery

This is the product team's list of open questions about the epics. The questions ask whether an epic's problem is real, whether it can be built and kept working, and what it must do. Each question is a discovery item. Each one proves something about an epic's value to the unit reporter or the watch officer. Its result rescores the epic, closes an assumption, or gives a validation case its baseline. backlog.md holds the slices we build, the roadmap epics and the open assumptions. The team works this list beside the backlog.md list. spec.md describes what the product already does, and its glossary defines the terms used here. Done and withdrawn items are in archive/done-items.md.

This document has no links or tables, so it pastes into Palantir Foundry. To find an item, search for its ID exactly as written, such as "Item 15". Or jump to its heading in the outline. Items here share their numbers with the items in backlog.md. So if an item isn't here, it is in backlog.md. Every epic and assumption is in backlog.md too.

Delivery is the default. In our world it is often faster to deliver a slice and find out than to ask. So discovery is only for what a slice can't answer safely. Two guides keep the balance. First, a roadmap epic whose delivery hasn't started has at most one discovery item. That item is the question that could delete the epic or stop it being built. If the epic needs more, its first slice is too big. So we find a thinner slice that none of the answers can change. Second, open discovery items should not outnumber the open items in backlog.md. When they do, we turn questions into probes. We move questions that need the running product into validation cases. And we withdraw questions whose answer would change nothing we are about to build.

Each discovery item has a kind:

- **Value.** Whether the epic's problem is real, measured against today's reporting. Its result is the baseline for the epic's *Outcome reached* case.
- **Feasibility.** Whether the epic can be built and kept working. We ask the platform owners, the owners of the shared identity service or the product team.
- **Requirement.** What the epic must do. We ask the product owner or read it from the governing reporting instruction.

Each also has a gate, which says what waits for it:

- **Before delivery.** It blocks the items in backlog.md that its answer could change. It blocks them only because building on a wrong guess would be unsafe or costly to undo. A wrong guess could expose a reportable to someone not cleared for it. It could let someone change a unit they have no permission for. Or it could change a field subscribers already build on. Or the answer could delete an epic whose thinnest slice costs more than asking. Sometimes backlog.md has fewer ready items than the team can build at once. Whenever that happens, a probe starts the highest-scoring roadmap epic that allows one. Or the next epic whose *Before delivery* items are done starts its delivery. This way engineers learn by building rather than wait.
- **Before launch.** Delivery goes ahead alongside it, but the epic isn't released to users until it is done. Baselines use this gate because they must be taken before the product changes today's reporting. A question that one person can answer within days also uses this gate. The team builds the slice on the likeliest answer while the question is asked.
- **Anytime.** Nothing waits for it. Either its epic is already delivered, or its answer changes another epic. An answer that changes a delivered epic adds an item to backlog.md.

## Discovery priority

Score = (Stake × Odds) ÷ Effort, for every item. A discovery item ships nothing. So its Stake (1–5) is the build its answer could save from waste. Stake is the epic's Value when the answer could delete or rewrite the epic. It is less when the answer changes only part of the epic. It is never more than the epic's Complexity when the epic's thinnest slice can be undone safely, because it is cheaper to deliver a cheap epic and find out. For a delivered epic, Stake is the size of the change the answer would cause. Odds (1–3) is how likely the answer is to change what we build. For an assumption, Odds is the assumption's Uncertainty. Effort (1–5) is how long the answer takes and how many people it needs. Effort is 5 for an item that has to wait for another epic to go live.

We ask questions in the order of what their answers are worth, by score, highest first, whatever the epic. This way a cheap question about a part of the vision isn't buried behind the hard epic it might lead to. Ties go first to an item that blocks another. Next comes the item that can delete its epic, then the higher stake, then the lower effort. No item comes before an item that blocks it. An item is ready when everything blocking it is done. The team works this list from the top, beside backlog.md's. It takes up as many ready items as it can at once.

**Item 44 — Why are reports submitted days to months after the incident?** · Score 6.00
- **Epic** Epic 20 — Get a draft from a system's own status; Epic 17 — See how long a draft has been waiting · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 4.** Epic 20 has complexity 5. It is rescored or rewritten for the cause reporters name. Epic 17 is deleted if the call comes first. If reporters name a cause of recording delay that no epic fixes, we add an epic for it. This is the one question each epic asks before its delivery starts. Tests A50, *the call comes first*, A51, *the time of incident is the real one*, and A52, *late recording is local*.
- **Odds 3.** The product's data shows most of the wait comes before the status change is recorded. It doesn't show why, or how many reports wait longest.
- **Effort 2.** A query of each report's recording delay in the product's data, and questions to reporters at several units.

**Item 3 — Does the time of incident matter to the commands and other subscribers?** · Score 6.00
- **Epic** Epic 10 — Record a status change · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 4.** Epic 10 is delivered. But some units take days to record a report. If no subscriber needs a report sooner than that, these lose most of their value: Epic 20, *Get a draft from a system's own status*, Epic 27, *See the drafts I left waiting*, and Item 44, *Why are reports submitted days to months after the incident?*. Tests A61, *commands need the current status, not the time of incident*, and A53, *the late reports are the ones commands need*.
- **Odds 3.** A61's and A53's uncertainty: the command with tactical control hears of each change on the unit's call. But one component command's operations cell says a report days late puts the mission at risk.
- **Effort 2.** Questions to the watch officers of the commands with tactical control of the slowest units and of a few other subscribers

**Item 129 — Which commands' products would show an invalidated report as current?** · Score 6.00
- **Epic** Epic 49 — Read only the reports that still stand, without my command building a filter · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 3.** The answer could delete Epic 49. Its slice is a new published output that subscribers build on. So the slice can't be undone safely, and the stake is the epic's whole Value.
- **Odds 2.** We don't know whether any subscriber's product reads the published reports, or how it picks the reports it shows. On the TOP SECRET network, NSDC reads only the published reportables.
- **Effort 1.** A few questions to each subscriber's development team, asked with Item 103's notice about the invalid field. Also the platform owners' record of which products read the published reports.

**Item 134 — Would component field commands join the published reportables to their data by weapon system ID?** · Score 4.50
- **Epic** Epic 50 — Join my command's data to each published system by its weapon system ID · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** The answer could delete or rewrite Epic 50. Its slice adds a field to the published dataset. That field can't be undone once subscribers build on it, so the stake is the epic's whole Value. Tests A83, *component field commands key their data on weapon system ID*.
- **Odds 3.** A83's uncertainty. It is only the product team's belief.
- **Effort 2.** Questions to two component field commands, in meetings that Item 56 already holds, and to 4 EWS.

**Item 99 — Which units need to report on the TOP SECRET network, and why?** · Score 4.50
- **Epic** Epic 41 — Report my unit's status on the TOP SECRET network · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** Epic 41 is deleted if no unit needs to report there, so its whole Value of 3 is at stake. Its thinnest slice runs the product on a second network, which costs far more than asking.
- **Odds 3.** Only the product team's expectation.
- **Effort 2.** Questions to the product owner, and to the units they name.

**Item 84 — Do the published reports say what is broken and when it will be back?** · Score 4.50
- **Epic** Epic 37 — See which part of a system is broken · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** Epic 37 is deleted if status reasons already name the broken part. It is also deleted if watch officers don't need the broken part as its own value. So its whole Value of 3 is at stake. The epic adds a field to the published dataset. That field can't be taken back once subscribers build on it, so we can't deliver the epic to find out.
- **Odds 3.** Only one reader and one joining unit have asked for the broken part. The reader's operations cell asked instead for personnel and maintenance windows. These may add epics rather than change this one. Maintenance windows are now Item 110's question.
- **Effort 2.** A count of status reasons in the published dataset. The component command's requirements, when they arrive. Questions to watch officers at two commands, and to 4 EWS's reporters at a meeting already planned.

**Item 126 — Do watch officers need to know what each system is, and where do they learn it today?** · Score 4.50
- **Epic** Epic 47 — Know what each system is and why it matters · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** Epic 47 is deleted if watch officers already know what each system is, or if they don't need it in their views. Its field can't be undone once subscribers build on it, so its whole Value of 3 is at stake.
- **Odds 3.** Only one developer has asked, and he isn't a watch officer.
- **Effort 2.** Questions to watch officers at two commands. A look at how two views describe the reportables, alongside Item 111's working sessions.

**Item 127 — Would a command accept an acknowledgement in its product instead of the call?** · Score 4.50
- **Epic** Epic 48 — See that my command has my report · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** Epic 48 is deleted if reporters call first for another reason, or if no command would accept an acknowledgement in its product. Its thinnest slice is a new way in for subscribers' products, which costs far more than asking. So its whole Value of 3 is at stake.
- **Odds 3.** One unit told us, and no command has been asked.
- **Effort 2.** Questions to reporters at a few units, and to the watch officers of two commands.

**Item 110 — Where does a unit's planned maintenance come from, and would the unit publish it once?** · Score 3.00
- **Epic** Epic 45 — See a unit's planned maintenance beside its status · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** Epic 45 is deleted or rewritten if units won't record their windows once. The same happens if the schedule is better taken from a tool that already holds it. So its whole Value of 3 is at stake. Its thinnest slice adds data to the published dataset that subscribers will build on, so it can't be undone. Tests A75, *a unit will record its planned maintenance once, in the product*.
- **Odds 3.** A75's uncertainty: CSpOC told us units schedule maintenance in their own ways, and nobody has asked them.
- **Effort 3.** Working sessions with CSpOC's team on SIPR, which it offered, then questions to reporters at a few units.

**Item 86 — Who should keep units and their reportables up to date?** · Score 3.00
- **Epic** Epic 38 — Add my unit's reportables without the product team · **Kind** Requirement · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 38 is deleted if nobody outside the product team will keep the data. So its whole Value of 2 is at stake. Its form can be taken down again. Tests A73, *a command will keep its own units' reportables*.
- **Odds 3.** Only our belief: the people we meet at commands build views rather than maintain inputs. Also, the answer is leadership's choice between the options for who maintains the product.
- **Effort 2.** One question to the product owner and to the people they name. But it waits on leadership's steer on the options brief.

**Item 17 — Does any subscriber need to see which reports share an incident?** · Score 3.00
- **Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 19 is deleted if no subscriber does. Its value is small, because subscribers haven't asked for reports to be grouped.
- **Odds 3.** Only our belief.
- **Effort 2.** Questions to watch officers and other subscribers. A count of status reasons in the published dataset, now that Epic 1, *Report once, reach every subscriber*, is live.

**Item 56 — Which operational units, and which of their statuses, does each command need?** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 3.** The answer decides which units, and which of their statuses, Epic 32 adds first. It is the baseline for 32.V1 and 32.V5. It also tests A71, *MD3's component commands read on Maven Top Secret*. A71 decides whether Item 89, *Read every report on Maven Top Secret, beside each unit's status*, is built. It tests A72, *readers who need only CFC's status read it on the OPSCAP dashboard*. A72 decides whether the dashboard should reach Maven. And it tests A80, *publishing doesn't bypass a command's escalation*, and A81, *each unit has one command with tactical control*. Either of these could add to Epic 32. It doesn't decide whether Epic 32 is built, because the product owner confirmed on 6 October 2026 that every operational unit must publish.
- **Odds 3.** A80's and A81's uncertainty. Only one unit, 4 EWS, has told us how a change goes up to a command's leadership, or that its crews deploy under several commands. Each command may also need only some of its units' statuses, or statuses they don't report today.
- **Effort 3.** Meetings with each command the units are presented to or retained by. We start with the component commands that MD3's units are presented to.

**Item 83 — Where does the component command learn why a unit is down?** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** The answer can't delete Epic 32, but it is the baseline for 32.V3. A component command may not be able to build its own view, or may read the status levels differently. Either case adds an epic. Tests A59, *a component command builds its own view of the reports*, and A60, *readers know what each status level means*.
- **Odds 3.** A59's and A60's uncertainty: the operations cell has a small staff. A reader has already asked what one colour on their own pages means.
- **Effort 2.** A review of the component command's pages from the links its staff send, and questions to its staff and watch officers.

**Item 59 — Can the end-to-end tests run in Warp Core Secret?** · Score 3.00
- **Epic** Epic 34 — Get changes to the product without waiting on manual testing · **Kind** Feasibility · **Gate** Anytime · **Blocked by** nothing
- **Stake 2.** Epic 34 is delivered. If the tests can run where reporters use the product, the epic gains a delivery item that runs them there. Tests A45, *end-to-end tests can run in Warp Core Secret*.
- **Odds 3.** A45's uncertainty: nobody has tried.
- **Effort 2.** A small script on SIPR that opens a browser. Then time to carry the tests' files and dependencies up from NIPR, because SIPR can't download them.

**Item 60 — What is left when submitting in one go fails?** · Score 3.00
- **Epic** Epic 28 — Report an incident's status changes together · **Kind** Feasibility · **Gate** Anytime · **Blocked by** nothing
- **Stake 1.** Epic 28 is delivered. It gains a rule for what a failed submit in one go leaves. It also gains a delivery item if the reporter is left stuck. Tests A48, *a failed submit in one go can be retried*.
- **Odds 3.** A48's uncertainty: nobody knows what is left today.
- **Effort 1.** The product team forces one failed submit on the copy of the product on NIPR.

**Item 111 — Which site is each system, and is it the product's to publish where it is?** · Score 2.00
- **Epic** Epic 46 — See where each system is, by the name my command gives it · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** Epic 46 is deleted if no command needs it beyond its own mapping. It is rewritten if shared records of sites already exist on Maven, or if a location can't be published at the reportable's classification. Its fields can't be undone once subscribers build on them, so its whole Value of 3 is at stake.
- **Odds 2.** Two developers built two commands' views, CSpOC's and SPACECOM J3's. Both map the published reportables by hand. Neither found a shared record of sites to point to. We still don't know whether a location may be published at its reportable's classification.
- **Effort 3.** Working sessions with the developers on SIPR, and questions to the platform owners and the product owner.

**Item 97 — How do reporters feel about reporting through the product?** · Score 2.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 2.** The answer adds epics for what frustrates reporters, but doesn't change Epic 32. Tests A67, *reporters keep using the product they report through*.
- **Odds 2.** A67's uncertainty: reporters have used the feedback tool to report problems. But nobody has asked how they feel about reporting.
- **Effort 2.** Questions to reporters at the units that publish today, with Sagar.

**Item 43 — Does every part built with code have an owner after handoff?** · Score 1.50
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 1.** The answer changes only who Epic 26's escalation list names, not what is built. Handoff is quarters away, though a part with no owner stops working after handoff. Tests A36, *every part built with code has an owner after handoff*.
- **Odds 3.** A36's uncertainty: S9LA's leadership has not chosen among the owners the options brief sets out.
- **Effort 2.** A decision from S9LA's leadership, and agreement from each owner it names.

**Item 26 — Do subscribers call about invalidated reports?** · Score 1.20
- **Epic** Epic 21 — Say why I invalidated a report · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 21 is deleted if subscribers don't call. Its complexity is only 1. But it adds a field to the published dataset, and that field can't be undone once subscribers build on it. So we can't deliver the epic to find out.
- **Odds 3.** Only our belief.
- **Effort 5.** It waits for Epic 11, *Invalidate a report whose status change was wrong*, to go live. Then we find the units that invalidated a report in the product's data, and ask them questions.

**Item 6 — Do reporters send the same status more than once?** · Score 1.00
- **Epic** Epic 1 — Report once, reach every subscriber · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 3.** Epic 1 is the product and is delivered, so the answer changes nothing we build. But it gives baselines to 1.V1 and 1.V2, the epic's *Outcome reached* cases. Those baselines are the evidence leadership needs that the product changed reporting.
- **Odds 1.** The product owner has described the re-sending, so the answer is unlikely to change the epic.
- **Effort 3.** Counting a sample period of units' email and chat records.

**Item 62 — What does a reportable missing from the product cost?** · Score 1.00
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** Epic 23 is rescored down if no change to a reportable must reach the product sooner than a code change and a release could make it. But the epic is kept whatever the answer, because reportables must be kept as data whoever maintains the product. Its complexity is 1, so little build is at risk.
- **Odds 1.** Changes are rare. Moving reportables into data is worth doing whatever a missing one costs. So the answer changes the epic's score, not whether we build it.
- **Effort 2.** A question to the product owner, and questions to the reporters and watch officers of the units whose reportables changed most recently.

**Item 41 — Is the team taking over cleared for every reportable?** · Score 0.80
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** If not, restricted reportables cannot be kept up to date after handoff. Item 67, *Give the team taking over the access it needs*, also waits for this answer. But Epic 26's Value is 2 now that handoff is quarters away. Tests A30, *the team taking over is cleared for every reportable*.
- **Odds 2.** A30's uncertainty: Rise8, the product team until handoff, is cleared for every reportable. So only the team taking over is in doubt.
- **Effort 5.** Nothing can be compared until the product owner names the team taking over, which they have not yet done.

**Item 88 — Does the team taking over know Palantir Foundry?** · Score 0.80
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** The triage guide is written for a reader who knows Foundry. If the team doesn't, the guide and the handover period change, though the map doesn't. Epic 26's Value is 2 now that handoff is quarters away. Tests A64, *the team taking over knows Palantir Foundry*.
- **Odds 2.** A64's uncertainty: Foundry experience is the least we assume the team has. But nobody can check it until the product owner names the team.
- **Effort 5.** Nothing can be asked until the product owner names the team taking over, which they have not yet done.

---

## Item 44 — Why are reports submitted days to months after the incident?

**Epic** Epic 20 — Get a draft from a system's own status • Epic 17 — See how long a draft has been waiting · **Kind** Value · **For** unit reporter · **Tests** A50, *the call comes first*, A51, *the time of incident is the real one*, and A52, *late recording is local* · **Gate** Before delivery · **Blocked by** nothing

**We believe** reports reach the published dataset long after the incident because the status change is recorded late. In the product's data from March to July 2026, each unit's median recording delay was typically about 10 minutes. It was over an hour in 18 of 108 unit-months. Those came from a few units that recur from month to month. Once a status change was recorded, the typical draft was submitted within about 2 minutes. Publishing took no measurable time. These are medians, so they hide the reports that waited longest. We believe three things. Recording waits because the reporter first calls the command with tactical control (see A50). The time of incident that reporters give is the real one (see A51). A few units cause most of the long delays (see A52). On 3 November 2026, 5 SWS Det 1's crew described its order. It troubleshoots and reports in parallel. It reports only once an effect lasts past a time threshold. It calls first, because a call is faster than the product and gets the acknowledgement the command requires. It often sends the first report before it knows the root cause. Item 127 asks whether reporters elsewhere call first for the acknowledgement: *Would a command accept an acknowledgement in its product instead of the call?* Item 63, *See my stale drafts above the list*, covers whether drafts then wait because they are buried. It is a probe for Epic 27, *See the drafts I left waiting*.

**To find out** before Epic 20's delivery starts, we take each report's recording delay from the product's data over the sample period. We count, by unit, the delays over an hour, over a day and over a week. Then we ask reporters at the units with the longest recording delays three questions. What happened between the incident and recording the change? Did they call the command first? Is the time of incident they gave the real one?

**We'll know** when reporters name the cause of each long recording delay. That closes A50, A51 and A52, and says which epic fixes each cause. If the call comes first, no draft exists while the reporter times the call, so delete Epic 17.

**If not** if recording waits for another reason, such as the fault being fixed first or nobody being free to type it, rescore Epic 20 for that reason. If no epic fixes the cause, add an epic for it to the roadmap. If reporters give the time they record as the time of incident, close A51 as disproved. Then tell the product owner that the product's data understates how late reports are. If the long delays sit with a few units only, ask the product owner whether fixing them with those units is better than fixing them in the product.

---

## Item 3 — Does the time of incident matter to the commands and other subscribers?

**Epic** Epic 10 — Record a status change · **Kind** Value · **For** watch officer · **Tests** A61, *commands need the current status, not the time of incident*, and A53, *the late reports are the ones commands need* · **Gate** Anytime · **Blocked by** nothing

**We believe** the command with tactical control is the subscriber that matters most. It needs each unit's current status, not the exact time the status changed (see A61). It also hears of each change on the unit's call within the timing standard. So a report recorded days after the incident may cost it nothing, and may even be what the command expects. But no subscriber sees a change in the published dataset until the unit submits its report. So when a report is recorded days late, every subscriber that didn't get the call sees the old status for days. Those may be the changes a command needed sooner (see A53). On 14 October 2026 CSpOC's combat development team lead, a former watch chief, said CSpOC hears of each change by phone, often in several calls. He said its floor hasn't complained that the published status is late. He said status within single-digit minutes is ideal, though he hasn't worked the floor lately. In the product's data from March to July 2026, a few units typically recorded a change hours or days after the incident. For one of them, the delay was about 5 days. The time of incident starts empty and must be chosen. So for the many status changes recorded within a second or two of their time of incident, their reporters chose that time. Whether it is the real one is Item 44's question (see A51, *the time of incident is the real one*).

**To find out** we work alongside Item 44, *Why are reports submitted days to months after the incident?*, and do this before its answer decides what we build. The product team uses the product's data to list the units with the longest recording delays. It uses the activity dashboard in production to find the command with tactical control of each unit. It keeps both out of this repo. For each unit, it picks that unit's latest late reports, such as a handful recorded about a week after their incident. It then asks the watch officers of that command, and of a few other subscribers that read the unit, such as HQ: did it matter that the report reached you that long after the incident, did you hear of the change sooner some other way, and do you read its time of incident, and for what? We also ask each command with tactical control when it expects the unit's report after the call. That is the command's to set, not S9LA's. The answer says whether a report days later is what the command asked for.

**We'll know** when the commands with tactical control of the slowest units, and the other subscribers we asked, say whether those late reports and their times of incident mattered to them, and why. S9LA's leadership needs their answers to set how up to date the published dataset must be. If they need only each unit's current status, close A61 as confirmed. If any of them needed a late report sooner, close A53 as confirmed. If a command expects the report by a set time after the call, the delays that matter to it are the ones past that time.

**If not** if subscribers read the time of incident itself, close A61 as disproved. Also tell Item 44 that a wrong time of incident misleads them as well as our measures. If none of them needed the late reports sooner, close A53 as disproved. Then rescore Epics 20 and 27 and Item 44 down, and ask the product owner whether Item 44 is still needed.

---

## Item 129 — Which commands' products would show an invalidated report as current?

**Epic** Epic 49 — Read only the reports that still stand, without my command building a filter · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before launch · **Blocked by** nothing

**We believe** some commands' products read the published reports and show each report at its latest version. Once Epic 11, *Invalidate a report whose status change was wrong*, is released, they would show an invalidated report as current until their development team adds a filter.

**To find out** Before Epic 11 is released, and alongside Item 103's notice about the invalid field, we ask the development team of each subscriber that the product owner names. Does its product read the published reports, or only the published reportables? How does it pick the reports it shows? The platform owners tell us which products read the published reports.

**We'll know** At least one product reads the published reports and shows reports at their latest version. The products that do, and the commands that use them, are 49.V1's baseline.

**If not** If no product reads the published reports, or every team would rather filter on the invalid field itself, delete Epic 49 and withdraw Item 130.

---

## Item 134 — Would component field commands join the published reportables to their data by weapon system ID?

**Epic** Epic 50 — Join my command's data to each published system by its weapon system ID · **Kind** Value · **For** watch officer · **Tests** Problem is real, A83, *component field commands key their data on weapon system ID* · **Gate** Before delivery · **Blocked by** nothing

**We believe** the component field commands that MD3's electronic warfare squadrons (EWS) are presented to will need to match each published reportable to their own data on the same weapon systems. CSpOC and NSDC did this by hand. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC told us he renamed at least 70% of the published reportables by hand. We also believe the component field commands' data already names each weapon system by an ID from a list they use. A published weapon system ID would then let them join the two without a mapping of their own (see A83). We have not asked any component field command.

**To find out** before Epic 50's delivery starts, we ask SPACEFOR-NORTH and SPACEFOR-CENT. We use the meetings that Item 56, *Which operational units, and which of their statuses, does each command need?*, already holds with them. We ask their development teams and watch officers what data they keep on the EWS's weapon systems. We ask how they would join the published reportables to it. We ask whether that data carries a weapon system ID, and from which list. We also ask 4 EWS which weapon system each of its reportables belongs to. We ask 4 EWS at what classification each ID may be published.

**We'll know** when the component field commands say they would join on the weapon system ID, and name the list it comes from. Close A83 as confirmed. The baseline for 50.V1, the epic's *Outcome reached* case, is how they would match the published reportables today and how many they would match by hand.

**If not** if they key their data on something else, close A83 as disproved and rewrite Epic 50 for that key. If they need no join, or won't read the published reportables in their own products, delete Epic 50 and tell Item 56.

---

## Item 99 — Which units need to report on the TOP SECRET network, and why?

**Epic** Epic 41 — Report my unit's status on the TOP SECRET network · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** some units need to report a status on the TOP SECRET network. One example is a unit whose reportable is classified above SECRET. Today these units report it there by phone or email, because the product runs only on SIPR.

**To find out** before Epic 41's delivery starts, we ask the product owner which units need to report on the TOP SECRET network. We also ask each unit they name what it reports there, how often, how, and to whom.

**We'll know** when the product owner names at least one unit, and that unit says it reports a status there outside the product. What those units report there today, and how, is the baseline for 41.V1, the epic's *Outcome reached* case.

**If not** delete Epic 41.

---

## Item 84 — Do the published reports say what is broken and when it will be back?

**Epic** Epic 37 — See which part of a system is broken · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** watch officers need to know three things: which part of a system is broken, when it will be back and what is being done. We also believe the report fields give them the last two, in the ETRO and the actions taken. But the fields don't give them the first as a value their products can show. On 30 September 2026, SPACEFOR-NORTH, a component command, asked to start from a system's status and see which part is broken, the fix time and its maintenance history. Its staff are working with the units presented to it to write down what they need reported. The staff agreed to send this to the product team. In a follow-up, its new operations cell asked for the most basic things: OPSCAP and SYSCAP, personnel and maintenance windows. The component command will send example dashboards before it says what data it needs. CSpOC also asked for units' planned maintenance on 14 October 2026. So maintenance windows are now Item 110's question: *Where does a unit's planned maintenance come from, and would the unit publish it once?* On 30 October 2026, 4 EWS, a unit joining the product, told us its equipment usually drives its status. A unit can even drop a level with everything working, because a part broke and it has no spare. 4 EWS said its crews would answer fewer questions if we showed which parts are down and where the spares are in shipping.

**To find out** before Epic 37's delivery starts, we read SPACEFOR-NORTH's requirements and example dashboards when they arrive. In the published dataset over the sample period, we count the reports of SYSCAP reportables below FMC whose status reason names a part of the system. We ask watch officers at SPACEFOR-NORTH and at CSpOC to read a sample of published reports. They tell us what is missing and how often they asked a unit or CSpOC which part was broken. They also tell us what they mean by a system's maintenance history and personnel. When the product team meets 4 EWS in person, it asks the unit's reporters three things: which parts drive their statuses, whether their status reasons name those parts, and whether the unit's OPSCAP reportables need the broken part too.

**We'll know** when watch officers say the reports leave out which part is broken, and few status reasons name it. That confirms Epic 37's problem. The share of status reasons that name the part and the count of questions become the baselines for 37.V1, the epic's *Outcome reached* case.

**If not** if status reasons already name the part, or watch officers don't need it as its own value, delete Epic 37. If by maintenance history they mean a reportable's earlier reports, show them where those are in the published reports. If they mean records kept in a maintenance system, add an epic to the roadmap to publish them. If they need the status of a unit's personnel, add an epic to the roadmap for it. If they need to know where a part's spares are, add an epic to the roadmap for that too. If OPSCAP reportables need the broken part, rewrite Epic 37 to offer it on them.

---

## Item 126 — Do watch officers need to know what each system is, and where do they learn it today?

**Epic** Epic 47 — Know what each system is and why it matters · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** watch officers can't tell from the published reportables what a system is or why a change in its status matters. So they ask someone, or their view shows a description its developer added by hand. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC told us he added descriptions by hand. He took them from a list that a CSpOC officer had sent round. He said it wasn't good and is little used. He isn't a watch officer, and watch officers may already know their forces well.

**To find out** before Epic 47's delivery starts, alongside Item 111's working sessions, we list which published reportables the CSpOC and SPACECOM J3 views describe. We also note where each description came from. We ask watch officers at CSpOC and at SPACECOM's J3 how often they need to know what a system is or why it matters, and whom they ask. The developer named a colleague who works with CSpOC on site every day. He said she is the best judge of what CSpOC wants from the product, so we ask her too.

**We'll know** when watch officers say they need it, and the views describe the reportables by hand or not at all. The reportables described by hand, and how often watch officers ask, are the baseline for 47.V1, the epic's *Outcome reached* case.

**If not** if watch officers already know what each system is, or don't need it in their views, delete Epic 47.

---

## Item 127 — Would a command accept an acknowledgement in its product instead of the call?

**Epic** Epic 48 — See that my command has my report · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** reporters call the command with tactical control before they report in the product. Part of the reason is that the call gets them the acknowledgement the command requires. On 3 November 2026, 5 SWS Det 1's crew told us a call is faster than the product and gets them acknowledgement. They report to MWC by phone and Chat Surfer. They report to CSpOC by phone, Chat Surfer and the product. We believe they would report through the product first if it showed the command's acknowledgement. We also believe a command would accept that in place of the call.

**To find out** before Epic 48's delivery starts, we ask reporters at 5 SWS Det 1 and a few other units three things: why they call first, what acknowledgement they need, and how long after the call they enter the report. We ask the watch officers of MWC and CSpOC about a report published in the product and acknowledged in their own product. Would it meet their timing standard and their need for acknowledgement? We also ask whether their products already record an acknowledgement.

**We'll know** when reporters say they call for the acknowledgement, and at least one command would accept an acknowledgement in its product instead of the call. Two things form the baseline for 48.V1, the epic's *Outcome reached* case: how the units get acknowledgement today, and how long after the call their reports reach the product.

**If not** if reporters call first for another reason, or no command would accept an acknowledgement in its product, delete Epic 48.

---

## Item 110 — Where does a unit's planned maintenance come from, and would the unit publish it once?

**Epic** Epic 45 — See a unit's planned maintenance beside its status · **Kind** Value · **For** watch officer · **Tests** Problem is real, and A75, *a unit will record its planned maintenance once, in the product* · **Gate** Before delivery · **Blocked by** nothing

**We believe** a command with tactical control approves and deconflicts its units' planned maintenance. It decides using each unit's current status, the maintenance coming up and its own special instructions. Those instructions say which sites may be down at the same time. At CSpOC, planned maintenance is kept only in BLUESTAT. CSpOC's operators key it in by hand from the units' calls. CSpOC's combat development team lead, a former watch chief, told us this on 14 October 2026. He called the schedule the biggest piece missing from the published dataset. He also said sites schedule maintenance their own ways, and different sensors use different scheduling systems. A component command's operations cell asked for maintenance windows on 30 September 2026. We believe units would record each window once in the product, if their commands read it from the published dataset (see A75).

**To find out** before Epic 45's delivery starts, we work with CSpOC's team on SIPR, which it offered on 14 October 2026. We read its special instructions and its checklist for approving a change in a site's status. We list which details of a unit's planned maintenance those documents need, such as its start, its end and the status the site will take. We ask CSpOC how planned maintenance reaches BLUESTAT today, and how often its operators key it in. We ask reporters at a few units presented to CSpOC where they schedule maintenance, and whether they would record it in the product instead. We also ask the component command's operations cell what it means by maintenance windows.

**We'll know** when CSpOC says it keys units' planned maintenance in by hand, and the units say they would record it once in the product. That confirms the problem and closes A75 as confirmed. The baseline for 45.V1, the epic's *Outcome reached* case, is how planned maintenance reaches each command today and how often their operators key it in. The needs of the special instructions and checklist set Epic 45's output.

**If not** if units keep their schedule in a tool that could feed the published dataset, close A75 as disproved and rewrite Epic 45 to take the schedule from that tool. If units won't record it at all, close A75 as disproved and delete Epic 45. If no command needs units' planned maintenance beyond what BLUESTAT gives CSpOC, delete Epic 45.

---

## Item 86 — Who should keep units and their reportables up to date?

**Epic** Epic 38 — Add my unit's reportables without the product team · **Kind** Requirement · **For** unit reporter · **Tests** Problem is real, and A73, *a command will keep its own units' reportables* · **Gate** Before delivery · **Blocked by** nothing

**We believe** the product owner will name people outside the product team to add units and their reportables and to change the status levels they allow. These people would be at the command with tactical control or at the unit. This lets the published dataset grow without the product team as the gate. Leadership's choice among the options for who maintains the product decides this (see the options brief).

**To find out** before Epic 38's delivery starts, and once S9LA's leadership has given its steer on the options brief, we ask the product owner three things. Will anyone outside the product team keep units and reportables up to date? If so, who, and for which units? We also ask those people, and their commands, whether they would do it. No command has agreed to use the product's data tools yet, so the product team uses them itself first.

**We'll know** when the product owner names at least one person outside the product team, and that person and their command say they would make the changes for their units. That closes A73. The baseline for 38.V1, the epic's *Outcome reached* case, is who these people are and how their units' changes reach the product today.

**If not** delete Epic 38. The product team keeps the data with Warp Core's own tools under Epic 23, *Keep each unit's list of systems as data, not code*, and no form is needed.

---

## Item 17 — Does any subscriber need to see which reports share an incident?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** some subscriber needs to see which reports come from the same incident. Today the reporter explains the connection in each status reason or by phone. Reporters already record and submit an incident's changes together (see Epic 28, *Report an incident's status changes together*). But each change reaches subscribers as its own report, and subscribers haven't asked for them to be grouped.

**To find out** we ask watch officers and the other subscribers, such as HQ, whether anyone groups reports by incident, for example for later analyses. We also ask who does it, why, and what else they would need. Epic 1, *Report once, reach every subscriber*, is live. So we also count how many status reasons in the published dataset refer to another reportable's change during the sample period.

**We'll know** when a named subscriber groups reports by incident and says why. Their answer names Epic 19's user and what it must do. The count is the baseline for 19.V1, the epic's *Outcome reached* case.

**If not** delete Epic 19.

---

## Item 56 — Which operational units, and which of their statuses, does each command need?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** watch officer · **Tests** Problem is real, A71, *MD3's component commands read on Maven Top Secret*, A72, *readers who need only CFC's status read it on the OPSCAP dashboard*, A80, *publishing doesn't bypass a command's escalation*, and A81, *each unit has one command with tactical control* · **Gate** Before launch · **Blocked by** nothing

**We believe** the commands that CFC's operational units are presented to or retained by depend on the status of units that don't publish to the published dataset yet. This starts with the component commands that Mission Delta 3's (MD3's) units are presented to. Their watch officers get this status second-hand, by phone, chat, email or from other commands' pages. So every command that needs a unit's status asks that unit for it, and the status they get may be late or wrong. The product owner confirmed on 6 October 2026 that every operational unit must publish. The talks with the component commands so far are promising. We also believe some of MD3's component commands read unit status on Maven Top Secret, not only on Maven Secret. The published dataset already reaches Maven Secret (see A71). And we believe a command that needs CFC's units' status and nothing more can read it on the OPSCAP dashboard on Warp Core. A command that needs more builds its own products, as CSpOC and NSDC do (see A72). We also believe a unit's published report reaches its command's watch officers and analysts, and the command still decides when a change goes up to its leadership (see A80). And we believe each unit reports to one command at a time (see A81). But 4 EWS told us on 30 October 2026 that its crews deploy under different component commands. It also told us that an analyst at the command decides today whether a change goes up to the general.

**To find out** we keep meeting the commands that each unit is presented to or retained by. We do this alongside Epic 32's delivery, and before each unit launches. We start with the component commands MD3's units are presented to, such as SPACEFOR-NORTH and SPACEFOR-CENT. We ask their watch officers which units they need status from, and which of those units' statuses they need. We ask how they get each unit's status today, and how often they call or message it. We ask how up to date and how accurate that status is, and whether it is enough to decide on. We ask whether they would read it from the published dataset in their own products, on Maven Secret or Maven Top Secret. We also ask whether they decide on anything beyond CFC's units' status. We confirm whether 23 EWS reports directly to its component field command, because Shawn told us it doesn't. We ask whether they can read the OPSCAP dashboard on Warp Core Secret or Warp Core Top Secret. We ask how their analysts decide today when a unit's change goes up to their leadership. We also ask whether their own products would keep that step once they read the published dataset. Finally, we ask which of MD3's units have crews under more than one command at once, and which command each of those crews reports to.

**We'll know** when each command has named the units and statuses it needs, and says it would read them from the published dataset. The units, their statuses, and how often each unit is called or messaged are the baseline for 32.V1, the epic's *Outcome reached* case. They also set the order in which Epic 32 adds units. If 23 EWS reports directly to its command, it joins with the other MD3 units. How up to date and accurate their status is today, and whether it is enough to decide on, is the baseline for 32.V5. If any of MD3's component commands reads on Maven Top Secret, we close A71 as confirmed. We close A72 as confirmed if two things hold. Every command that needs only CFC's status can read the OPSCAP dashboard on Warp Core, and every other command builds its own products. If each command keeps, in its own products, its own step before a change reaches its leadership, we close A80 as confirmed. If each unit's crews report to one command at a time, we close A81 as confirmed.

**If not** if a command needs none of its units' status, we leave it out of 32.V1. If no command needs any, we rescore Epic 32 and ask the product owner which units should still join the product. If 23 EWS doesn't report directly to its command, we ask the product owner whether, and when, it should join. If none of MD3's component commands reads on Maven Top Secret, we close A71 as disproved. We then change Epic 32's output and cases 32.6–32.12 to Maven Secret alone. We also rewrite Item 89, *Read every report on Maven Top Secret, beside each unit's status*, as the check on Maven Secret, unless Item 89 has already connected Maven Top Secret. If a command needs only CFC's status but can read only on Maven, we close A72 as disproved. We then ask the platform owners whether one change to the OPSCAP dashboard can update every instance it is installed on. If it can, we add an epic to the roadmap to put the dashboard on Maven. If it can't, we help that command's team build its own view. If a command's leadership would read a change before its analysts can weigh it, we close A80 as disproved. We then ask the product owner and the units whether units need a step of their own before a report reaches the command's leadership. If they do, we add an epic to the roadmap. If a unit's crews report to several commands at once, we close A81 as disproved. We then change Epic 32 to record the command for each crew or reportable, rather than for each unit.

---

## Item 83 — Where does the component command learn why a unit is down?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** watch officer · **Tests** Problem is real, A59, *a component command builds its own view of the reports*, and A60, *readers know what each status level means* · **Gate** Before launch · **Blocked by** nothing

**We believe** a component command building on Maven can show that a unit's reportable is down, but not why. It learns why second-hand. SPACEFOR-NORTH, a component command, told us on 30 September 2026 that its products show only a colour for a unit's status. It said it learns why from CSpOC, from second-hand reporting and from status scraped from another command's page. Its staff agreed to send links to its page on Maven and to the page it scrapes. In a follow-up, its staff said they pull unit status from many places, including chat, three times a week to brief their commander. Its new operations cell has a small staff. The cell said it updates its status page on Maven by hand from each status email. We also believe the component command's own team would add the published reports to its products, now that the reports reach Maven Secret (see A59). We also believe watch officers read each status level as the unit that reported it meant it (see A60). But the command with tactical control sets the levels, and SPACEFOR-NORTH's staff asked what a white status is.

**To find out** alongside Epic 32's delivery, and before it launches, the product team reviews SPACEFOR-NORTH's pages from the links its staff send. For each page, it lists where the page gets unit status and its reasons from. It asks SPACEFOR-NORTH's staff who builds their page on Maven, and whether they could add the published reports to it. It also asks whether the operations cell could build its status page on the published dataset instead of by hand. It lists every colour or level their pages show. It asks their watch officers which status level each colour or level stands for and what it means. It then compares the answers with the levels the reportables allow.

**We'll know** when the product team has the list of SPACEFOR-NORTH's sources for unit status and its reasons. If those sources are second-hand, the problem is confirmed, and the list is the baseline for 32.V3, the epic's *Outcome reached* case for the component commands. If SPACEFOR-NORTH's team says it can add the reports to its page, close A59 as confirmed. If their watch officers read each level as the reportables define it, close A60 as confirmed.

**If not** if SPACEFOR-NORTH already learns why from the published reports, drop 32.V3 from Epic 32. If their team cannot build a view of the reports, close A59 as disproved. Then ask the product owner what the component command needs, because *What subscribers build* in spec.md leaves the view to subscribers. If their watch officers read the levels differently, close A60 as disproved. Then add an epic to the roadmap to publish what each status level means, with its classification.

---

## Item 59 — Can the end-to-end tests run in Warp Core Secret?

**Epic** Epic 34 — Get changes to the product without waiting on manual testing · **Kind** Feasibility · **For** unit reporter · **Tests** A45, *end-to-end tests can run in Warp Core Secret* · **Gate** Anytime · **Blocked by** nothing

**We believe** the end-to-end tests that run on the copy of the product on NIPR can also run against the product in Warp Core Secret, where reporters use it.

**To find out** the product team tries it on SIPR. First, a small script checks whether it can open a browser there to drive the product. If it can, we carry the tests' files and dependencies up from NIPR, because SIPR can't download them as NIPR can. We then try a run in Warp Core Secret, with placeholder data kept out of reporters' units. We don't know the exact commands that let a script run on a SIPR machine, so trying a few is part of the work. Record which ones worked.

1. On base, open this item and copy it, so someone can follow it on a SIPR machine without this repo.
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

3. From PowerShell, run it with the product's address in Warp Core Secret. Do this for each browser the machine has: `powershell -ExecutionPolicy Bypass -File .\Open-Browser.ps1 -Url <address> -Browser edge`
4. If PowerShell won't run it, save this beside it as `Open-Browser.cmd`. It is the same wrapper as the tests' `Run-Tests.cmd`. Then run `Open-Browser.cmd -Url <address> -Browser edge` from a command prompt:

```bat
@echo off
rem Runs Open-Browser.ps1 on machines that don't allow PowerShell scripts. The execution policy is set to Bypass for
rem this one PowerShell process only; the machine's execution policy doesn't change. Takes the same arguments as
rem Open-Browser.ps1 and exits with its exit code.
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Open-Browser.ps1" %*
exit /b %ERRORLEVEL%
```

5. If a browser opens on the product, carry the tests' files and dependencies up from NIPR. Run them in Warp Core Secret with `Run-Tests.cmd`, against placeholder units only.

The try succeeds step by step when:

- **Given** This item, opened on base · **When** The product team copies it to a SIPR machine · **Then** They can follow every step there without this repo
- **Given** `Open-Browser.ps1` saved on a SIPR machine · **When** They run it from PowerShell with `-ExecutionPolicy Bypass` and the product's address · **Then** A browser opens on the product
- **Given** `Open-Browser.cmd` saved beside `Open-Browser.ps1` · **When** They run it from a command prompt with the product's address · **Then** A browser opens on the product

**We'll know** when a run checks the covered workflows in Warp Core Secret without touching real status data. Close A45 as confirmed. Add a delivery item to run the tests there, with the commands that worked.

**If not** close A45 as disproved. This applies whether the script can't open a browser or we can't bring the dependencies up. The covered workflows stay checked only on NIPR, as Epic 34's output says. We ask the product owner whether someone should check a change by hand in Warp Core Secret before it reaches reporters.

---

## Item 60 — What is left when submitting in one go fails?

**Epic** Epic 28 — Report an incident's status changes together · **Kind** Feasibility · **For** unit reporter · **Tests** A48, *a failed submit in one go can be retried* · **Gate** Anytime · **Blocked by** nothing

**We believe** this about a reporter who records status changes and submits their reports in one go. If submitting fails after the status changes are saved, either the reporter can still submit those reports, or nothing is left saved and they record them again.

**To find out** the product team uses the copy of the product on NIPR with placeholder data. They record two status changes and submit their reports in one go. They make submitting fail after the status changes are saved. Then they look at what the unit page offers the reporter and what the private dataset holds.

**We'll know** when the reporter can submit the reports again, or the private dataset holds no status change from the failed attempt. Close A48 as confirmed. Add what a failed submit in one go leaves to Epic 28's output and test cases.

**If not** close A48 as disproved. Ask the product owner what the reporter should be left with, such as a draft for each status change. Add a delivery item to Epic 28 for it.

---

## Item 111 — Which site is each system, and is it the product's to publish where it is?

**Epic** Epic 46 — See where each system is, by the name my command gives it · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** CSpOC's watch officers think of their forces by site and platform. The published dataset is arranged by unit. So CSpOC's developer matches the published reportables to sites by hand, and can't put published status on CSpOC's map. On 14 October 2026 he asked for each site's location in the published data. He said one site has several entries across the sources CSpOC reads. He wondered whether that needs a shared layer or the product's own data. On 3 November 2026 the Palantir developer who built OPS 360 told us the same. He also supported the common operating picture of SPACECOM's J3. He renamed at least 70% of the published reportables by hand to names CSpOC's users know, in full or in short. A CSpOC officer sent round a list of site names, and he turned it into points on a map by hand. He found no shared record to use instead. We believe the unit is the right source for which site each reportable is and where it is on the ground. We don't know whether Maven already holds shared records of sites that the published reportables could point to instead.

**To find out** before Epic 46's delivery starts, we work on SIPR with the developers of OPS 360 and of SPACECOM J3's common operating picture. We list how each view names and places each published reportable today, and which ones it maps by hand. We list the other entries on Maven that stand for the same sites. We ask the platform owners whether Maven holds an authoritative record of each site that a published reportable could point to. We ask the product owner what classification a site's location may be published at.

**We'll know** the problem is confirmed when three things are true. CSpOC and SPACECOM's J3 map the published reportables to sites by hand. No shared record of sites exists for them to point to. A site's location can be published at its reportable's classification. Which reportables each view maps by hand, and how, form the baseline for 46.V1, the epic's *Outcome reached* case.

**If not** if a shared record of sites exists, rewrite Epic 46 to publish only the reference to it. If a location can't be published at the reportable's classification, rewrite Epic 46 to publish the site name alone. If no command needs it beyond CSpOC's own mapping, delete Epic 46.

---

## Item 97 — How do reporters feel about reporting through the product?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** unit reporter · **Tests** A67, *reporters keep using the product they report through* · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters at the units that publish today find the product easy enough to keep reporting through it. They don't avoid it and report by phone or email instead (see A67). If they avoid it, the published status falls out of date and stops being worth deciding on, however many units join.

**To find out** with Sagar, we ask reporters at the units that publish today how frustrating they find reporting through the product. We also ask them for a sentiment score. We ask them again once new units join, so the first answers are the baseline.

**We'll know** when we have the baseline, and reporters say they choose the product over phone or email. Close A67 as confirmed.

**If not** close A67 as disproved, list what frustrates reporters most, and add an epic to the roadmap for each frustration that makes them avoid the product.

---

## Item 43 — Does every part built with code have an owner after handoff?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A36, *every part built with code has an owner after handoff* · **Gate** Before launch · **Blocked by** nothing

**We believe** every part of the product that the product team cannot change without code has an owner who will fix it after handoff. S9LA's leadership decides who that owner is, and the options brief sets out the choices. The owner could be the engineers S9LA contracts, Rise8 or another firm, maintaining it alongside their other projects. It could be the platform developers who already build CSpOC's and NSDC's products. Or it could be a named owner for each part, such as the platform owners or the owners of the shared identity service.

**To find out** before handoff, we give S9LA's leadership the options brief and ask who owns each part of the product built with code. We then ask each owner it names to agree to fix their part. The parts include the live permission check of Epic 6, *Change only the units I have permission for*. This covers who creates the groups and permissions that an update to the shared identity service expects. Rise8 did this in summer 2026, while several units could not report for a day or two. The parts also include the failure notifications of Epic 30, *Get a failed submission fixed without reporting it*. They include the activity dashboards of Epic 31, *Keep reports reaching my command's network*, if those are built with code. They also include the end-to-end tests of Epic 34, *Get changes to the product without waiting on manual testing*.

**We'll know** when every part has an owner who agrees, whether Rise8 or another. Then close A36 as confirmed. If Rise8 keeps any part, correct the glossary's *Product team* entry to say which.

**If not** close A36 as disproved. Take each part with no owner back to S9LA's leadership. That part is then either rebuilt with low-code tools or given another owner from the options brief. Either way, the escalation list from Item 66, *Find the fix for a reported problem from its notification*, names only owners who agreed.

---

## Item 26 — Do subscribers call about invalidated reports?

**Epic** Epic 21 — Say why I invalidated a report · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** subscribers cannot tell why a report was invalidated, or which report replaces it. So they call the unit to ask in the middle of the incident.

**To find out** Once Epic 11, *Invalidate a report whose status change was wrong*, is live, we count calls and messages over the sample period. We count only those about an invalidated report, received by the unit that invalidated it.

**We'll know** when we find some. The count is the baseline for 21.V1, the epic's *Outcome reached* case.

**If not** delete Epic 21.

---

## Item 6 — Do reporters send the same status more than once?

**Epic** Epic 1 — Report once, reach every subscriber · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters call the command with tactical control and then re-send the same status to several recipients and channels. Each copy takes them away from the incident.

**To find out** we take the units' own email and chat records from a sample period before the product was in use. For each status, we count how many recipients and channels it went to after the call to the command with tactical control. We also measure the time from the incident to the last copy. The records don't include copies sent by phone, so the counts are a floor.

**We'll know** when they send the same status to more than one recipient or channel. The counts and times are the baselines for 1.V1 and 1.V2, the epic's *Outcome reached* cases.

**If not** ask the product owner whether one published dataset is still worth it for subscribers alone, and rewrite Epic 1's user outcome.

---

## Item 62 — What does a reportable missing from the product cost?

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Value · **For** unit reporter · **Tests** Problem is real · **Gate** Before launch · **Blocked by** nothing

**We believe** changes to units' reportables are rare, but some must reach the product when they happen, such as the status levels a new command sets when it takes tactical control of a unit. Until the product has them, the reporter reports those reportables the old way, and subscribers reading the published dataset find a reportable missing, or a status in levels the command no longer uses, and call the unit. Whoever maintains the product, a change that needs code waits longest, and with no engineer on the product team it could wait until one is found (see A29, *the team taking over uses only low-code tools*).

**To find out** before Epic 23 launches, we ask the product owner which changes to a unit's reportables must reach the product, and by when. We ask before launch so the baseline comes from today's reporting. We also ask the reporters and watch officers of the units whose reportables changed most recently. We ask how they reported and read those reportables during the days the product lacked them.

**We'll know** when either is true. Some changes must reach the product sooner than a change in code and a release could make them. Or reporters reported outside the product, and watch officers called the unit, while the product lacked them. How they reported during that wait is the baseline for 23.V1, the epic's *Outcome reached* case.

**If not** rescore Epic 23 down. Whoever maintains the product, it needs to keep reportables as data. So the epic's Value falls to what a change without code saves.

---

## Item 41 — Is the team taking over cleared for every reportable?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A30, *the team taking over is cleared for every reportable* · **Gate** Before launch · **Blocked by** nothing

**We believe** the team taking over the product at handoff is cleared for every reportable's classification. That lets it add and change restricted reportables. Rise8 is the product team until handoff and is cleared for every reportable, so nothing built before handoff is at risk.

**To find out** the product owner has not yet named the team taking over. Once they do, we compare that team's clearances and markings with every reportable's classification.

**We'll know** when someone on the team holds the markings for every classification. Close A30 as confirmed.

**If not** close A30 as disproved. In Epic 26's escalation list, name who adds restricted reportables after handoff and keeps them up to date.

---

## Item 88 — Does the team taking over know Palantir Foundry?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A64, *the team taking over knows Palantir Foundry* · **Gate** Before launch · **Blocked by** nothing

**We believe** that, at minimum, the team taking over the product has experience with Palantir Foundry, the platform Warp Core runs on. The product team judges that most triage needs coding experience. So the triage guide from Item 66, *Find the fix for a reported problem from its notification*, is written for a reader who knows Foundry. The guide passes fixes that need code to the escalation list.

**To find out** once the product owner names the team taking over, we ask each member what they have built or changed in Foundry. The product owner has not named the team yet. We ask at the same time as we check their clearances in Item 41, *Is the team taking over cleared for every reportable?*

**We'll know** when each member who will triage problems has built or changed resources in Foundry, such as datasets, pipelines, forms or pages. Close A64 as confirmed.

**If not** close A64 as disproved. Add teaching Foundry to the handover period from Item 68, *Get each problem fixed with Rise8 during the handover period*, and rescore Epic 26.
