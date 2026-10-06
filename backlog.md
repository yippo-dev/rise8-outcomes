# Backlog

The product team's working document, in one place so the team works through it from top to bottom. It has three parts. *Items* ranks every open item, discovery and delivery together, and holds each one. *Roadmap epics* ranks every epic not yet delivered, with the reasons behind each score, and holds each epic with its validation and test cases. *Open assumptions* holds the beliefs and risks that the items and validation cases test. What the product already does is in spec.md, whose glossary defines the terms used here. Done and withdrawn items are in archive/done-items.md, and closed assumptions in archive/closed-assumptions.md.

It has no links or tables, so it pastes into Palantir Foundry. To find an epic, item or assumption, search for its ID exactly as written, such as "Epic 7", "Item 15" or "A19", or jump to its heading in the outline. Assumptions have no heading of their own, so search for them under *Open assumptions*.

# Items

The work on each epic, side by side: the discovery that settles whether its problem is real, whether it can be built and what it must do, and the delivery that builds a roadmap epic in slices or changes a delivered one. Delivery is the default: in our world it is often faster to deliver a slice and find out than to ask, so discovery is only for what a slice can't answer safely.

Every open item is in one list. The priority list ranks them, discovery and delivery together, and the items follow below it in the same order, so this part reads from top to bottom. Each item names its epic in its first line, and keeps its number wherever it sits.

Two guides keep the balance. A roadmap epic whose delivery hasn't started has at most one discovery item, the question that could delete it or stop it being built: if it needs more, its first slice is too big, so we find a thinner one that none of the answers can change. And open discovery items should not outnumber open delivery items and probes. When they do, we turn questions into probes, move those that need the running product into validation cases, and withdraw those whose answer would change nothing we are about to build.

Discovery items prove something about an epic's value to the unit reporter or the watch officer. Each has a kind:

- **Value.** Whether the epic's problem is real, measured against today's reporting. Its result is the baseline for the epic's *Outcome reached* case.
- **Feasibility.** Whether the epic can be built and kept working, asked of the platform owners, the owners of the shared identity service or the product team.
- **Requirement.** What the epic must do, asked of the product owner or read from the governing reporting instruction.

Each discovery item also has a gate, which says what waits for it:

- **Before delivery.** The delivery items its answer could change are blocked by it, only because building on a wrong guess would be unsafe or costly to undo: it could expose a reportable to someone not cleared for it, let someone change a unit they have no permission for, or change a field subscribers already build on, or the answer could delete an epic whose thinnest slice costs more than asking. Whenever there are fewer ready delivery items than the team can build at once, a probe starts the highest-scoring roadmap epic that allows one, or the next epic whose *Before delivery* items are done starts its delivery, so engineers learn by building rather than wait.
- **Before launch.** Delivery goes ahead alongside it, but the epic isn't released to users until it is done. Baselines are gated here, because they must be taken before the product changes today's reporting, and so is a question one person can answer within days: the slice is built on the likeliest answer while it is asked.
- **Anytime.** Nothing waits for it, because its epic is already delivered, or its answer changes another epic. An answer that changes a delivered epic adds a delivery item.

Delivery items are the stories an engineer builds, one slice each: part of a roadmap epic being delivered, or a change to a delivered epic in spec.md. Where the epic stays high level, each delivery item says what exists today, exactly what to build and what not to, the test cases it makes pass, and when it is done. Every test case of a roadmap epic in delivery is covered by exactly one of them. Each has a kind:

- **Delivery.** A slice we build because the epic is being delivered, or a change to a delivered epic.
- **Probe.** A slice we ship because building it answers a question more cheaply or safely than discovery could. It says what it tests, and how the running product shows the answer.
- **Upkeep.** A slice that changes how the product is built but not what it does, such as making its code simpler to change. It names the delivered epics whose parts it changes, adds no test case, and is done when their test cases still pass, unchanged.

## Item priority

Score = (Stake × Odds) ÷ Effort, for every item. Stake (1–5) is how much rides on the item. A delivery item ships value: the epic's Value when the slice delivers what the epic is for, less when it builds only part of it. A discovery item ships nothing, so its stake is the build its answer could save from waste: the epic's Value when the answer could delete or rewrite it, less when it changes only part of it, and never more than the epic's Complexity when the epic's thinnest slice can be undone safely, because a cheap epic is cheaper to deliver and find out. For a delivered epic, it is the size of the change the answer would cause. A probe takes the larger of the value it ships and the build it could save. Odds (1–3) is how likely the item is to change what we or users do. For a discovery item or probe, it is how likely the answer is to change what we build, and for an assumption it is the assumption's Uncertainty. For a delivery item, it is 1, 2 or 3 for its epic's Confidence of 50%, 80% or 100%. Effort (1–5) is how long and how many people it takes to get the answer or build the slice, and is 5 for an item that has to wait for another epic to go live. Gate applies to discovery items only.

We build in the roadmap's order, and ask in the order of what the answers are worth. A fix to a delivered epic that moves a part of the vision comes first. Then the list alternates, starting with delivery, between the delivery items and probes for roadmap epics, in the order of the epic priority list under *Roadmap epics*, and the discovery items on any epic, by score. An item on two epics sits with the higher-ranked one. When one runs out, the other continues. Every other delivery or upkeep item on a delivered epic comes last. Within each epic, the discovery items and the last group, highest score first. Ties go to a delivery item or probe, then an item that blocks another, then the item that can delete its epic, then the higher stake, then the lower effort. No item comes before one it is blocked by: an item that would sits directly below the last of its blockers. An item is ready when everything it is blocked by is done. The team works the list from the top, taking up as many ready items, discovery and delivery side by side, as it can at once. Engineers build and test on the copy of the product on NIPR before promoting a slice to Warp Core Secret.

**Item 58 — See 2 NWS's status now it is released to allies** · Score 9.00
- **Epic** Epic 33 — See 2 NWS's status now it is released to allies · **Kind** Delivery · **Gate** — · **Blocked by** nothing
- **Stake 3.** The whole of Epic 33, which carries out the order releasing 2 NWS to allies.
- **Odds 3.** Epic 33's confidence is 100%, because the order names 2 NWS.
- **Effort 1.** One custom Action, already run on Secret staging, that changes the classification of 2 NWS's and the test squad's reportables and their status changes, with no change to code.

**Item 95 — Which unit joins first, and what must it report?** · Score 6.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Requirement · **Gate** Before delivery · **Blocked by** nothing
- **Stake 3.** A unit added with the wrong reportables or classification could show a reportable to someone not cleared for it, and a kind of reportable the product doesn't offer changes what Epic 32 builds first. Tests A69, *a new unit can report with what the product does today*.
- **Odds 2.** A69's uncertainty: the product offers OPSCAP and SYSCAP reportables, but no unit outside those that publish has been asked what it reports.
- **Effort 1.** Questions to the product owner and the unit.

**Item 89 — Read every report on Maven, beside each unit's status** · Score 8.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **Gate** — · **Blocked by** nothing
- **Stake 4.** Lets the component commands read why a unit is down from its own report, which is most of Epic 32 for them.
- **Odds 2.** Epic 32's confidence is 80%.
- **Effort 1.** A check of what reaches Maven, and, only if the reports don't, connecting them with the platform's own tools, which Palantir says is simple.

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

**Item 96 — Try reporting my unit's status through the product** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Probe · **Gate** — · **Blocked by** Item 95
- **Stake 3.** Puts the first new unit in its reporters' hands, part of Epic 32, and what they can't do changes what every later unit needs. The unit can be taken out again, so no more than Epic 32's complexity of 3. Tests A69, *a new unit can report with what the product does today*.
- **Odds 2.** A69's uncertainty.
- **Effort 2.** Adding one unit as units are added today, building its page, and a demonstration to its reporters.

**Item 94 — If a unit's data were ready tomorrow, how soon could its reporters try the product?** · Score 4.50
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 3.** The answer rescores Epic 32's complexity and changes which step the product team works on first, but not whether units are added. Tests A68, *the remaining units can be added within quarters*.
- **Odds 3.** A68's uncertainty: nobody has timed adding a unit, or added more than one at a time.
- **Effort 2.** Adding one placeholder unit end to end on the NIPR copy, timed.

**Item 87 — Get a new reportable offered without waiting on an engineer** · Score 2.00
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Delivery · **Gate** — · **Blocked by** nothing
- **Stake 4.** All of Epic 23 but the page generated for a new unit, so most of the epic's Value.
- **Odds 1.** Epic 23's confidence is 50%.
- **Effort 2.** Moving units and reportables out of code into data that the product already reads, with no new screen, built and checked on the NIPR copy and then in Secret production.

**Item 86 — Who should keep units and their reportables up to date?** · Score 3.00
- **Epic** Epic 38 — Add my unit's reportables without the product team · **Kind** Requirement · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 38 is deleted if nobody outside the product team will keep the data, so its whole Value of 2 is at stake, and its form can be taken down again.
- **Odds 3.** Only our belief: the people we meet at commands build views rather than maintain inputs, and the answer is leadership's choice between the options for who maintains the product.
- **Effort 2.** One question to the product owner and to the people they name, but it waits on leadership's steer on the options brief.

**Item 91 — Report from a page generated for my unit** · Score 4.00
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Probe · **Gate** — · **Blocked by** Item 87
- **Stake 4.** Without a page, a unit added as data can't report, so every unit Epic 32 adds needs a page built for it. Tests A65, *a unit's page can be generated from its data*.
- **Odds 3.** A65's uncertainty: the product team doesn't know whether Warp Core's low-code tools can generate a page.
- **Effort 3.** Generating a unit page from its data with low-code tools, on the NIPR copy and then in Secret production, which nobody has tried.

**Item 90 — Get a new unit's status published without a code change** · Score 5.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **Gate** — · **Blocked by** Item 87, Item 91
- **Stake 5.** The whole of what Epic 32 is for: the operational units that don't publish yet publish their status.
- **Odds 2.** Epic 32's confidence is 80%.
- **Effort 2.** Adding a unit, its command and its reporters' permissions to the data Item 87 creates, and retiring one, with Warp Core's own tools, and releasing it, with its page generated if Item 91 shows it can be, or built as unit pages are today if not.

**Item 17 — Does any subscriber need to see which reports share an incident?** · Score 3.00
- **Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 19 is deleted if no subscriber does, and its value is small, because subscribers haven't asked for reports to be grouped.
- **Odds 3.** Only our belief.
- **Effort 2.** Questions to watch officers and other subscribers, and a count of status reasons in the published dataset, now that Epic 1, *Report once, reach every subscriber*, is live.

**Item 63 — See my stale drafts above the list** · Score 3.00
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 2.** The whole of Epic 27, which is deleted if few drafts were stale before it went live. Tests Problem is real.
- **Odds 3.** Only our belief that drafts wait because they are buried.
- **Effort 2.** A small view built with low-code tools, and counts from the product's data before and after it goes live.

**Item 84 — Do the published reports say what is broken and when it will be back?** · Score 3.00
- **Epic** Epic 37 — See which part of a system is broken · **Kind** Value · **Gate** Before delivery · **Blocked by** nothing
- **Stake 2.** Epic 37 is deleted if status reasons already name the broken part or watch officers don't need it as its own value, and it adds a field to the published dataset, which can't be taken back once subscribers build on it, so it can't be delivered to find out.
- **Odds 3.** Only one reader has asked for the broken part. Its operations cell asked instead for personnel and maintenance windows, which may add epics rather than change this one.
- **Effort 2.** A count of status reasons in the published dataset, the component command's requirements when they arrive, and questions to watch officers at two commands.

**Item 64 — Be warned before I classify a report lower than its reportable** · Score 3.00
- **Epic** Epic 29 — Warn me before I classify a report lower than its reportable · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 2.** The whole of Epic 29, which is deleted if no report was classified lower by mistake. Tests Problem is real.
- **Odds 3.** Nobody knows why a report would be classified lower on purpose.
- **Effort 2.** A warning on the draft built with low-code tools, and counts from the published dataset before and after it goes live.

**Item 83 — Where does the component command learn why a unit is down?** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** The answer can't delete Epic 32, but it is the baseline for 32.V3, and a component command that can't build its own view, or reads the status levels differently, adds an epic. Tests A59, *a component command builds its own view of the reports*, and A60, *readers know what each status level means*.
- **Odds 3.** A59's and A60's uncertainty: the operations cell has a small staff, and a reader has already asked what one colour on their own pages means.
- **Effort 2.** A review of the component command's pages from the links its staff send, and questions to its staff and watch officers.

**Item 73 — Be told how to fix a locked draft field** · Score 3.00
- **Epic** Epic 18 — Show me how to fix a wrong status change on a draft · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 2.** The whole of Epic 18, which is deleted if reporters don't get stuck. A wrong status change fixed before it is submitted keeps the published status accurate. Tests Problem is real.
- **Odds 3.** Only our belief.
- **Effort 2.** Guidance on the draft built with low-code tools, and counts of requests for help before and after it goes live.

**Item 59 — Can the end-to-end tests run in Warp Core Secret?** · Score 3.00
- **Epic** Epic 34 — Get changes to the product without waiting on manual testing · **Kind** Feasibility · **Gate** Anytime · **Blocked by** nothing
- **Stake 2.** Epic 34 is delivered, and gains a delivery item that runs the tests where reporters use the product if they can. Tests A45, *end-to-end tests can run in Warp Core Secret*.
- **Odds 3.** A45's uncertainty: nobody has tried.
- **Effort 2.** A small script on SIPR that opens a browser, then time carrying the tests' files and dependencies up from NIPR, because SIPR can't download them.

**Item 78 — Get my report published after publishing fails** · Score 6.00
- **Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 4.** The retry, the notification and the record of every attempt are most of Epic 14, and if Warp Core Secret gives no way to catch a failed publish, Epic 14 is rewritten. The slice can be taken down again, so the build at risk is no more than Epic 14's complexity of 4. Tests A14, *a failed publish can be detected and retried*.
- **Odds 3.** A14's uncertainty: nobody has seen how publishing fails in Warp Core Secret.
- **Effort 2.** The product team catches the failure in the block that publishes a report and retries it there, with low-code tools, on the copy of the product on NIPR before promoting it, and judges that easier than asking.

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

**Item 79 — Keep my reports in submission order while one is retried** · Score 3.00
- **Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Delivery · **Gate** — · **Blocked by** Item 78
- **Stake 3.** Without it a retried report could replace a later one as its reportable's latest, so subscribers would see a status that is no longer true.
- **Odds 2.** Epic 14's confidence is 80%.
- **Effort 2.** Holding each reportable's later reports behind one being retried, and publishing them in order once it is published.

**Item 56 — Which operational units, and which of their statuses, does each command need?** · Score 2.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Before launch · **Blocked by** nothing
- **Stake 3.** The answer decides which units, and which of their statuses, Epic 32 adds first, and is the baseline for 32.V1 and 32.V5. It doesn't decide whether Epic 32 is built, because the product owner confirmed on 6 October 2026 that every operational unit must publish.
- **Odds 2.** Every operational unit must join, but each command may need only some of its units' statuses, or statuses they don't report today.
- **Effort 3.** Meetings with each command the units are presented to or retained by, starting with the component commands MD3's units are presented to.

**Item 80 — Get my report fixed sooner when one fault fails many** · Score 2.00
- **Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Delivery · **Gate** — · **Blocked by** Item 78
- **Stake 2.** A fault that fails many reports would otherwise bury the product team in notifications, a small part of Epic 14.
- **Odds 2.** Epic 14's confidence is 80%.
- **Effort 2.** Telling which failures share a fault, from Item 78's record of attempts, and a reminder until the reports are published.

**Item 97 — How do reporters feel about reporting through the product?** · Score 2.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **Gate** Anytime · **Blocked by** nothing
- **Stake 2.** The answer adds epics for what frustrates reporters, but doesn't change Epic 32. Tests A67, *reporters keep using the product they report through*.
- **Odds 2.** A67's uncertainty: reporters have used the feedback tool to report problems, but nobody has asked how they feel about reporting.
- **Effort 2.** Questions to reporters at the units that publish today, with Sagar.

**Item 66 — Find the fix for a reported problem from its notification** · Score 1.33
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Gate** — · **Blocked by** nothing
- **Stake 2.** The triage guide and escalation list are most of Epic 26, whose Value is 2 now handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 3.** An entry for each kind of problem in the bug reports and incidents that have come in so far, an escalation list, and a link from each notification, written alongside the map from Item 65, *Find the Warp Core resource behind anything on a unit page*.

**Item 43 — Does every part built with code have an owner after handoff?** · Score 1.50
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 1.** The answer changes only who Epic 26's escalation list names, not what is built, and handoff is quarters away, though a part with no owner stops working after it. Tests A36, *every part built with code has an owner after handoff*.
- **Odds 3.** A36's uncertainty: S9LA's leadership has not chosen among the owners the options brief sets out.
- **Effort 2.** A decision from S9LA's leadership, and agreement from each owner it names.

**Item 65 — Find the Warp Core resource behind anything on a unit page** · Score 1.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Gate** — · **Blocked by** nothing
- **Stake 1.** The map every fix after handoff starts from, a small part of Epic 26, whose Value is 2 now handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 2.** One entry per thing on a unit page, written with Warp Core's own tools.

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

**Item 67 — Give the team taking over the access it needs** · Score 1.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Gate** — · **Blocked by** Item 41
- **Stake 1.** Without access, the team taking over can fix nothing once Rise8 leaves, but handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 2.** Granting permissions, markings and notifications with Warp Core's and the identity service's own tools, once the team is named and Item 41 is done.

**Item 51 — Report a problem with the unit and page it's about** · Score 2.00
- **Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 1.** The unit and page save the product team a question, a small part of Epic 24, and are taken off again if it doesn't use them. Tests A40, *the product team needs the unit and page of each problem*.
- **Odds 2.** A40's uncertainty.
- **Effort 1.** Two fields the product fills in from where the form was opened, and a count of the problems the product team had to ask about.

**Item 88 — Does the team taking over know Palantir Foundry?** · Score 0.80
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **Gate** Before launch · **Blocked by** nothing
- **Stake 2.** The triage guide is written for a reader who knows Foundry, so if the team doesn't, the guide and the handover period change, though not the map, and Epic 26's Value is 2 now handoff is quarters away. Tests A64, *the team taking over knows Palantir Foundry*.
- **Odds 2.** A64's uncertainty: Foundry experience is the least we take the team to have, but nobody can check it until the product owner names the team.
- **Effort 5.** Nothing can be asked until the product owner names the team taking over, which they have not yet done.

**Item 52 — See what became of each problem I reported** · Score 1.00
- **Epic** Epic 39 — Know my problem is being worked on · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 1.** The whole of Epic 39, whose Value is 1, cut if reporters don't open the list, and Items 68 and 69 build on each problem's state. Tests A41, *reporters need to see what became of a problem*.
- **Odds 2.** A41's uncertainty.
- **Effort 2.** A state on each problem and a list for its reporter, built with low-code tools, and a count of follow-up questions from the product team's records.

**Item 68 — Get each problem fixed with Rise8 during the handover period** · Score 1.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Gate** — · **Blocked by** Item 52, Item 66
- **Stake 1.** The handover period is how the team taking over learns each kind of fix, and 26.V1 to 26.V3 count what it records, but handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 2.** Two fields on each fix, a reopen action, and guide entries added as fixes are made.

**Item 69 — Get a missing reportable added from the triage guide after handoff** · Score 0.40
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Gate** — · **Blocked by** Item 52, Item 66
- **Stake 1.** One kind of problem, a missing reportable, in an epic whose Value is 2 now handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 5.** One guide entry, but it waits for Epic 23, *Keep each unit's list of systems as data, not code*, to go live, so that a reportable can be added as data without code.

**Item 74 — See that my report was published** · Score 3.00
- **Epic** Epic 13 — Know my report was published · **Kind** Probe · **Gate** — · **Blocked by** nothing
- **Stake 2.** The whole of Epic 13, which is deleted if reporters say they are already sure their reports were published, and how they know. Tests Problem is real.
- **Odds 3.** Only our belief that reporters take publishing on trust. Few called to check or submitted twice before it went live.
- **Effort 2.** A state of "Publishing" or "Published" read back from the published dataset, without the publish time, built with low-code tools, and asking reporters how sure they are before and after it goes live.

**Item 81 — See that my report is being retried** · Score 4.00
- **Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Delivery · **Gate** — · **Blocked by** Item 78, Item 74
- **Stake 2.** The reporter sees the retry instead of a report left on "Publishing", a small part of Epic 14.
- **Odds 2.** Epic 14's confidence is 80%.
- **Effort 1.** One more state on the publishing state Item 74, *See that my report was published*, shows, read from Item 78's record of attempts.

**Item 82 — See the time my report was published** · Score 0.25
- **Epic** Epic 13 — Know my report was published · **Kind** Delivery · **Gate** — · **Blocked by** Item 74
- **Stake 1.** The publish time, a small part of Epic 13 once Item 74, *See that my report was published*, shows whether the report was published.
- **Odds 1.** Epic 13's confidence is 50%.
- **Effort 4.** The product team judges reading the publish time back from the published dataset much harder than reading the state.

**Item 85 — See my submitted reports' values under the right names** · Score 9.00
- **Epic** Epic 5 — Look back at what was reported; Epic 12 — See every version of a report · **Kind** Delivery · **Gate** — · **Blocked by** nothing
- **Stake 3.** The history shows the status reason under *Status Changed Due To* and the user who changed the status under *Status Reason*, so an incoming reporter reads the wrong reason a reportable is down and may report or correct it again. Other labels differ between the history and a report's versions, so the reporter has to work out which values match. The report's status and its status change's own status are both named *Status*, each shown with what it belongs to, because recording a status change doesn't report it. Watch officers are unaffected, since they read the published dataset, which is right.
- **Odds 3.** A confirmed fault: reporters see the two values swapped in the history, the product team confirmed watch officers see them correctly, and the names match the published dataset's or each other's.
- **Effort 1.** Changing which value two labels show and renaming five labels, with low-code tools, and two automated tests.

**Item 77 — Get changes to reporting sooner, from one path through each workflow** · Score 4.00
- **Epic** Epic 10 — Record a status change; Epic 7 — Hold a status change until it's confirmed; Epic 1 — Report once, reach every subscriber; Epic 8 — Correct a report I got wrong; Epic 28 — Report an incident's status changes together; Epic 6 — Change only the units I have permission for; Epic 9 — Show each reportable only to people cleared for it; Epic 30 — Get a failed submission fixed without reporting it · **Kind** Upkeep · **Gate** — · **Blocked by** nothing
- **Stake 4.** Recording a status change, submitting a report and correcting one are the workflows every report passes through, so every enhancement to reporting reaches reporters sooner and is less likely to stop them reporting, and whoever keeps the code after handoff has one path to learn for each instead of several (see A36, *every part built with code has an owner after handoff*).
- **Odds 3.** The product team's records show the branching slows and breaks changes: changes went back to development because they worked for only some of the 7 paths, and one path missed while hardening the code was caught only by manual testing, which meant going through development, testing and release again.
- **Effort 3.** Three workflows, one at a time, each checked against the full suite and the end-to-end tests.

---

## Item 58 — See 2 NWS's status now it is released to allies

**Epic** Epic 33 — See 2 NWS's status now it is released to allies · **Kind** Delivery · **For** watch officer · **Covers** 33.1, 33.3–33.9 · **Blocked by** nothing

**As a** watch officer at an allied stakeholder, **I want** every status change of 2 NWS classified SECRET with the REL TO FVEY caveat, **so that** I read them in my own products from the published dataset.

**Context**
Every reportable of 10 SOPS and 2 NWS is classified SECRET with the NOFORN caveat. Each status change has its reportable's classification (see Epic 10, *Record a status change*), and the product hides a reportable and its status changes from anyone not allowed to see their classification, and each report only from those not allowed to see its own (see Epic 9, *Show each reportable only to people cleared for it*), so of 10 SOPS and 2 NWS allied stakeholders see only the text of the reports each reporter released, without the reportable, its status level or the time of incident. Reporters cannot change a reportable's classification (Epic 9's case 9.4, *a reportable's classification cannot be edited*). The order names only 2 NWS, and this slice changes it for 2 NWS. It cannot be released with no caveat, so it is classified SECRET with the REL TO FVEY caveat, as the product team did before for other units whose status changes allies could not see. 10 SOPS is not released and keeps the NOFORN caveat, so afterwards every real unit's reportables are SECRET with the REL TO FVEY caveat except 10 SOPS's. The slice changes the test squad's reportables the same way, so a problem an allied stakeholder has with a unit's status can be replicated on it. The order covers every status change 2 NWS has recorded, earlier ones included, but not their reports, which can be at any classification (found by Item 57, *Does the order release what the two units reported before it?*). The change is to the data alone, made with a custom Action, so nothing in the product's code or screens changes. 2 NWS has confirmed it is safe to release. The product team has run the Action on Secret staging and checked every workflow in every session scope, and the release to Secret production is targeted for 6 October 2026 at 1000 MT. Changing any unit's reportables with Warp Core's own tools, without a custom Action, is Epic 23, *Keep each unit's list of systems as data, not code*.

**We ship**
- Every reportable of 2 NWS is changed from SECRET with the NOFORN caveat to SECRET with the REL TO FVEY caveat. No other real unit's reportables change, and 10 SOPS keeps the NOFORN caveat.
- Every reportable of the test squad is changed the same way. Nothing else about the test squad changes, and it stays open only to the product team.
- Every status change of those reportables takes the new classification, those recorded before the change and those still waiting as drafts included.
- Every report keeps the classification its reporter gave it, and no version is changed.
- Reporters still set each new report's classification. A report classified SECRET with the REL TO FVEY caveat is shown in full to allied stakeholders. A report still carrying the NOFORN caveat shows them its reportable and status change but not its report fields.
- Only the product team makes the change, with a custom Action, one of Warp Core's low-code tools, run on Secret staging and then in Secret production. It changes only the reportables of 2 NWS and the test squad and their status changes, and nothing in the product's code or screens.
- If the change goes wrong, the product team changes the same reportables back to SECRET with the NOFORN caveat, and their status changes take it with them.

**Out of scope**
- Changing any report's classification: nothing, because the order leaves reports as they are.
- Changing a unit's reportables with Warp Core's own tools, without a custom Action: Epic 23.
- 10 SOPS: nothing, because the order does not name it, so it stays hidden from allied stakeholders.
- Any other real unit: nothing, because every other one is already SECRET with the REL TO FVEY caveat.

**Test cases**
Copied from Epic 33. The epic owns them, so a change is made there first.

**33.1 · Success**
- **Given** Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat
- **Then** A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's

**33.3 · Failure**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset
- **Then** They see System 1 and its status change, but not the report fields

**33.4 · In progress**
- **Given** A draft for Unit A's System 1 was recorded before the change
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat
- **Then** Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields

**33.5 · Empty**
- **Given** Unit A's System 2 has never had a status change
- **When** The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset
- **Then** There is no status change or report of System 2 for them to see

**33.6 · Success**
- **Given** Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat
- **Then** Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's current status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields

**33.7 · Success**
- **Given** The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The product team changes System 9 to SECRET with the REL TO FVEY caveat
- **Then** System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team

**33.8 · Success**
- **Given** Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B
- **When** The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat
- **Then** System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees neither System 3 nor its status changes

**33.9 · Reverted**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat, and has status changes from before and after the change
- **When** The product team changes System 1 back to SECRET with the NOFORN caveat
- **Then** System 1 and every one of its status changes carry the NOFORN caveat again, so a user from an allied stakeholder sees neither. Each report keeps its own classification and every version is unchanged

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In Secret production, every reportable of 2 NWS and of the test squad shows SECRET with the REL TO FVEY caveat, and 10 SOPS's reportables still carry the NOFORN caveat, the only ones that do. 2 NWS's earlier status changes show SECRET with the REL TO FVEY caveat, its reports keep their classification, and the test squad is still open only to the product team.
- Before the Action runs in Secret production, the product team backs up the data it changes. For four hours afterwards it watches the activity dashboard and the production error alerts. If the dashboard stops showing normal activity, or an alert fires, it changes the reportables back, which takes about 5 minutes, or restores the backup if the data was damaged, which takes up to an hour.
- An allied stakeholder confirms they see the next status change 2 NWS publishes, and still see neither 10 SOPS's reportables nor its status changes.

---

## Item 95 — Which unit joins first, and what must it report?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Requirement · **For** unit reporter · **Tests** A69, *a new unit can report with what the product does today* · **Gate** Before delivery · **Blocked by** nothing

**We believe** the product owner can name the first of the operational units that don't publish yet, and that its reportables are OPSCAP and SYSCAP reportables like those the product already offers, each with status levels and a classification, so it can join with what the product does today (see A69).

**To find out** before Item 96, *Try reporting my unit's status through the product*, starts, we ask the product owner which unit joins first and which commands it is presented to or retained by, and ask the unit for each of its reportables: its kind, the status levels it allows and its classification, and who its reporters are.

**We'll know** when the first unit and each of its reportables are named, with kind, status levels and classification, and every kind is one the product already offers. Item 96 then adds the unit. The real status levels and the command with tactical control are entered only in Secret production.

**If not** if the unit needs a kind of reportable, or something else, the product doesn't offer, close A69 as disproved for that need, add it to Epic 32 or a new epic, with a delivery item, and ask the product owner whether another unit that needs nothing new should join first.

---

## Item 89 — Read every report on Maven, beside each unit's status

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **For** watch officer · **Covers** 32.6–32.12 · **Blocked by** nothing

**As a** watch officer at a component command, **I want** every published report to reach Maven with its report fields and earlier versions, beside each reportable's current status, **so that** my command's products can show why a unit's reportable is down, when it will be back and what is being done, from the unit's own report.

**Context**
The published dataset already reaches Maven, the joint force's instance of the platform, where the component commands that MD3's units are presented to build their products. Nobody has checked whether the published reports arrive there, or only the published reportables with their current status. Palantir says the way the product publishes makes sending its data to another instance of its platform simple, and adds no field, and Maven and Warp Core Secret are both Palantir Foundry, so each report's classification controls who sees it on Maven as it does on Warp Core Secret. So this slice is mostly a check: the product team confirms the reports arrive, and connects them only if they don't. It starts Epic 32's delivery. Item 90, *Get a new unit's status published without a code change*, adds the units. Where the component command learns why a unit is down today is taken by Item 83, *Where does the component command learn why a unit is down?*, before this slice launches.

**We ship**
- Every version of every published report reaches Maven with its report fields and the latest version marked, beside the published reportables, with the same fields as in Warp Core Secret. No field is added, renamed or removed.
- Each report reaches Maven with its own classification and its status change's, and Maven shows a reportable, its status changes and each report only to users allowed to see them, as on Warp Core Secret (see Epic 9, *Show each reportable only to people cleared for it*).
- Only published reports reach Maven. A draft never does.
- If the reports already reach Maven, nothing is built and the slice is the check. If they don't, they are connected with the platform's own tools.

**Out of scope**
- Going from a reportable's status to its report and earlier versions in a component command's own products: theirs to build (see *What subscribers build* in spec.md).
- Adding the units the component commands need: Item 90.

**Test cases**
Copied from Epic 32. The epic owns them, so a change is made there first.

**32.6 · Success**
- **Given** Unit A has published a report for System 1 at NMC with every required report field
- **When** A subscriber on Maven reads the published dataset
- **Then** They see System 1 at NMC, and the report with its status reason, mission impact, actions taken, ETRO and submission time, the same as on Warp Core Secret

**32.7 · Success**
- **Given** A report of Unit A has been corrected twice
- **When** A subscriber on Maven reads it
- **Then** All three versions are there in order, and the latest is marked as the one subscribers see

**32.8 · Success**
- **Given** One of Unit A's reports for System 1 has been invalidated
- **When** A subscriber on Maven reads the published dataset
- **Then** The report is there, marked invalid, and System 1's current status comes from its remaining valid reports

**32.9 · Failure**
- **Given** A user on Maven is not allowed to see System 3's classification, and System 3's reports have its classification
- **When** They read the published dataset on Maven
- **Then** System 3, its status changes and its reports are not shown

**32.10 · Failure**
- **Given** A report for System 3 is classified lower than System 3, and a user on Maven is allowed to see only the report's classification
- **When** They read the published dataset on Maven
- **Then** They see its report fields but not System 3 or its status change

**32.11 · In progress**
- **Given** Unit A has a draft for System 2 waiting
- **When** A subscriber on Maven reads the published dataset
- **Then** Nothing of the draft is there, and System 2's current status comes from its last published report

**32.12 · Empty**
- **Given** Unit B has never reported
- **When** A subscriber on Maven reads Unit B's reports
- **Then** They find none, and no error

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- On Maven, the product team reads the test squad's reports with every version and the latest marked, and a user not allowed to see a reportable's classification sees neither it nor its reports.
- The *Maven* entry in the spec.md glossary no longer says nobody has checked that the published reports arrive.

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

## Item 96 — Try reporting my unit's status through the product

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Probe · **For** unit reporter · **Tests** A69, *a new unit can report with what the product does today* · **Covers** no new case: adding a unit as units are added today is already delivered, and the reports this slice counts reaching the published dataset are asserted by Epic 1's case 1.1, *a submitted report appears in the published dataset once* · **Blocked by** Item 95

**As a** unit reporter at the first operational unit to join the product, **I want** my unit and its reportables in the product, and to report a real status change through it, **so that** I find out whether it does what my commands need, and tell the product team what is missing.

**Context**
About 20 of CFC's roughly 40 operational units publish through the product, and the product owner wants every operational unit presented to or retained by a command to publish. The plan is to make one unit demoable, iterate until it is valuable to its commands, then add the next units, starting with MD3's. Today the product team adds each unit in the product's code, with a release, and builds its unit page. Item 87, *Get a new reportable offered without waiting on an engineer*, and Item 91, *Report from a page generated for my unit*, move units into data, and Item 90, *Get a new unit's status published without a code change*, adds the rest as data. This slice doesn't wait for them: it adds the first unit, which Item 95, *Which unit joins first, and what must it report?*, names, the way units are added today, and puts the product in its reporters' hands to learn what they can and can't do.

**We ship**
- The product team adds the unit Item 95 names, with each reportable's kind, status levels and classification from Item 95, as units are added today, and builds its unit page. It reaches reporters through a release.
- The unit's command with tactical control is recorded, so the activity dashboard shows its activity under that command (see Epic 31, *Keep reports reaching my command's network*). It is classified, and is entered only in Secret production.
- The unit's reporters get unit permission from the shared identity service, as every reporter does (see Epic 6, *Change only the units I have permission for*), and each reportable is shown only to users allowed to see its classification (see Epic 9, *Show each reportable only to people cleared for it*).
- The product team demonstrates the product to the unit's reporters, who then record and submit real status changes through it.
- Nothing new is built for the unit. Anything its reporters need that the product doesn't do goes into an epic first, with a delivery item.
- It is built with Warp Core's low-code tools, as every unit page is. The unit can be taken out again, as a unit added in code can, and its reports stay in the published dataset.

**Out of scope**
- Adding units as data, and the units after the first: Item 90.
- Generating the unit's page from its data: Item 91.
- Getting the unit's reports to Maven: Item 89.

**Test cases**
None of its own. Epic 1's case 1.1 asserts that each report the unit submits appears in the published dataset once.

**We believe** a unit joining the product can report its OPSCAP and SYSCAP to its commands with what the product does today (see A69).

**To find out** the product records each report the unit submits in the published dataset, with its reporter and submission time. Over the demonstration and the sample period after it, we count the unit's reports there, and ask its reporters what they could and couldn't do to report to their commands, and whether they still sent its status any other way.

**We'll know** when the unit's reporters submit its status changes through the product and name nothing they can't do. Close A69 as confirmed: the unit is demoable, and Item 90 adds the next units.

**If not** close A69 as disproved for what they name, add each missing need to Epic 32 or a new epic with a delivery item, and iterate the first unit until it is valuable to its commands before adding the next.

**Done when**
- In Secret production, the unit's reporters have submitted reports through the product, each appears in the published dataset once, and its activity shows under its command on the activity dashboard.
- The reporters' answers, and the count of the unit's reports, are recorded in the item's result.

---

## Item 94 — If a unit's data were ready tomorrow, how soon could its reporters try the product?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Feasibility · **For** unit reporter · **Tests** A68, *the remaining units can be added within quarters* · **Gate** Before launch · **Blocked by** nothing

**We believe** that once a unit's reportables are known, the product team can add it and put the product in its reporters' hands quickly enough to add the roughly 20 operational units that don't publish yet within months to quarters, as the product owner plans (see A68).

**To find out** alongside Epic 32's delivery, the product team adds a placeholder unit on the copy of the product on NIPR, end to end: its reportables, its command, its reporters' permissions, its page and the release. It times each step, the way units are added today and again once Item 87, *Get a new reportable offered without waiting on an engineer*, and Item 91, *Report from a page generated for my unit*, are done, and lists what it needs from each unit before it can start.

**We'll know** when we know how long one unit takes from its data to its reporters trying the product, which step takes longest, and what each unit must supply. If 20 units fit the product owner's plan, close A68 as confirmed.

**If not** close A68 as disproved, rescore Epic 32's complexity, raise the work on the step that takes longest, such as Item 91's generated page, and ask the product owner which units come first.

---

## Item 87 — Get a new reportable offered without waiting on an engineer

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Delivery · **For** unit reporter · **Covers** 23.1–23.7 · **Blocked by** nothing

**As a** unit reporter, **I want** a reportable my unit gains, or a change to the status levels a reportable allows, offered to me once the product team adds it and releases it, without waiting on an engineer, **so that** I report it through the product instead of by phone or email.

**Context**
What each unit reports is set partly in the product's code: its reportables, each one's kind (OPSCAP or SYSCAP), status levels and classification. So every change needs an engineer and a release, and has taken the product team a few days. Until it is made, the reporter reports the reportable the old way and subscribers don't find it in the published dataset. This slice moves all of it into data that the product reads, so the product team makes each change with Warp Core's own data tools. It is all of Epic 23 but the page generated for a new unit, which Item 91 tries. A form for people outside the product team is Epic 38, *Add my unit's reportables without the product team*, and adding a whole unit with its command is Epic 32, *Get the status of every operational unit presented to or retained by my command*. The baseline for what a missing reportable costs is taken by Item 62, *What does a reportable missing from the product cost?*, before this slice launches.

**We ship**
- Units, their reportables, and each reportable's kind, status levels and classification are kept as data in Warp Core Secret, not in code, and every part of the product that offers, records or hides a reportable reads them from there (see Epic 9, *Show each reportable only to people cleared for it*, and Epic 10, *Record a status change*). The real status levels are classified and are entered only in Secret production. The NIPR copy and the tests use placeholder levels.
- The product team adds, changes and retires them with Warp Core's own data tools, with no code change. Each change still reaches reporters through a release. Only the product team holds edit rights on the data, and a change by anyone else is refused.
- Saving a reportable without a kind, status levels or classification is refused, and the missing value is named.
- A retired reportable is no longer offered for new status changes. Its reports stay in the unit's history and in the published dataset.
- Adding a reportable leaves the drafts already waiting unchanged.
- It is built with Warp Core's low-code tools.

**Out of scope**
- A form for people outside the product team: Epic 38.
- Adding a whole unit and the command with tactical control of it: Epic 32, in Item 90, *Get a new unit's status published without a code change*.
- Measuring what a missing reportable costs: Item 62.
- A unit page generated for a unit added as data: Item 91, *Report from a page generated for my unit*.

**Test cases**
Copied from Epic 23. The epic owns them, so a change is made there first.

**23.1 · Success**
- **Given** Unit A gains System 4, which allows FMC and NMC
- **When** The product team adds System 4 to Unit A as SYSCAP, with its status levels and classification, in the data, releases the change, and the reporter then records a status change
- **Then** System 4 is offered, with only FMC and NMC, and no code was changed

**23.2 · Success**
- **Given** System 1 no longer allows PMC
- **When** The product team removes PMC from System 1 in the data
- **Then** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**23.3 · Failure**
- **Given** A reportable for Unit A without a kind, status levels or classification (one case each)
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.4 · Failure**
- **Given** A user who is not on the product team
- **When** They try to change Unit A's reportables in the data
- **Then** The change is refused, and Unit A's page is unchanged

**23.5 · In progress**
- **Given** The reporter has a draft for System 1 waiting
- **When** The product team adds System 4 to Unit A
- **Then** The draft is unchanged, and System 4 is offered for the next status change

**23.6 · Reverted**
- **Given** System 4 has published reports
- **When** The product team retires it
- **Then** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**23.7 · Empty**
- **Given** Unit B has no reportables
- **When** The product team opens Unit B in the data
- **Then** Unit B holds no reportables, and its page lists none

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- No unit, reportable, kind, status level or classification is left in the product's code.
- In Secret production, the product team adds a reportable to the test squad, removes a status level and retires a reportable with Warp Core's own data tools, and each is offered or withdrawn once released, with no code change.
- Epic 23's *Problem* no longer says what a unit reports is set partly in code.

---

## Item 86 — Who should keep units and their reportables up to date?

**Epic** Epic 38 — Add my unit's reportables without the product team · **Kind** Requirement · **For** unit reporter · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** the product owner will name people outside the product team, at the command with tactical control or at the unit, to add units and their reportables and change the status levels they allow, so that the published dataset grows without the product team as the gate. Which of the options for who maintains the product leadership chooses decides it (see the options brief).

**To find out** before Epic 38's delivery starts, once S9LA's leadership has given its steer on the options brief, we ask the product owner whether anyone outside the product team will keep units and reportables up to date, who, and for which units, and we ask those people whether they would.

**We'll know** when the product owner names at least one person outside the product team, and that person says they would make the changes for their units. Who they are, and how their units' changes reach the product today, is the baseline for 38.V1, the epic's *Outcome reached* case.

**If not** delete Epic 38: the product team keeps the data with Warp Core's own tools under Epic 23, *Keep each unit's list of systems as data, not code*, and no form is needed.

---

## Item 91 — Report from a page generated for my unit

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Probe · **For** unit reporter · **Tests** A65, *a unit's page can be generated from its data* · **Covers** 23.8 · **Blocked by** Item 87

**As a** unit reporter in a unit newly added to the product, **I want** a unit page generated from my unit's data, **so that** I can report from the release that adds my unit, without waiting for a page to be built for it.

**Context**
A unit reports from its unit page. A unit added only as data has none until one is built for it, so adding a unit isn't only a data change. Item 87, *Get a new reportable offered without waiting on an engineer*, moves units and reportables into data. This slice tries to generate a new unit's page from that data. The product team doesn't know whether Warp Core's low-code tools can do it, so it builds it to find out. Item 90, *Get a new unit's status published without a code change*, adds whole units for Epic 32, *Get the status of every operational unit presented to or retained by my command*, and uses the generated page if this slice shows it works. If it doesn't, Item 90 builds each new unit's page, as unit pages are built today, so Epic 32 goes ahead either way.

**We ship**
- A unit added as data gets a unit page generated from its data, listing its reportables with the status levels each allows, so its reporters can report from the release that adds it, with no page built for it.
- The generated page asks the shared identity service for unit permission and shows each reportable only to users allowed to see its classification, as every unit page does (see Epic 6, *Change only the units I have permission for*, and Epic 9, *Show each reportable only to people cleared for it*).
- Units already in the product keep their pages, so the slice can be taken down again.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Adding a whole unit with its command and its reporters' permissions: Item 90.

**Test cases**
Copied from Epic 23. The epic owns them, so a change is made there first.

**23.8 · Success**
- **Given** Unit C is added in the data with System 5, which allows FMC and NMC, and the change is released
- **When** A reporter with unit permission for Unit C opens the product
- **Then** Unit C has a unit page, generated from its data, listing System 5, and they can record a status change of it

**We believe** a unit's page can be generated from its data with Warp Core's low-code tools, so a new unit needs no page built for it (see A65).

**To find out** while building it, the product team generates a page for a placeholder unit added as data on the copy of the product on NIPR, then for a unit added to the test squad's data in Secret production, and records a status change from it, as case 23.8 asserts.

**We'll know** when a reporter records, submits and corrects a status change from a generated page as they do from a page built for their unit. Close A65 as confirmed.

**If not** close A65 as disproved, take the generated page out of Epic 23 and raise its complexity, since each new unit then needs a page built for it, and ask the product team what building one takes. Epic 32 still adds units, with a page built for each, and is rescored only if building one is harder than it is today.

**Done when**
- An automated test for case 23.8, citing its ID, fails against a stub and passes against the product.
- In Secret production, a unit added to the test squad's data gets a generated page once released, and a status change recorded from it reaches the published dataset.
- Epic 23's *Problem* no longer says a unit added as data has nowhere to report from.

---

## Item 90 — Get a new unit's status published without a code change

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **For** watch officer · **Covers** 32.1–32.5 · **Blocked by** Item 87, Item 91

**As a** watch officer, **I want** each operational unit presented to or retained by my command added to the product as data, with the command that has tactical control of it, **so that** I read its status in my command's products instead of calling it.

**Context**
Today the product team adds each unit in the product's code, with a release. Item 87, *Get a new reportable offered without waiting on an engineer*, moves units and their reportables into data, and Item 91, *Report from a page generated for my unit*, tries to generate a new unit's page from it. This slice waits for that answer, but not for it to be yes: it adds a whole unit as data, with the command that has tactical control of it and its reporters' permissions, and retires a unit that stops reporting. The units are the operational units that don't publish yet, after the first, which Item 96, *Try reporting my unit's status through the product*, adds the way units are added today. They join in the order Item 56, *Which operational units, and which of their statuses, does each command need?*, gives, starting with MD3's, the electronic warfare units CFC is presenting to component commands. Item 89, *Read every report on Maven, beside each unit's status*, gets their reports to Maven.

**We ship**
- The product team adds a unit with its reportables as data, with Warp Core's own data tools, with no code change. It still reaches reporters through a release. Only the product team holds edit rights on the data, and a unit added by anyone else is refused.
- The same data records the command with tactical control of the unit, which the activity dashboard reads to show the unit's activity under that command (see Epic 31, *Keep reports reaching my command's network*). It is classified, and is entered only in Secret production. The NIPR copy and the tests use placeholder commands.
- The unit's reporters report from its unit page, generated from its data if Item 91 shows a page can be (see A65, *a unit's page can be generated from its data*), or built for it by the product team, as unit pages are built today, if it can't.
- The unit's reporters get unit permission from the shared identity service, as every reporter does. A user without it sees the unit's page read-only, with how to request it (see Epic 6, *Change only the units I have permission for*).
- A unit added with no reportables lists none, and no status change can be recorded for it.
- A retired unit is no longer offered for new status changes. Its reports stay in its history and in the published dataset.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Getting the unit's reports to Maven: Item 89.
- Which units to add first: Item 56.
- The first unit, added the way units are added today: Item 96.

**Test cases**
Copied from Epic 32. The epic owns them, so a change is made there first.

**32.1 · Success**
- **Given** Unit C is not in the product. Command 1 has tactical control of it, and it has System 5, which allows FMC and NMC
- **When** The product team adds Unit C with System 5 and Command 1, and a reporter with unit permission for Unit C records and submits a status change of System 5
- **Then** The report appears in the published dataset, and each network's activity dashboard shows Unit C's activity under Command 1

**32.2 · Failure**
- **Given** A user who is not on the product team
- **When** They try to add a unit in the data
- **Then** No change is offered, and a unit added anyway is refused

**32.3 · In progress**
- **Given** Unit C has been added, and a user has no unit permission for it yet
- **When** They open Unit C's page
- **Then** The page is read-only, and says they have no unit permission and how to request it from the identity service

**32.4 · Empty**
- **Given** Unit C has been added with no reportables
- **When** A reporter with unit permission for Unit C opens its page
- **Then** No reportables are listed, and no status change can be recorded

**32.5 · Reverted**
- **Given** Unit C has published reports, and it stops reporting through the product
- **When** The product team retires Unit C
- **Then** Unit C is no longer offered for new status changes. Its reports stay in its history and in the published dataset

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- On the NIPR copy, the product team adds and retires a placeholder unit. In Secret production, it adds the first unit Item 56 names, a reporter with unit permission submits a report, and the report appears in the published dataset and on each network's activity dashboard under its command, once it is released.
- Epic 32's *Problem* no longer says the product team adds each unit in code.

---

## Item 17 — Does any subscriber need to see which reports share an incident?

**Epic** Epic 19 — Link a status change to the change that caused it · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** some subscriber needs to see which reports come from the same incident, and today the reporter explains the connection in each status reason or by phone. Reporters already record and submit an incident's changes together (see Epic 28, *Report an incident's status changes together*), but each reaches subscribers as its own report, and subscribers haven't asked for them to be grouped.

**To find out** we ask watch officers and the other subscribers, such as HQ, whether anyone groups reports by incident, for example for later analyses, who does it, why, and what else they would need. Epic 1, *Report once, reach every subscriber*, is live, so we also count the status reasons in the published dataset over the sample period that refer to another reportable's change.

**We'll know** when a named subscriber groups reports by incident and says why. Their answer names Epic 19's user and what it must do, and the count is the baseline for 19.V1, the epic's *Outcome reached* case.

**If not** delete Epic 19.

---

## Item 63 — See my stale drafts above the list

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Probe · **For** unit reporter · **Covers** 27.1–27.7 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** my unit's stale drafts shown above its list of drafts, oldest first, and counted while the list is collapsed, **so that** I submit or dismiss each one instead of losing it under newer drafts.

**Context**
Recording a status change drafts a report (see Epic 7, *Hold a status change until it's confirmed*), and the unit page lists drafts newest first, in a list that can be collapsed, so a draft left waiting sinks under newer ones. The product already records who recorded each status change, and who submitted or dismissed each draft, and when (Epic 6's case 6.1, *each allowed change is recorded with the user and when*), so how long each draft waited can be counted from the product's data, before and after this slice. This slice builds the whole of Epic 27 as a probe. Whether old drafts wait because they are buried is only our belief, and showing them to reporters answers it more cheaply than asking about each one, with a view that can be taken down again. Whether commands needed the late reports sooner is Epic 27's 27.V3, *the late reports are the ones commands need*, once this probe has its list of late reports. Why status changes are recorded late, which holds up most reports, is Item 44, *Why are reports submitted days to months after the incident?*, for Epic 20, *Get a draft from a system's own status*.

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

**27.1 · Success**
- **Given** Unit A has a stale draft for System 1 and a newer draft for System 2
- **When** The reporter opens Unit A's page
- **Then** The System 1 draft is shown above the list as stale, and the list still shows System 2 first

**27.2 · Success**
- **Given** Unit A has three stale drafts, and its list of drafts is collapsed
- **When** The reporter opens Unit A's page
- **Then** The collapsed list says three drafts are stale

**27.3 · In progress**
- **Given** A draft for System 1 has not yet waited long enough to be stale
- **When** The reporter opens Unit A's page
- **Then** It is shown only in the list, not as stale

**27.4 · Failure**
- **Given** Unit A has a stale draft for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When** They open Unit A's page
- **Then** The System 3 draft is neither shown nor counted

**27.5 · Success**
- **Given** Unit A has a stale draft for System 1
- **When** The reporter submits it
- **Then** The report is published, and the draft is no longer shown or counted as stale

**27.6 · Reverted**
- **Given** Unit A has a stale draft for System 1
- **When** The reporter dismisses it
- **Then** Nothing is published, and the draft is no longer shown or counted as stale

**27.7 · Empty**
- **Given** Unit A has drafts, none of them stale
- **When** The reporter opens Unit A's page
- **Then** Nothing is shown above the list, and the collapsed list shows no stale count

**We believe** reporters leave old drafts waiting because each new draft buries them under newer ones, in a list that can be collapsed, not because they mean to.

**To find out** before it goes live, we count from the product's data, by unit, the reports submitted over the sample period after their draft became stale, and the drafts that are stale on the day it goes live. Once it is live, we count the same over the sample period, and ask the reporter of each draft that stays stale, or is submitted stale, why it waited.

**We'll know** when reporters submit or dismiss the stale drafts once they see them, and fewer drafts wait. That confirms the problem, and the counts before it went live are the baselines for 27.V1 and 27.V2, Epic 27's *Outcome reached* cases.

**If not** if few drafts were stale before it went live, take the view down and delete Epic 27. If reporters say stale drafts wait for another reason, such as report fields that aren't known until later, rewrite Epic 27 for that reason with the product owner.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a unit page with a stale draft shows it above the list, and its collapsed list shows the count.
- The baselines are counted from the product's data before it goes live.

---

## Item 84 — Do the published reports say what is broken and when it will be back?

**Epic** Epic 37 — See which part of a system is broken · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before delivery · **Blocked by** nothing

**We believe** watch officers need to know which part of a system is broken, when it will be back and what is being done, and that the report fields give them the last two, in the ETRO and the actions taken, but not the first as a value their products can show. SPACEFOR-NORTH, a component command, asked on 30 September 2026 to go from a system's status to which part is broken, the fix time and its maintenance history. Its staff are writing down, with the units being presented to it, what they need reported, and agreed to send it to the product team. In a follow-up, its new operations cell asked, at the most basic level, for OPSCAP and SYSCAP, personnel and maintenance windows, and the component command will send example dashboards before saying what data it needs.

**To find out** before Epic 37's delivery starts, we read SPACEFOR-NORTH's requirements and example dashboards when they arrive. We count, from the published dataset over the sample period, the reports of SYSCAP reportables below FMC whose status reason names a part of the system. We ask watch officers at SPACEFOR-NORTH and at CSpOC to read a sample of published reports and say what is missing, how often they asked a unit or CSpOC which part was broken, and what they mean by a system's maintenance history, personnel and maintenance windows.

**We'll know** when watch officers say which part is broken is what the reports leave out, and few status reasons name it. That confirms Epic 37's problem, and the share and the count of questions are the baselines for 37.V1, the epic's *Outcome reached* case.

**If not** if status reasons already name the part, or watch officers don't need it as its own value, delete Epic 37. If by maintenance history they mean a reportable's earlier reports, show them where those are in the published reports. If they mean records kept in a maintenance system, add an epic to the roadmap to publish them. If they need the status of a unit's personnel, or its planned maintenance windows, add an epic to the roadmap for each.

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
- Warning when a report is classified higher than its reportable: only if Epic 33's 33.V2, *2 NWS's reports that still carry the NOFORN caveat*, finds reporters keep the caveat (see A44, *reporters drop the NOFORN caveat on 2 NWS's reports*).

**Test cases**
Copied from Epic 29. The epic owns them, so a change is made there first.

**29.1 · Success**
- **Given** A draft for System 3
- **When** The reporter sets a report classification lower than System 3's
- **Then** The draft warns that subscribers allowed to see only that classification will see the report text but not the status change

**29.2 · Success**
- **Given** A draft for System 3 shows the warning
- **When** The reporter submits anyway
- **Then** The report is published with its own classification, and its status change keeps System 3's

**29.3 · Failure**
- **Given** System 3's classification cannot be loaded
- **When** The reporter sets a report classification
- **Then** The draft says the classification could not be checked. It does not show the classification as safe

**29.4 · Empty**
- **Given** A draft for System 3
- **When** The reporter sets a report classification the same as or higher than System 3's
- **Then** No warning is shown

**29.5 · In progress**
- **Given** The reporter has selected drafts for System 1 and System 3, and System 3 is classified higher than System 1
- **When** They set one report classification at System 1's
- **Then** The warning names System 3's draft only

**29.6 · Reverted**
- **Given** A draft for System 3 shows the warning
- **When** The reporter raises the report classification to System 3's
- **Then** The warning goes away, and the draft keeps its other report fields

**We believe** no reporter means to classify a report lower than its reportable, so each one that is was a mistake, and left subscribers allowed to see only the report's classification with the report text but not the status change.

**To find out** before it goes live, we count the published reports classified lower than their reportable in the product's data over the sample period, ask the reporters who submitted them whether they meant it and why, and ask the product owner whether the governing reporting instruction ever calls for it. Once it is live, we count the same over the sample period, and ask the reporter of each one submitted despite the warning whether they meant it.

**We'll know** when some were submitted before it went live, none was meant, and fewer are submitted after. The count before it went live is the baseline for 29.V1, the epic's *Outcome reached* case.

**If not** if none was submitted before it went live, or every one was meant, take the warning down, delete Epic 29, and put the reason in Epic 9.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a draft with a report classification lower than its reportable's shows the warning, and still submits.
- The baseline is counted from the product's data before it goes live.

---

## Item 83 — Where does the component command learn why a unit is down?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** watch officer · **Tests** Problem is real, A59, *a component command builds its own view of the reports*, and A60, *readers know what each status level means* · **Gate** Before launch · **Blocked by** nothing

**We believe** a component command building on Maven can show that a unit's reportable is down but not why, and learns why second-hand. SPACEFOR-NORTH, a component command, told us on 30 September 2026 that its products show only a colour for a unit's status, and that it learns why from CSpOC, second-hand reporting and status scraped from another command's page. Its staff agreed to send links to its page on Maven and to the page it scrapes. In a follow-up, its staff said they pull unit status from many places, including chat, three times a week to brief their commander, and its new operations cell, which has a small staff, said it updates its status page on Maven by hand from each status email. We also believe the component command's own team would add the published reports to its products once they reach Maven (see A59), and that watch officers read each status level as the unit that reported it meant it (see A60), though the command with tactical control sets the levels, and SPACEFOR-NORTH's staff asked what a white status is.

**To find out** alongside Epic 32's delivery, and before it launches, the product team reviews SPACEFOR-NORTH's pages from the links its staff send, and lists where each shows unit status and its reasons from. It asks SPACEFOR-NORTH's staff who builds their page on Maven and whether they could add the published reports to it, and whether the operations cell could build its status page on the published dataset instead of by hand. It lists every colour or level their pages show, and asks their watch officers which status level each stands for and what it means, to compare with the levels the reportables allow.

**We'll know** when the product team has the list of SPACEFOR-NORTH's sources for unit status and its reasons. If they are second-hand, the problem is confirmed, and the list is the baseline for 32.V3, the epic's *Outcome reached* case for the component commands. If SPACEFOR-NORTH's team says it can add the reports to its page, close A59 as confirmed. If their watch officers read each level as the reportables define it, close A60 as confirmed.

**If not** if SPACEFOR-NORTH already learns why from the published reports, drop 32.V3 from Epic 32. If their team cannot build a view of them, close A59 as disproved and ask the product owner what the component command needs, since *What subscribers build* in spec.md leaves the view to subscribers. If their watch officers read the levels differently, close A60 as disproved and add an epic to the roadmap to publish what each status level means, with its classification.

---

## Item 73 — Be told how to fix a locked draft field

**Epic** Epic 18 — Show me how to fix a wrong status change on a draft · **Kind** Probe · **For** unit reporter · **Covers** 18.1–18.5 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Context**
Recording a status change drafts a report (see Epic 7, *Hold a status change until it's confirmed*). A draft's reportable, status and time of incident are locked, and the fix for a wrong one is to dismiss the draft and record a new status change, which Epics 7 and 10, *Hold a status change until it's confirmed* and *Record a status change*, already offer. Nothing tells the reporter so. This slice builds the whole of Epic 18 as a probe. Whether reporters get stuck on a locked field is only our belief, and guidance built with low-code tools, which can be taken down again, answers it more cheaply than asking. It replaces Item 20, *Do reporters get stuck on a locked draft field?*

**We ship**
- When the reporter tries to change a draft's reportable, status or time of incident, the draft tells them to dismiss it and record a new status change, and offers both.
- Before dismissing from the guidance, the reporter is warned that the report fields already filled in won't carry over to the new status change.
- Closing the guidance leaves the draft unchanged. Editing only report fields shows no guidance.
- Each time the guidance is shown, the product records it with its unit and time, and whether the reporter then dismissed the draft.
- A user without unit permission for the unit is offered no guidance or change controls (see Epic 6, *Change only the units I have permission for*).
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Carrying report fields over to the new status change: nothing asks for it.

**Test cases**
Copied from Epic 18. The epic owns them, so a change is made there first.

**18.1 · Success**
- **Given** A draft for a status change of System 1 to NMC
- **When** The reporter tries to change its reportable, status or time of incident (one case each)
- **Then** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with Unit A and the time

**18.2 · In progress**
- **Given** The reporter has filled in some report fields on the draft
- **When** They choose to dismiss it from the guidance
- **Then** They are warned that the report fields won't carry over before the draft is dismissed

**18.3 · Reverted**
- **Given** The guidance is showing
- **When** The reporter closes it
- **Then** The draft is unchanged

**18.4 · Failure**
- **Given** The user has no unit permission for Unit A
- **When** They view one of Unit A's drafts
- **Then** No guidance or change controls are offered (see Epic 6, *Change only the units I have permission for*)

**18.5 · Empty**
- **Given** The reporter changes only report fields on the draft
- **When** They edit them
- **Then** No guidance is shown

**We believe** a reporter who finds a draft's reportable, status or time of incident locked doesn't know that the fix is to dismiss the draft and record a new status change.

**To find out** before it goes live, we count the product team's requests for help with a locked field over the sample period. Once it is live, over the sample period, we count the times the guidance was shown and followed by a dismissal, which case 18.1 asserts the product records, and the requests for help again.

**We'll know** when reporters try to change locked fields, and dismiss and re-record after the guidance. That confirms the problem, and the count of requests before it went live is the baseline for 18.V1, the epic's *Outcome reached* case.

**If not** if the guidance is rarely shown, and nobody asked for help before it went live, take it down and delete Epic 18.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, trying to change a draft's status shows the guidance, and dismissing from it warns about the report fields.
- The baseline is counted from the product team's records before it goes live.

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

## Item 78 — Get my report published after publishing fails

**Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Probe · **For** unit reporter · **Covers** 14.1, 14.2, 14.3, 14.6, 14.8, 14.9, 14.11 · **Blocked by** nothing · **Tests** A14, *a failed publish can be detected and retried*

**As a** unit reporter, **I want** the product to retry my report when publishing it fails, and to tell the product team if it keeps failing, **so that** my report still reaches every subscriber without my submitting it again.

**Context**
Submitting a report saves it in the private dataset and publishes it to the published dataset (see Epic 1, *Report once, reach every subscriber*). If publishing fails, nothing retries it and nobody is told: the activity dashboard shows a stop in publishing to a whole network, but not one failed report (see Epic 31, *Keep reports reaching my command's network*). This slice catches a failed publish in the block that publishes a report, retries it, notifies the product team, and records every attempt, and it starts Epic 14's delivery. The product team judged building it cheaper than asking whether it can be built, and it adds no field to the published dataset, so it can be taken down again. It replaces Item 24, *Can the product detect and retry a failed publish?* The product team's starting settings are a first retry 30 seconds after the failure, each wait doubling with some random variation, and the product team notified after 5 retries, about 15 minutes, when the product stops retrying. Publishing and the published dataset are on the same platform, so a fault that clears on its own, such as a backend error saving the report, should clear within a few retries, and retrying for ever would only hide a fault the product team needs to fix. The code keeps them as named settings. The product owner had no concerns with them, and S9LA's leadership is asked to confirm them (see *To find out*). Keeping a reportable's reports in submission order while one is retried is Item 79, *Keep my reports in submission order while one is retried*. One notification per fault is Item 80, *Get my report fixed sooner when one fault fails many*. Showing the reporter that a report is being retried is Item 81, *See that my report is being retried*.

**We ship**
- When publishing a report fails with a fault that can clear on its own, such as a timeout or the platform being unavailable, the product retries it on the reporter's behalf, waiting longer before each retry. The reporter does nothing.
- Each version is published once, by its identity, so a retry never adds a second copy of a version that was published before its attempt reported a failure.
- If retrying still fails after a set number of retries, the product team is notified in the product with the report, the failure and the steps to fix it in Warp Core's own tools. The product then stops retrying the report, and it waits in the private dataset until the product team publishes it.
- A fault that retrying cannot clear, such as a report the published dataset refuses, is not retried. The product team is notified at once, the same way.
- The report stays in the private dataset until it is published, and is never lost. Meanwhile subscribers keep seeing the unit's last published report.
- The private dataset records every attempt to publish a report: its version, the attempt number, the time and the error.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Holding a reportable's later reports behind one being retried: Item 79.
- One notification per fault, with reminders until its reports are published: Item 80.
- "Not published yet" on the report: Item 81.
- Whether the product team can fix a failed publish without code after handoff: Epic 14's case 14.V2, measured during the handover period.

**Test cases**
Copied from Epic 14. The epic owns them, so a change is made there first.

**14.1 · Success**
- **Given** Publishing Unit A's report fails once
- **When** The product retries
- **Then** The report appears in the published dataset exactly once. The reporter does nothing

**14.2 · Failure**
- **Given** Publishing Unit A's report keeps failing
- **When** Retrying does not succeed
- **Then** The product team is notified with the report, the failure and the steps to fix it. The report stays in the private dataset

**14.3 · In progress**
- **Given** Unit A's report is being retried
- **When** A subscriber reads the published dataset
- **Then** The report is not there yet, and Unit A's last published report is still shown

**14.6 · Empty**
- **Given** Every report has been published
- **When** No publish fails
- **Then** The product team gets no notification

**14.8 · In progress**
- **Given** Publishing Unit A's report has failed twice
- **When** The product retries a third time
- **Then** The private dataset holds a record of each of the three attempts, with the report's version, the attempt number, its time and its error

**14.9 · Failure**
- **Given** Publishing Unit A's report fails with a fault retrying cannot clear, such as a report the published dataset refuses
- **When** The product handles the failure
- **Then** It does not retry. The product team is notified at once with the report, the failure and the steps to fix it. The report stays in the private dataset

**14.11 · Failure**
- **Given** Publishing Unit A's report has failed the set number of retries, and the product team has been notified
- **When** The fault clears without anyone fixing it
- **Then** The product does not retry again. The report stays in the private dataset, unpublished, until the product team publishes it

**We believe** the product can catch a failed publish in Warp Core Secret, tell a fault that can clear on its own from one that can't, and retry it, as the product team expects it can on the copy of the product on NIPR.

**To find out** while building it, the product team makes publishing fail on the copy of the product on NIPR with placeholder data, once with a fault that clears and once with a report the published dataset refuses. Once it is promoted to Warp Core Secret, the product team makes publishing fail the same two ways for the test squad, and reads the record of attempts, which case 14.8 asserts the product keeps: whether each failure was caught, and whether the retried report was published exactly once. We don't wait for publishing to fail on its own, which may not happen for months. The product owner had no concerns with a report waiting about 15 minutes, as the starting settings allow, before the product team is told. While it is built, we ask S9LA's leadership in the leadership report to confirm that explicitly.

**We'll know** when both failures made in Warp Core Secret have a record of their attempts, the report whose fault clears was published exactly once, and the report the published dataset refuses was notified to the product team. Close A14 as confirmed, and change the settings if S9LA's leadership gives a different limit.

**If not** if Warp Core Secret doesn't let the product catch a failed publish, or tell the two kinds of fault apart, close A14 as disproved, take the retry down if it publishes a version twice, ask the platform owners at Palantir what the platform does give, and rewrite Epic 14 around it.

**Done when**
- An automated test for each of cases 14.1, 14.2, 14.3, 14.6, 14.8, 14.9 and 14.11, citing its ID, fails against a stub and passes against the product. Publishing to the published dataset is mocked, because it crosses the system boundary.
- In the running product on Warp Core Secret, a report on the test squad whose publish is made to fail is retried and published exactly once, and one the published dataset refuses notifies the product team.
- Epic 14's *Problem* no longer says the product team hasn't seen how publishing fails in Warp Core Secret.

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

## Item 79 — Keep my reports in submission order while one is retried

**Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Delivery · **For** unit reporter · **Covers** 14.4, 14.5 · **Blocked by** Item 78

**As a** unit reporter, **I want** my reports for a reportable published in the order I submitted them, even while an earlier one is being retried, **so that** subscribers see my latest report as the reportable's latest.

**Context**
Item 78, *Get my report published after publishing fails*, retries a report whose publish failed, and publishes it once the fault clears or the product team fixes it. On its own, a later report for the same reportable could be published first, and the earlier one would then replace it as the latest. This slice keeps each reportable's reports in submission order. Item 80, *Get my report fixed sooner when one fault fails many*, and Item 81, *See that my report is being retried*, build the rest of Epic 14.

**We ship**
- While a report is being retried, later reports for the same reportable wait behind it, and are published after it in the order they were submitted, so the last one submitted stays the latest.
- Once publishing resumes, because the product team has fixed the fault or it has cleared, every waiting report is published exactly once, in submission order.
- Each waiting report stays in the private dataset until it is published.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Retrying a failed report and notifying the product team: Item 78.
- Why a later report waits: it shows "Publishing", as Item 74, *See that my report was published*, shows any report not yet published, and nothing says why.

**Test cases**
Copied from Epic 14. The epic owns them, so a change is made there first.

**14.4 · In progress**
- **Given** An earlier report for System 1 is being retried
- **When** A later report for System 1 is submitted
- **Then** Both are published in the order they were submitted, and the later one stays the latest

**14.5 · Success**
- **Given** The product team has fixed a publishing fault
- **When** Publishing resumes
- **Then** Every waiting report appears in the published dataset exactly once, in submission order

**Done when**
- An automated test for each of cases 14.4 and 14.5, citing its ID, fails against a stub and passes against the product.
- In the running product, on the test squad, a later report submitted while an earlier one is retried is published after it, and stays the latest.

---

## Item 56 — Which operational units, and which of their statuses, does each command need?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** watch officer · **Tests** Problem is real · **Gate** Before launch · **Blocked by** nothing

**We believe** the commands that CFC's operational units are presented to or retained by depend on the status of the units that don't publish to the published dataset yet, starting with the component commands that Mission Delta 3's (MD3's) units are presented to. Their watch officers get it second-hand, by phone, chat, email or from other commands' pages, so each of those units is asked for its status by every command that needs it, and the status they get may be late or wrong. The product owner confirmed on 6 October 2026 that every operational unit must publish, and the talks with the component commands so far are promising.

**To find out** alongside Epic 32's delivery, and before each unit launches, we keep meeting the commands its units are presented to or retained by, starting with the component commands MD3's units are presented to, such as SPACEFOR-NORTH. We ask their watch officers which units they need status from, which of those units' statuses they need, how they get each one's status today, how often they call or message it, how up to date and how accurate that status is, whether it is enough to decide on, and whether they would read it from the published dataset in their own products.

**We'll know** when each command has named the units and statuses it needs, and says it would read them from the published dataset. The units, their statuses, and how often each is called or messaged, are the baseline for 32.V1, the epic's *Outcome reached* case, and the order in which Epic 32 adds units. How up to date and accurate their status is today, and whether it is enough to decide on, is the baseline for 32.V5.

**If not** if a command needs none of its units' status, we leave it out of 32.V1. If none of them does, we rescore Epic 32 and ask the product owner which units should still join the product.

---

## Item 80 — Get my report fixed sooner when one fault fails many

**Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Delivery · **For** unit reporter · **Covers** 14.10 · **Blocked by** Item 78

**As a** unit reporter, **I want** the product team told once about a fault that fails many reports, with every report listed, **so that** they fix the fault that holds my report instead of working through a notification per report.

**Context**
Item 78, *Get my report published after publishing fails*, notifies the product team about each report whose retries keep failing. A fault such as the platform being unavailable fails every report submitted while it lasts, so the product team would get one notification per report. This slice sends one per fault. Item 79, *Keep my reports in submission order while one is retried*, and Item 81, *See that my report is being retried*, build the rest of Epic 14.

**We ship**
- Reports failed by the same fault send the product team one notification in the product, listing every report, with the failure and the steps to fix it in Warp Core's own tools.
- Until the reports are published, the product team gets a reminder at a set interval, listing the reports still waiting, not a new notification per report.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Retrying, and the notification for a single failed report: Item 78.
- A stop in publishing to a whole network: the activity dashboard already shows it (see Epic 31, *Keep reports reaching my command's network*).

**Test cases**
Copied from Epic 14. The epic owns them, so a change is made there first.

**14.10 · Failure**
- **Given** One publishing fault fails the reports of Unit A and Unit B
- **When** Retrying still fails after the set number of retries
- **Then** The product team gets one notification listing both reports, then a reminder at the set interval until both are published, not a notification per report

**Done when**
- An automated test for case 14.10, citing its ID, fails against a stub and passes against the product.
- In the running product, two reports on the test squad failed by one staged fault give the product team one notification listing both.

---

## Item 97 — How do reporters feel about reporting through the product?

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Value · **For** unit reporter · **Tests** A67, *reporters keep using the product they report through* · **Gate** Anytime · **Blocked by** nothing

**We believe** reporters at the units that publish today find the product easy enough to keep reporting through it, rather than avoiding it and reporting by phone or email (see A67). If they avoid it, the published status falls out of date and stops being worth deciding on, however many units join.

**To find out** with Sagar, we ask reporters at the units that publish today how frustrating they find reporting through the product, and for a sentiment score, and ask them again once new units join, so the first answers are the baseline.

**We'll know** when we have the baseline, and reporters say they choose the product over phone or email. Close A67 as confirmed.

**If not** close A67 as disproved, list what frustrates reporters most, and add an epic to the roadmap for each frustration that makes them avoid the product.

---

## Item 66 — Find the fix for a reported problem from its notification

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.2, 26.3, 26.6, 26.9 · **Blocked by** nothing

**As a** unit reporter, **I want** each problem I report to reach the team that runs the product with a guide to fixing it, **so that** it is fixed after handoff without Rise8.

**Context**
The feedback tool records each problem a reporter sends and notifies the product team in the product (see Epic 24, *Tell the team that runs the product when something is wrong*). Nothing tells the product team how to fix a problem, or who fixes what they can't: today Rise8 knows. This slice writes the triage guide and its escalation list, and links the guide from each problem notification. It starts now, from the bug reports and incidents that have come in so far, and its entries point at the map from Item 65, *Find the Warp Core resource behind anything on a unit page*, as that is written. Most triage needs coding experience, so the guide is written for a reader who knows Palantir Foundry, the platform Warp Core runs on, which Item 88, *Does the team taking over know Palantir Foundry?*, checks before launch. Whether each owner the escalation list names agrees to fix their part is Item 43, *Does every part built with code have an owner after handoff?*, before launch. Recording each fix during the handover period is Item 68, *Get each problem fixed with Rise8 during the handover period*.

**We ship**
- A triage guide, kept in Warp Core Secret next to the product and written with Warp Core's own tools, so the product team can keep it up to date after handoff without code.
- An entry for each kind of problem in the bug reports and incidents that have come in so far, and each kind reporters send through the feedback tool after, giving its likely cause, where to look, naming the resource in the map, and the fix. Each entry is kept as a record with those parts, so a test can check that none is missing.
- Entries are written for a reader who knows Palantir Foundry, so they name Foundry's tools without teaching them. Where a fix needs code, the entry says so and names the owner of that part from the escalation list, and the problem stays open until they fix it.
- Entries for what must never be changed, each with its safe fix: a submitted version, which is fixed by a correction or an invalidation instead (see Epic 8, *Correct a report I got wrong*, and Epic 11, *Invalidate a report whose status change was wrong*), a field of the published dataset, which gains a new field instead (see *Published dataset* in the spec.md glossary, and A55, *a field added on SECRET reaches TOP SECRET*), and a reportable's classification, which changes only on an order (see Epic 33, *See 2 NWS's status now it is released to allies*).
- An escalation list in the guide, naming who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, including who creates the groups and permissions an update to it expects, and the owner of each part built with code. A problem that goes to them stays open until they fix it.
- An entry for a problem of a kind the guide has none for, naming who to pass it to, and saying to add an entry once it is fixed.
- Each problem notification from the feedback tool links to the guide.

**Out of scope**
- The map: Item 65.
- Whether the team taking over knows Foundry: Item 88, before launch.
- Agreement from each owner the escalation list names: Item 43, before launch.
- Steps for fixing a failed publish: Epic 14, *Get my report published even when publishing fails*, which puts them in its own notification.
- An entry for a missing reportable that uses the form from Epic 23, *Keep each unit's list of systems as data, not code*: Item 69.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

**26.2 · Failure**
- **Given** A reported problem is a permission the shared identity service refuses
- **When** The product team looks it up in the triage guide
- **Then** The guide names the identity service's owners to pass it to, and the problem stays open until they fix it

**26.3 · Failure**
- **Given** The quickest fix for a problem would change a submitted version or a field of the published dataset
- **When** The product team checks the triage guide
- **Then** The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field

**26.6 · Empty**
- **Given** A problem of a kind the triage guide has no entry for
- **When** The product team looks it up
- **Then** The guide names who to pass unknown problems to, and the team adds an entry once it is fixed

**26.9 · Failure**
- **Given** A reported problem whose fix needs code
- **When** The product team looks it up in the triage guide
- **Then** The guide says the fix needs code and names the owner of that part from the escalation list, and the problem stays open until they fix it

**Done when**
- An automated test for each case above, citing its ID, fails against a stub guide missing the entry and passes against the guide.
- Every resource an entry names has an entry in the map from Item 65.
- In the running product, a problem notification opens the guide, and a member of the product team who didn't fix an earlier problem finds its fix, or who to pass it to, from the guide alone.
- Item 43 is done before the guide is handed over, and the escalation list names only owners who agreed.

---

## Item 43 — Does every part built with code have an owner after handoff?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A36, *every part built with code has an owner after handoff* · **Gate** Before launch · **Blocked by** nothing

**We believe** every part of the product that the product team cannot change without code has an owner who will fix it after handoff. Who that is, is a decision for S9LA's leadership, set out in the options brief: the engineers S9LA contracts, Rise8 or another firm, maintaining it alongside their other projects, the platform developers who already build CSpOC's and NSDC's products, or a named owner for each part, such as the platform owners or the owners of the shared identity service.

**To find out** before handoff, we ask S9LA's leadership, with the options brief, who owns each part of the product built with code, and ask each owner it names to agree to fix their part. The parts include the live permission check of Epic 6, *Change only the units I have permission for*, including who creates the groups and permissions an update to the shared identity service expects, as Rise8 did in summer 2026 while several units could not report for a day or two, the failure notifications of Epic 30, *Get a failed submission fixed without reporting it*, the activity dashboards of Epic 31, *Keep reports reaching my command's network*, if they are built with code, and the end-to-end tests of Epic 34, *Get changes to the product without waiting on manual testing*.

**We'll know** when every part has an owner who agrees, Rise8 or another. Close A36 as confirmed, and if Rise8 keeps any part, correct the glossary's *Product team* entry to say which.

**If not** close A36 as disproved, and take each part with no owner back to S9LA's leadership, to rebuild with low-code tools or name another owner from the options brief. Either way, the escalation list from Item 66, *Find the fix for a reported problem from its notification*, names only owners who agreed.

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

**26.7 · Success**
- **Given** Unit A's page shows its reportables, its drafts and the feedback tool
- **When** The product team looks each of them up in the map
- **Then** Each has an entry naming the Warp Core resource behind it and what that resource does

**Done when**
- An automated test for 26.7, citing its ID, fails against a stub map missing an entry and passes against the map, for Unit A's page on the copy of the product on NIPR.
- In Secret production, the map sits next to the product, and a member of the product team who didn't build a part finds the resource behind it from the map alone.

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

## Item 67 — Give the team taking over the access it needs

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.8 · **Blocked by** Item 41, *Is the team taking over cleared for every reportable?*

**As a** unit reporter, **I want** the team taking over the product to hold every permission, marking and notification it needs before handoff, **so that** my problems don't wait on access once Rise8 has left.

**Context**
The product team is Rise8. Leadership is exploring handing the product to another team, which the product owner has not yet named. Warp Core markings hide a reportable from anyone without the marking for its classification (see Epic 9, *Show each reportable only to people cleared for it*). This slice gives each member of the team taking over edit rights on the product, the markings for its reportables, and the product's notifications. Item 41 blocks it, because a marking given to someone not cleared for it would expose a restricted reportable.

**We ship**
- Each member of the team taking over, as the product owner names them, gets edit rights on the product in Warp Core Secret, the markings for every reportable's classification they are cleared for, and the problem notifications from the feedback tool and the failed-submission notifications from Epic 30, *Get a failed submission fixed without reporting it*.
- Nobody gets a marking they are not cleared for. A reportable whose classification nobody on the team is cleared for is named to the product owner, and its owner is added to the escalation list from Item 66, *Find the fix for a reported problem from its notification*.
- Access is granted with Warp Core's and the shared identity service's own tools, so the team taking over can grant it to the people who join it later.

**Out of scope**
- Notifications of a failed publish: Epic 14, *Get my report published even when publishing fails*, once it is built.
- Running the end-to-end tests: Epic 34, *Get changes to the product without waiting on manual testing*, and A46, *the team taking over can run the end-to-end tests*.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

**26.8 · Success**
- **Given** The product owner has named Team B to take over the product, and Team B is cleared for every classification of Unit A's reportables
- **When** Before handoff, each member of Team B opens Unit A's page, and a reporter sends a problem and a submission fails
- **Then** Each member can edit the product, sees every reportable of Unit A, and receives the problem notification and the failed-submission notification

**Done when**
- An automated test for 26.8, citing its ID, fails against a stub that withholds one permission, marking or notification, and passes against the product, for a placeholder team on the copy of the product on NIPR.
- In Secret production, each named member of the team taking over opens a unit page, sees every reportable they are cleared for, and receives a test problem notification.

---

## Item 51 — Report a problem with the unit and page it's about

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Probe · **For** unit reporter · **Covers** 24.1, 24.3, 24.8, 24.9 · **Blocked by** nothing · **Tests** A40, *the product team needs the unit and page of each problem*

**As a** unit reporter, **I want** each problem I send through the feedback tool to say which unit and page I sent it from, **so that** the product team can find the cause without asking me.

**Context**
The feedback tool on every unit page is live (Item 50, *Report a problem from any unit page*, shipped it as a probe). Its "Report Issue" records the details the reporter types with the reporter and the time, and notifies the product team in the product. It doesn't record the unit or page, so the product team has to ask the reporter where the problem was. This slice adds them. It is also a probe of A40: whether the product team needs the unit and page is only our belief, and recording them costs about as little as asking, with two fields that can be taken off again. It replaces Item 54, *Does the product team need the unit and page of each problem?* Showing the reporter what became of a problem is Epic 39, *Know my problem is being worked on*, which Item 52, *See what became of each problem I reported*, builds.

**We ship**
- When a reporter sends a problem from a unit page, the product records the unit and the page it was sent from, alongside the description, the reporter and the time it records today. The reporter doesn't type the unit or page: the product takes them from where the form was opened.
- The product team is notified of each problem as it is today, and sees its unit and page with it.
- A problem with an empty description is refused, and the description is asked for. Nothing is recorded, and nothing is recorded either when the reporter closes the form without sending it. "Report Issue" already does both, so they need only their tests, unless a test finds something recorded.
- Sending a problem never changes the unit's data, and needs no unit permission (see Epic 6, *Change only the units I have permission for*). A reporter without permission for the unit can still send one.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- The reporter's list of their problems, marking a problem fixed and withdrawing one: Item 52, for Epic 39.
- Notifying the product team outside the product: only if Epic 24's 24.V4, *the product team sees in-app notifications in time*, finds the in-app notification too slow.

**Test cases**
Copied from Epic 24. The epic owns them, so a change is made there first.

**24.1 · Success**
- **Given** The reporter is on Unit A's page, and System 4 is missing
- **When** They report the problem "System 4 is missing"
- **Then** The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified

**24.3 · Failure**
- **Given** The reporter has left the description empty
- **When** They send the problem
- **Then** Sending is refused and the description is asked for. Nothing is recorded

**24.8 · In progress**
- **Given** The reporter has typed "System 4 is missing" into "Report Issue" on Unit A's page, and not sent it
- **When** They close the form
- **Then** Nothing is recorded, and the product team is not notified

**24.9 · Empty**
- **Given** No reporter has sent a problem
- **When** The product team opens its notifications
- **Then** No problem is waiting

**We believe** the product team cannot find the cause of many problems sent through the feedback tool without knowing which unit and page they came from, so it has to ask the reporter.

**To find out** before it goes live, the product team reads back the problems reported so far and counts those it had to ask the reporter about to find the unit or page. Once it is live, over the sample period, it counts the problems whose unit and page, which case 24.1 asserts the product records, it used to find the cause, and those it still had to ask about.

**We'll know** when the product team uses the unit and page, and asks reporters less. Close A40 as confirmed.

**If not** close A40 as disproved, cut the unit and page from Epic 24's output, and take them off the problem's record, which changes nothing in the published dataset.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a problem sent from a unit page shows its unit and page to the product team, and an empty one is refused.
- The problems the product team had to ask about are counted before it goes live.
- The feedback tool's glossary entry in spec.md no longer says it doesn't record the unit or page.

---

## Item 88 — Does the team taking over know Palantir Foundry?

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Feasibility · **For** unit reporter · **Tests** A64, *the team taking over knows Palantir Foundry* · **Gate** Before launch · **Blocked by** nothing

**We believe** that, at minimum, the team taking over the product has experience with Palantir Foundry, the platform Warp Core runs on. The product team judges that most triage needs coding experience, so the triage guide from Item 66, *Find the fix for a reported problem from its notification*, is written for a reader who knows Foundry, and passes fixes that need code to the escalation list.

**To find out** once the product owner names the team taking over, which they have not yet done, we ask each member what they have built or changed in Foundry, alongside the check of their clearances in Item 41, *Is the team taking over cleared for every reportable?*

**We'll know** when each member who will triage problems has built or changed resources in Foundry, such as datasets, pipelines, forms or pages. Close A64 as confirmed.

**If not** close A64 as disproved, add teaching Foundry to the handover period from Item 68, *Get each problem fixed with Rise8 during the handover period*, and rescore Epic 26.

---

## Item 52 — See what became of each problem I reported

**Epic** Epic 39 — Know my problem is being worked on · **Kind** Probe · **For** unit reporter · **Covers** 39.1–39.5 · **Blocked by** nothing · **Tests** A41, *reporters need to see what became of a problem*

**As a** unit reporter, **I want** to see whether each problem I reported is open, fixed or withdrawn, and to withdraw one that was my own mistake, **so that** I know when I can rely on that part of the product again without asking the product team.

**Context**
The feedback tool on every unit page records each problem sent through its "Report Issue" with the reporter and the time, and notifies the product team in the product (see Epic 24, *Tell the team that runs the product when something is wrong*). Once sent, the reporter can't see the problem again. What's new tells every user what was released and fixed. This slice gives each problem a state that the product team and the reporter change, and a list where the reporter sees their own problems. Recording the unit and page is Item 51, *Report a problem with the unit and page it's about*. This slice is also a probe of A41: whether reporters need to see what became of a problem is only our belief, and shipping the list and counting how often reporters open it answers that more cheaply than asking each of them, with a list that can be taken down again. It replaces Item 55, *Do reporters ask what became of a problem they reported?*

**We ship**
- Each problem has a state: open when it is sent, then fixed or withdrawn.
- The product team marks an open problem fixed.
- The reporter opens a list of the problems they reported, showing for each one when they reported it and its state. They see only their own problems, never another reporter's. Each time a reporter opens the list, the product records it with the reporter and the time.
- The reporter withdraws an open problem. It shows as withdrawn to them, and the product team no longer sees it as open.
- When the reporter has reported no problem, the list says they have reported none.
- None of this changes a unit's data or needs unit permission (see Epic 6, *Change only the units I have permission for*).
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Recording the unit and page of a problem: Item 51.
- Reopening a problem whose fix is undone: Item 68, *Get each problem fixed with Rise8 during the handover period*, for Epic 26, *Get the problems I report fixed after handoff*.
- Reopening a withdrawn problem, or a reply from the product team to the reporter: nothing asks for them.

**Test cases**
Copied from Epic 39. The epic owns them, so a change is made there first.

**39.1 · Success**
- **Given** The reporter's problem is open
- **When** The product team marks it fixed
- **Then** The reporter sees it as fixed

**39.2 · In progress**
- **Given** The reporter's problem is open
- **When** They open their problems
- **Then** It shows as open, with when they reported it, and the product records that they opened the list, and when

**39.3 · Reverted**
- **Given** The reporter's problem is open, and they find it was their own mistake
- **When** They withdraw it
- **Then** It shows as withdrawn, and the product team no longer sees it as open

**39.4 · Empty**
- **Given** The reporter has never reported a problem
- **When** They open their problems
- **Then** The page says they have reported none

**39.5 · Failure**
- **Given** Reporter B has reported a problem, and Reporter A has reported none
- **When** Reporter A opens their problems
- **Then** Reporter B's problem isn't shown, and the page says Reporter A has reported none

**We believe** a reporter who reported a problem through the feedback tool can't tell from What's new whether it was fixed, because it is written for every user rather than for them, and says nothing of a problem still open, so they ask the product team, or stop using the product for the part that broke.

**To find out** before it is built, we count from the product team's records the follow-up questions about problems already reported, and for each, whether What's new had already listed its fix. Once it is live, over the sample period, we count how many of the reporters who reported a problem open their list, which case 39.2 asserts the product records, and the follow-up questions again. The count before it is built is the baseline for 39.V1, Epic 39's *Outcome reached* case.

**We'll know** when reporters open their list after reporting a problem, and follow-up questions fall. Close A41 as confirmed.

**If not** close A41 as disproved, and ask the product owner whether Epic 39 should stay. If no reporter asked a follow-up before it is built, or only about fixes What's new had listed, What's new is enough: withdraw this item, and rewrite Item 68, *Get each problem fixed with Rise8 during the handover period*, which builds on the problem's state. If the list is live, take it down.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a reporter sees a problem move from open to fixed when the product team marks it, and can withdraw one.
- The follow-up questions before it was built are counted from the product team's records, with whether What's new had listed each fix.
- The feedback tool's glossary entry in spec.md no longer says the reporter cannot see what became of a problem.

---

## Item 68 — Get each problem fixed with Rise8 during the handover period

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.4, 26.5 · **Blocked by** Item 52, *See what became of each problem I reported*, Item 66, *Find the fix for a reported problem from its notification*

**As a** unit reporter, **I want** Rise8 and the team taking over to fix my problems together until that team can fix each kind alone, **so that** my problems keep getting fixed once Rise8 leaves.

**Context**
Item 52 gives each problem a state, open, fixed or withdrawn, that the product team changes and the reporter sees (see Epic 39, *Know my problem is being worked on*), but a fixed problem can't be reopened. Item 66 writes the triage guide. This slice records, for each fix, when it was made and whether the product team could have made it without Rise8, which 26.V1 to 26.V3, Epic 26's validation cases, count. It also reopens a problem whose fix is undone, and adds a guide entry for each kind of problem the guide lacked. The handover period ends when the team taking over has fixed each kind on its own (26.V3), and its length rests on A35, *the product team can learn to fix problems without Rise8*.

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

**26.4 · In progress**
- **Given** During the handover period, a reporter reports a problem
- **When** Rise8 and the product team fix it together
- **Then** The fix is recorded with when it was fixed and whether the product team could have made it alone, and the triage guide gains an entry if it had none

**26.5 · Reverted**
- **Given** The product team's fix breaks Unit A's page
- **When** They undo it from the change history in Warp Core
- **Then** Unit A's page is as it was before the fix, and the problem shows as open again

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a problem marked fixed shows when and whether the product team could have fixed it alone, and a problem whose fix is undone shows as open again to its reporter.

---

## Item 69 — Get a missing reportable added from the triage guide after handoff

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.1 · **Blocked by** Item 52, *See what became of each problem I reported*, Item 66, *Find the fix for a reported problem from its notification*

**As a** unit reporter, **I want** a reportable missing from my unit's page to be added by the team that runs the product, from the triage guide, **so that** I report it through the product after handoff without waiting for Rise8.

**Context**
A missing reportable is the example the feedback tool's problems use (see case 24.1, *a problem recorded with its unit and page*). Adding one takes code today. Keeping reportables as data, so the product team adds one with Warp Core's own data tools and no code change, is Epic 23, *Keep each unit's list of systems as data, not code*. Its delivery hasn't started; once it has, its delivery items go into this item's *Blocked by*. This slice adds the triage guide's entry for a missing reportable, which says how to add one in the data, and checks that the product team can follow it from the problem to the fix.

**We ship**
- The triage guide's entry for a missing reportable, or a missing status level of one, says to add it in the data with Warp Core's own data tools (see Epic 23), and who holds edit rights on it.
- The product team adds the reportable in the data and marks the problem fixed, and the reporter sees the problem fixed and can record a status change of the new reportable.
- The entry is written with Warp Core's own tools, like the rest of the guide.

**Out of scope**
- Keeping units and reportables as data: Epic 23. A form for people outside the product team: Epic 38, *Add my unit's reportables without the product team*.
- A reportable whose classification nobody on the product team is cleared for: Item 67, *Give the team taking over the access it needs*, names its owner instead.

**Test cases**
Copied from Epic 26. The epic owns them, so a change is made there first.

**26.1 · Success**
- **Given** After handoff, a reporter reports "System 4 is missing"
- **When** The product team follows the triage guide from the notification
- **Then** They add System 4 as data, with Warp Core's own data tools (see Epic 23, *Keep each unit's list of systems as data, not code*), and mark the problem fixed, without Rise8. The reporter sees it fixed

**Done when**
- An automated test for 26.1, citing its ID, fails against a stub guide with no entry for a missing reportable and passes against the product.
- In the running product, a member of the team taking over adds a missing reportable from the guide's entry, without Rise8, and its reporter sees the problem fixed.

---

## Item 74 — See that my report was published

**Epic** Epic 13 — Know my report was published · **Kind** Probe · **For** unit reporter · **Covers** 13.1, 13.3, 13.4, 13.5 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** to see that my report was published, **so that** I'm confident it reached the published dataset without calling anyone to check.

**Context**
A submitted report is saved in the private dataset and then published to the published dataset (see Epic 1, *Report once, reach every subscriber*). The reporter sees nothing of this. This slice shows each submitted report's publishing state, read back from the published dataset, and builds most of Epic 13 as a probe. The time a report was published is Item 82, *See the time my report was published*, because the product team judges reading it back much harder than the state, and the probe doesn't need it. Before it went live, we counted few reports in the published dataset submitted twice for the same reportable, status and time of incident, and reporters and watch officers said reporters seldom call to check that a report went through, so the state would save few calls or duplicate reports. Whether reporters take publishing on trust, and would be surer with the state, is only our belief, and a state that can be taken down again, and adds no field to the published dataset, answers it more cheaply than asking. It replaces Item 23, *Do reporters call to check a report went through?* Showing that a failed report is being retried is Item 81, *See that my report is being retried*, which waits for this slice and for Item 78, *Get my report published after publishing fails*.

**We ship**
- Each submitted report shows "Publishing" until it appears in the published dataset on SECRET, then "Published".
- A report that never reaches the published dataset keeps showing "Publishing", never "Published".
- The state covers the published dataset on SECRET only. Nothing comes back down the diode, so it cannot show that a report reached the TOP SECRET network.
- A unit with no submitted reports says so.
- It reads the published dataset and adds no field to it. It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- The time a report was published: Item 82.
- Retrying a failed report: Item 78, *Get my report published after publishing fails*. "Not published yet" on a report being retried: Item 81.

**Test cases**
Copied from Epic 13. The epic owns them, so a change is made there first.

**13.1 · Success**
- **Given** Unit A's report has been published
- **When** The reporter views it
- **Then** It shows "Published"

**13.3 · In progress**
- **Given** The reporter has submitted, and the report is not yet in the published dataset
- **When** The reporter views the report
- **Then** It shows "Publishing" until the dataset confirms it, then "Published"

**13.4 · Empty**
- **Given** Unit A has not submitted any reports
- **When** The reporter opens its reports
- **Then** The page says there are no submitted reports

**13.5 · Failure**
- **Given** Unit A's report was submitted, but never reached the published dataset
- **When** The reporter views it
- **Then** It shows "Publishing", never "Published"

**We believe** after submitting, reporters cannot tell whether a report reached the published dataset, so they take it on trust and can't be sure that subscribers see it.

**To find out** before it goes live, we ask reporters how sure they are that their reports reached the published dataset, and how they know. Once it is live, we ask the same reporters the same questions over the sample period.

**We'll know** when reporters say before it goes live that they aren't sure, or are sure only on trust. That confirms the problem, and their answers are the baseline for 13.V1, the epic's *Outcome reached* case.

**If not** if reporters say they are already sure, and can say how they know, take the state down and delete Epic 13.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a submitted report shows "Publishing", then "Published".
- The baseline is taken from reporters before it goes live.

---

## Item 81 — See that my report is being retried

**Epic** Epic 14 — Get my report published even when publishing fails · **Kind** Delivery · **For** unit reporter · **Covers** 14.7 · **Blocked by** Item 78, Item 74

**As a** unit reporter, **I want** to see that my report is not published yet and is being retried, **so that** I don't submit it again or send it another way.

**Context**
Item 74, *See that my report was published*, shows each submitted report as "Publishing" until it appears in the published dataset, then "Published". Item 78, *Get my report published after publishing fails*, retries a report whose publish failed, and records every attempt. Without this slice, a report being retried keeps showing "Publishing", and the reporter can't tell that it failed. Item 79, *Keep my reports in submission order while one is retried*, and Item 80, *Get my report fixed sooner when one fault fails many*, build the rest of Epic 14.

**We ship**
- While the product retries a report whose publish failed, the report shows "Not published yet" and that it is being retried, where Item 74 shows its publishing state.
- Once it is published, it shows "Published", as Item 74 does.
- It reads Item 78's record of attempts, and adds no field to the published dataset. It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Why the publish failed, or when the next retry is: nothing builds it. The product team gets the failure in its notification (Item 78).

**Test cases**
Copied from Epic 14. The epic owns them, so a change is made there first.

**14.7 · Failure**
- **Given** Publishing Unit A's report has failed, and the product is retrying it
- **When** The reporter views the report
- **Then** It shows "Not published yet" and that it is being retried

**Done when**
- An automated test for case 14.7, citing its ID, fails against a stub and passes against the product.
- In the running product, a report on the test squad whose publish is made to fail shows "Not published yet" and that it is being retried, then "Published" once it is published.

---

## Item 82 — See the time my report was published

**Epic** Epic 13 — Know my report was published · **Kind** Delivery · **For** unit reporter · **Covers** 13.6 · **Blocked by** Item 74

**As a** unit reporter, **I want** to see the time my report was published, **so that** I know when subscribers could first see it.

**Context**
Item 74, *See that my report was published*, shows each submitted report as "Publishing" until it appears in the published dataset on SECRET, then "Published". It doesn't show when, because the product team judges reading the publish time back from the published dataset much harder than reading the state. This slice adds the time, and finishes Epic 13. It waits for Item 74, because if reporters tell Item 74 they are already sure their reports were published, Epic 13 is deleted and this slice is withdrawn.

**We ship**
- Each published report shows the time it was published, beside "Published", where Item 74 shows its publishing state.
- The time is when the report appeared in the published dataset on SECRET, not its submission time. Nothing comes back down the diode, so it is not the time the report reached the TOP SECRET network.
- It reads the published dataset and adds no field to it. It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- The publishing state itself: Item 74. A report being retried: Item 81, *See that my report is being retried*.

**Test cases**
Copied from Epic 13. The epic owns them, so a change is made there first.

**13.6 · Success**
- **Given** Unit A's report has been published
- **When** The reporter views it
- **Then** It shows the time the report was published, beside "Published"

**Done when**
- An automated test for case 13.6, citing its ID, fails against a stub and passes against the product.
- In the running product, a published report on the test squad shows "Published" with the time it appeared in the published dataset.

---

## Item 85 — See my submitted reports' values under the right names

**Epic** Epic 5 — Look back at what was reported, and Epic 12 — See every version of a report · **Kind** Delivery · **For** unit reporter · **Covers** 5.7, 12.6 · **Blocked by** nothing

**As a** unit reporter, **I want** each value of a submitted report shown under the right name, the same in my unit's history and in the report's versions, **so that** at handover I read why a reportable is at its status, and who changed and submitted it, without working out which label means what.

**Context**
A unit's history lists every submitted report as its latest version (see Epic 5), and selecting one lists its versions (see Epic 12). In the history, the status reason shows under a label named *Status Changed Due To*, and the user who changed the status shows under *Status Reason*. Drafts show both correctly, and so does the published dataset, which names the user *status changed by*, so watch officers reading it in their own products see the right values. Only what the history shows is wrong: what was saved and published is unchanged. The two views also name the same values differently:

- **Status reason** · History today: Status Changed Due To · Versions today: Status Reason · Both after this slice: Status Reason
- **User who changed the status** · History today: Status Reason · Versions today: Updated By, on the status change · Both after this slice: Status Changed By
- **Latest version's submitter** · History today: Report Submitted By · Versions today: Created By · Both after this slice: Submitted By
- **Latest version's submission time** · History today: Current As Of · Versions today: Updated At · Both after this slice: Updated At
- **Status the report reported** · History today: Reported Status · Versions today: Reported Status · Both after this slice: Status

Every other label already matches: Classification, Name, Time of Incident, Mission Impact, Actions Taken, Threat Determination and Originally Submitted At. The status change shown with a report's versions keeps its own *Status*, so the report's status takes the same name. The two stay separate values, each shown with the report or the status change it belongs to, because a status change and a reported status change are not the same thing: recording a status change drafts a report but reports nothing, and only submitting the report publishes it to subscribers. Its *Updated At*, when it was last updated, keeps its name too, and its *Notes* and *Change Type* show only there. This slice fixes the swap, renames the labels, and adds cases 5.7 and 12.6, so the suite catches a swap or a mismatched name.

**We ship**
- In a unit's history, each submitted report shows its status reason under *Status Reason*, and the user who recorded its status change under *Status Changed By*, the same as the published dataset holds for them.
- In the history and in a report's versions, the report's status shows under *Status*, renamed from *Reported Status*.
- In the history, the latest version's submitter shows under *Submitted By*, renamed from *Report Submitted By*, and its submission time under *Updated At*, renamed from *Current As Of*.
- In a report's versions, each version's submitter shows under *Submitted By*, renamed from *Created By*.
- In the status change shown with a report's versions, the user who recorded it shows under *Status Changed By*, renamed from *Updated By*. Its own status keeps the label *Status*, shown with the status change, apart from the report's status, because recording a status change doesn't report it.
- Every report already submitted shows correctly once the fix ships, because the saved values were never swapped. No report, version or published field changes.
- Drafts and what is published are not changed.
- Built with Warp Core's low-code tools.

**Out of scope**
- Drafts and the published dataset: nothing, because they already show the status reason and status changed by correctly.

**Test cases**
Copied from Epic 5 and Epic 12. The epics own them, so a change is made there first.

**5.7 · Success**
- **Given** User 1 recorded a status change of System 1 of Unit A. User 2 submitted its report with a status reason, and User 3 later corrected it
- **When** The reporter opens Unit A's history
- **Then** The status reason shows under *Status Reason* and User 1 under *Status Changed By*, the same as in the published dataset. User 3 shows under *Submitted By*, the correction's submission time under *Updated At*, and User 2's under *Originally Submitted At*. The report's status shows under *Status*. No label reads *Status Changed Due To*, *Current As Of*, *Report Submitted By* or *Reported Status*

**12.6 · Success**
- **Given** User 2 submitted a report in Unit A's history, and User 3 later corrected it
- **When** The reporter selects it
- **Then** The correction shows User 3 under *Submitted By* and the first version shows User 2, each with its own submission time under *Updated At*. The report shows its status under *Status*, and the status change shows its own status, also under *Status*, and the user who recorded it under *Status Changed By*. No label reads *Created By*, *Updated By* or *Reported Status*

**Done when**
- An automated test citing case 5.7 and one citing case 12.6 each fail against today's views and pass once the fix ships. Cases 5.1 to 5.6 and 12.1 to 12.5 still pass.
- In Secret production, a reporter opens their unit's history and sees the status reason under *Status Reason* and the user who changed the status under *Status Changed By*, matching what a watch officer reads for the same report, and the history and a report's versions use the names in the list above. A report's versions show the report's *Status* with the report, apart from its status change's own *Status*.

---

## Item 77 — Get changes to reporting sooner, from one path through each workflow

**Epic** Epic 10 — Record a status change • Epic 7 — Hold a status change until it's confirmed • Epic 1 — Report once, reach every subscriber • Epic 8 — Correct a report I got wrong • Epic 28 — Report an incident's status changes together • Epic 6 — Change only the units I have permission for • Epic 9 — Show each reportable only to people cleared for it • Epic 30 — Get a failed submission fixed without reporting it · **Kind** Upkeep · **For** unit reporter · **Covers** no new case: every test case of Epics 10, 7, 1, 8, 28, 6, 9 and 30 still passes, unchanged · **Blocked by** nothing

**As a** unit reporter, **I want** recording a status change, submitting a report and correcting one each to run through one path in the product's code, whatever the reportable, however I submit and whatever I'm allowed to change and see, **so that** fixes and new features reach me sooner and a release doesn't stop me reporting.

**Context**
The code behind the three reporting workflows chooses a path by the kind of reportable, how the report is submitted (one draft, several drafts at once, or several status changes recorded and submitted in one go, see Epic 28), the user's unit permission (see Epic 6) and the classifications the user is allowed to see (see Epic 9). The product team counts 7 conditional branches that choose a path through them: 5 in recording a status change, 1 in submitting a report and 1 in correcting one. Each path has to be changed and tested on its own, so a change to a workflow is slow to make and can break a combination of reportable, submission and user that nobody tried. Both have happened: changes went back from testing to development because they worked for only some of the 7 paths, and while hardening the code the product team missed a path that only manual testing caught, so the change went through development, testing and release again. In 2026 a release of notifications to the Space Base Delta 2 Command Post stopped the reporters in its group from reporting for 7 days, because nobody knew it had broken submitting (see Item 76, *How often would a feature flag have kept a bad change from every reporter?*, in archive/done-items.md). The failure notifications of Epic 30 and the end-to-end tests of Epic 34, *Get changes to the product without waiting on manual testing*, now catch such a fault sooner. This item makes one less likely, by leaving one path in each workflow. It changes how the product is built, not what it does. Releasing a change to a few users first is left out, because the product team recommends against feature flags for now. After handoff, the code is kept by whoever owns it (see A36, *every part built with code has an owner after handoff*).

**We ship**
- One path in the code for each of the three workflows, recording a status change, submitting a report and correcting one, with one conditional branch that chooses a path in each: 3 in all, instead of 7.
- Every reportable, OPSCAP or SYSCAP, goes through the same path. Recording several status changes, submitting several drafts at once, and recording and submitting in one go use the same paths as recording and submitting one, not paths of their own.
- On each path, the unit permission check (see Epic 6) and the classification each status change takes from its reportable (see Epic 9) are applied once, the same way for every reportable and way of submitting. What is refused, the record of who made each change and when, and the notification of a failed submission (see Epic 30) are as today.
- No change to what any user sees, records, is refused or is notified of, and no field of the private or published dataset changes.
- It stays in the code where the three workflows are built today, and adds no other part built with code, so the team taking over has no more to keep.
- Each workflow in its own commit, which names the workflow and the epics whose test cases it re-ran.

**Out of scope**
- Any change to what the product does. A behaviour the product team finds it needs goes into its epic first, with a delivery item.
- Submitting several units' reports in one go: nothing, because every change to a unit's data is made on its unit page and scoped to that unit (see *Unit page* in the spec.md glossary). If the product team finds the code already allows it, it goes into Epic 28 first, with a delivery item.
- Managing a group's membership: the shared identity service's own tools. The product checks only unit permission, so a user who also manages a group's membership records and submits as any user with unit permission does.
- The other parts built with code, such as the activity dashboards of Epic 31, *Keep reports reaching my command's network*, and the parts built with Warp Core's low-code tools.
- Releasing each workflow's new path to a few users first: nothing, because the product team recommends against feature flags for now (see Item 76).

**Test cases**
None of its own. These cases guard each path, and pass unchanged before and after each workflow's commit, with the rest of their epics' cases.

**Recording a status change**
- 10.1, *recorded with its reportable's classification, and a draft made*
- 10.2, *refused with a time of incident in the future*
- 10.4, *only the statuses the reportable allows*
- 7.1, *a draft holds the change, and nothing is published*
- 28.1, *several reportables recorded at once, each with its own classification*
- 28.3, *several refused with a time of incident in the future*
- 28.8, *several recorded and submitted in one go*
- 28.10, *in one go refused with a time of incident in the future*

**Submitting a report**
- 1.1, *published once with its status change and report fields*
- 1.3, *blocked when a required report field is missing*
- 1.4, *only the draft submitted is published*
- 1.7, *published at FMC without an ETRO*
- 28.2, *several drafts submitted at once, each published on its own*
- 28.7, *several blocked when the status reason is empty*
- 28.9, *in one go blocked when the status reason is empty*
- 9.2, *hidden from a user not allowed to see its reportable's classification*
- 9.3, *report fields shown without the status change to a user allowed only the report's classification*
- 30.1, *the product team notified of a failed submission, however it is submitted*

**Correcting a report**
- 8.1, *a correction publishes a new version and keeps the earlier one*
- 8.2, *blocked when a required report field is cleared*
- 8.7, *the reportable, status and time of incident cannot be edited*

**Every path**
- 6.1, *each change allowed with unit permission, and recorded with the user and when*
- 6.3, *refused on a unit the user has no permission for*
- 6.4, *read-only for a user with no unit permission*
- 6.5, *refused while the identity service is unreachable*
- 6.6, *refused once unit permission is removed*
- 34.1, *the end-to-end tests pass for each covered workflow*

**Done when**
- The product team counts the conditional branches that choose a path through the three workflows the same way it counted the 7, and finds 1 in each, 3 in all.
- The full suite passes unchanged, and the end-to-end tests pass on the copy of the product on NIPR, before and after each workflow's commit, and again after promotion to Warp Core Secret.
- In Secret production, the product team records a status change, submits a report and corrects it on the test squad, submitting each way once, and each behaves as before.
- No problem from the feedback tool or failure notification traces back to the change.

---

# Roadmap epics

Every epic not yet delivered, in rank order, with the reasons behind each score, its validation cases and its test cases. An epic keeps its number for life, so the numbers below are not in sequence, and it moves to spec.md once it is delivered.

## Epic priority

Score = (Value × Confidence) ÷ Complexity, highest first. Value (1–5) is how far the epic moves the vision in spec.md, and for how many users. The vision's parts are in the product owner's order, so the highest one an epic moves caps its Value: *reach every unit* at 5, *up to date and accurate* at 4, *mission relevant* at 3 and *adaptable* at 2. An epic that moves none of them directly scores 1, however useful it is to someone. Confidence (50%, 80% or 100%) is how sure we are of the other two numbers, and stays at 50% while the problem is only our belief. Complexity (1–5) is how hard or risky the epic is to build.

Leadership is exploring handing the product to another team, which would change it only with Warp Core's low-code tools (see A29, *the team taking over uses only low-code tools*). It is likely but not decided, and the product owner expects it to be quarters away. Complexity therefore also counts anything an epic needs beyond those tools, because after a handoff nobody could maintain it. Who maintains the product in the long run, Rise8, another team or the commands themselves, is an open question for leadership, set out in the options brief, and the scores below are not yet judged against each option.

**Epic 33 — See 2 NWS's status now it is released to allies** · Score 3.00
- **Value 3.** The vision's *reach every unit* and *mission relevant*. Allied stakeholders read the published dataset, but of 10 SOPS and 2 NWS, whose reportables carry the NOFORN caveat, they see only the text of the reports each reporter released, without the reportable, its status level or the time of incident. An order now releases 2 NWS to allies, every status change included, so allies see each of its reportables' current status at once. It reaches only 2 NWS, because 10 SOPS stays with the NOFORN caveat, and 2 NWS's reports keep the classification each reporter gave them. Addresses A44, *reporters drop the NOFORN caveat on 2 NWS's reports*.
- **Confidence 100%.** Allied stakeholders could not see 10 SOPS's or 2 NWS's reportables or status changes, the order names only 2 NWS, the product owner says it covers every status change 2 NWS has recorded, Warp Core markings are known to hide and show them, and the product team has already released other units the same way, with the REL TO FVEY caveat, because they cannot be released with no caveat. 2 NWS confirmed in October 2026 that it is safe to release.
- **Complexity 1.** A change to the data alone, with no new feature and no change to the product's code or screens: a custom Action, one of Warp Core's low-code tools, re-classifies 2 NWS's and the test squad's reportables and their status changes, and the product team has already run it on Secret staging. Once Epic 23, *Keep each unit's list of systems as data, not code*, is delivered, a later order is made with Warp Core's own tools by the product team, without a custom Action, or through the form from Epic 38, *Add my unit's reportables without the product team*, by someone the product owner names.

**Epic 32 — Get the status of every operational unit presented to or retained by my command** · Score 1.33
- **Value 5.** The vision's *reach every unit*, then *up to date and accurate* and *mission relevant*. About 20 of CFC's roughly 40 operational units publish today, and the product owner said on 6 October 2026 that every operational unit presented to or retained by a command must. Each unit that joins reports once instead of to every command that asks, and its commands read its status, and why each reportable is down, from its own report instead of second-hand status that may be late or wrong. MD3's units, the electronic warfare units CFC is presenting to component commands, join first, and the component commands read the reports on Maven. A component command told us on 30 September 2026 that its products show only that a unit's system is down, and that it learns why second-hand, and its new operations cell updates its status page on Maven by hand from each status email. Addresses A42, *units can be onboarded without Rise8*, A58, *presented units report once their component command can read them*, A59, *a component command builds its own view of the reports*, A60, *readers know what each status level means*, A67, *reporters keep using the product they report through*, A68, *the remaining units can be added within quarters*, and A69, *a new unit can report with what the product does today*.
- **Confidence 80%.** The product owner confirmed on 6 October 2026 that every operational unit presented to or retained by a command must publish, and the component commands that MD3's units are presented to get those units' status second-hand today, which two staffs at one of them confirmed. How fast units can be added (see A68), and whether each can report with what the product does today (see A69), is still only our belief. Which units, and which of their statuses, each command needs is still being gathered by Item 56, *Which operational units, and which of their statuses, does each command need?*, and where the component commands learn why a unit is down today by Item 83, *Where does the component command learn why a unit is down?*
- **Complexity 3.** About 20 units, each with its own reportables, command, reporters' permissions and page. Adding each is a data change once Epic 23, *Keep each unit's list of systems as data, not code*, keeps units as data, and its page is generated from its data if Epic 23's probe shows it can be (see A65, *a unit's page can be generated from its data*), and otherwise the product team builds it, as every unit's page is built today. The first unit is added as units are added today, so the epic doesn't wait for either. Some units may need a kind of reportable the product doesn't offer (see A69), and nobody has timed adding a unit (see A68). Palantir says the way the product publishes makes sending its data to another instance of its platform simple, and it adds no field, and Maven and Warp Core Secret are both Palantir Foundry, so each report's classification controls who sees it on Maven as it does on Warp Core Secret (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).

**Epic 23 — Keep each unit's list of systems as data, not code** · Score 1.25
- **Value 5.** The vision's *reach every unit*, and *adaptable*. Keeping units and reportables as data is how the roughly 20 operational units that don't publish yet join without an engineer for each, through Epic 32, *Get the status of every operational unit presented to or retained by my command*, starting with Mission Delta 3's (MD3's) units, so they are its first real test. A unit's reportables also change less than once a quarter, usually as a batch when it moves to a new command's tactical control, and today each change needs an engineer, because what a unit reports is partly in code. As data, a change still goes out in a release, but needs no engineer, whoever maintains the product, Rise8 included (see the options brief). Addresses A29, *the team taking over uses only low-code tools*, A63, *every data change can be made with the platform's own tools*, and A65, *a unit's page can be generated from its data*.
- **Confidence 50%.** The product owner confirms the Value: every operational unit that doesn't publish yet must be added, each with its reportables and a page to report from, and Epic 32 adds them. But we don't know whether a unit's page can be generated from its data, or how hard it is (see A65), until Item 91, *Report from a page generated for my unit*, a probe, tries it. Nor do we know what a missing reportable costs (see Item 62, *What does a reportable missing from the product cost?*), and nobody has yet made every kind of change with Warp Core's data tools alone (see A63).
- **Complexity 2.** Units and reportables moved from code into data that Epics 9 and 10, *Show each reportable only to people cleared for it* and *Record a status change*, then read, edited with Warp Core's own data tools. It is more than configuration, because a unit reports from its own unit page, so a unit added as data needs a page generated from its data, which the product team isn't sure Warp Core's low-code tools can do (see A65). The form for people outside the product team, which could be very hard, is Epic 38, *Add my unit's reportables without the product team*. Restricted reportables need someone cleared for them (see A30, *the team taking over is cleared for every reportable*). It stays at 2, though nobody knows how hard the page is, because Item 91 is a clear stopping point: if the page can't be generated, we stop there, and the units already in the product keep their pages.

**Epic 27 — See the drafts I left waiting** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, for the drafts that wait only. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change, and nearly all the wait came before the change was recorded, which this epic doesn't touch (see A50, *the call comes first*, tested for Epic 20, *Get a draft from a system's own status*). The drafts that wait hours or days may still be reports a command needed sooner (see A53, *the late reports are the ones commands need*), and each leaves stakeholders an old status and a reason to ask the unit for their own copy (see A37, *stakeholders stop asking for their own copy*). Addresses A53.
- **Confidence 50%.** The product owner confirms old drafts sink under newer ones in a list that can be collapsed, and the product's data shows most drafts don't wait. How many do, and whether they wait because they are buried, is only our belief until Item 63, *See my stale drafts above the list*, a probe, shows them to reporters and counts what happens. Whether commands needed them sooner is 27.V3, once the probe has its list of late reports.
- **Complexity 1.** An oldest-first view of stale drafts and a count on the unit page, with no notifications, which Warp Core's low-code tools give without code and which can be taken down again. That makes it a cheap test of the problem.

**Epic 29 — Warn me before I classify a report lower than its reportable** · Score 1.00
- **Value 2.** The vision's *reach every unit*, a little. A subscriber allowed to see only a report's classification gets its text but not its status change. Only reports classified lower than their reportable, which we believe are rare mistakes.
- **Confidence 50%.** Nobody knows why a report would be classified lower on purpose. Item 64, *Be warned before I classify a report lower than its reportable*, a probe, ships the warning and counts those reports before and after it.
- **Complexity 1.** One comparison of two classifications on the draft, and a warning, within Warp Core's low-code tools, which can be taken down again.

**Epic 21 — Say why I invalidated a report** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, a little. A subscriber who sees a report marked invalid can't tell why, or which status is right. Only reporters who invalidate a report, which should be rare, and the calls from subscribers it saves them. Addresses A25, *invalidating needs no reason*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** Problem unconfirmed. Epic 11 is live, so Item 26, *Do subscribers call about invalidated reports?*, can count now. Whether watch officers can already tell why (see A25) waits until its delivery starts. It can't start with a probe, because the reason is a new field in the published dataset, which subscribers may build on.
- **Complexity 1.** One required field on the invalid version that Epic 11, *Invalidate a report whose status change was wrong*, already saves and publishes.

**Epic 18 — Show me how to fix a wrong status change on a draft** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, a little. A reporter who can't fix a wrong status change on a draft may submit it wrong, or wait for help while it stays unpublished. Only reporters who get a status change wrong before submitting, and mistakes still get fixed without it, only more slowly.
- **Confidence 50%.** Problem unconfirmed. Epic 7 is live, so Item 73, *Be told how to fix a locked draft field*, a probe, ships the guidance and counts requests for help before and after it.
- **Complexity 1.** Guidance and a warning on top of the dismiss and record actions that Epics 7 and 10, *Hold a status change until it's confirmed* and *Record a status change*, already give.

**Epic 14 — Get my report published even when publishing fails** · Score 0.80
- **Value 4.** The vision's *up to date and accurate*. Every report to every subscriber: a failed report means no subscriber sees the change, so every subscriber is left deciding on a status that is no longer true. Every report is pushed from the private dataset to the published one on SECRET, so it matters even though no command relies on the published reports on TOP SECRET today. The activity dashboard now shows a stop in publishing to a whole network (see Epic 31, *Keep reports reaching my command's network*, in spec.md), but not one failed report, and nothing retries it. Addresses A14, *a failed publish can be detected and retried*, and A33, *a failed publish can be fixed without code*.
- **Confidence 80%.** Publishing has failed, since data stopped reaching Warp Core Top Secret, and the product team judges it can catch a failed publish in the product and retry it, but nobody has seen how publishing fails in Warp Core Secret (see A14, which Item 78, *Get my report published after publishing fails*, a probe, answers by recording every attempt), or whether the product team can fix a fault without code (see A33).
- **Complexity 4.** The product team expects catching and retrying a failed publish to be simple, which lowers it from 5, but it still needs notifications with steps a non-engineer can follow, one notification per fault, and exactly-once publishing in submission order, on a platform whose failure behaviour we haven't seen.

**Epic 26 — Get the problems I report fixed after handoff** · Score 0.53
- **Value 2.** The vision's *adaptable*, which comes last, and the product owner expects handoff to be quarters away. Every reporter, on every problem, for as long as the product runs after handoff. Without it, Epic 24, *Tell the team that runs the product when something is wrong*, reports problems nobody can fix. Addresses A35, *the product team can learn to fix problems without Rise8*, A36, *every part built with code has an owner after handoff*, A29, *the team taking over uses only low-code tools*, A33, *a failed publish can be fixed without code*, and A64, *the team taking over knows Palantir Foundry*.
- **Confidence 80%.** Leadership is exploring the handoff, and a problem of this kind has already happened: in summer 2026 an update to the shared identity service stopped several units reporting for a day or two, until Rise8 created the groups and permissions it expected, which a team that doesn't write code could not have done (see A36). Whether the product team can learn to fix the rest without Rise8 is still only our belief (see A35), and the product team judges that most triage needs coding experience. The map and the triage guide pay off whoever maintains the product, Rise8 after months away included (see the options brief), so the number holds though the handoff isn't decided.
- **Complexity 3.** No feature code, and the triage guide starts from the bug reports and incidents that have come in so far, but most triage needs coding experience, so the guide is written for a reader who knows Foundry (see A64) and passes fixes that need code to the escalation list. Access and escalation need agreement from several owners, and the handover period's length rests on A35.

**Epic 24 — Tell the team that runs the product when something is wrong** · Score 0.50
- **Value 1.** The vision's *adaptable*, a little, which comes last. The feedback tool already lets reporters reach the product team, and they used it when submitting broke. It already records each problem with its reporter and time, so what is left, recording the unit and page, saves the product team a question. Most of the value is in problems reaching the product team at all: when submitting broke, they waited days to be seen (see A39, *the product team sees in-app notifications in time*), and after handoff, which is quarters away, reporters may not know who to reach (see A32, *reporters know how to reach the product team*). It is also how faults in recording a status change reach the product team, since recording is not monitored (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md). Showing the reporter what became of a problem is its own outcome, Epic 39, *Know my problem is being worked on*. Addresses A32, A39 and A40, *the product team needs the unit and page of each problem*.
- **Confidence 50%.** Whether the product team needs the unit and page is only our belief (see A40), and the problem after handoff is unconfirmed. Item 51, *Report a problem with the unit and page it's about*, records them as a probe and counts how often the product team uses them.
- **Complexity 1.** The form is built, and every signed-in reporter can send a problem through it, so what is left is two fields within Warp Core's low-code tools.

**Epic 39 — Know my problem is being worked on** · Score 0.50
- **Value 1.** None of the vision directly: it supports reporters, which the product owner has put behind reach, timing and accuracy. Every reporter who reports a problem, while it is open. A reporter who can't tell whether anyone is working on their problem may report the part that broke by phone or email, and those reports reach no subscriber. Epic 26, *Get the problems I report fixed after handoff*, also records each fix against the problem's state this epic adds. Addresses A41, *reporters need to see what became of a problem*.
- **Confidence 50%.** Whether reporters need it is only our belief (see A41), and What's new already lists what was fixed. Item 52, *See what became of each problem I reported*, ships the list as a probe, counts how often reporters open it, and counts the follow-up questions before and after.
- **Complexity 1.** A state on each problem and a list for its reporter, on the feedback tool that is already built, within Warp Core's low-code tools, and the list can be taken down again.

**Epic 20 — Get a draft from a system's own status** · Score 0.40
- **Value 4.** The vision's *up to date and accurate*. In the product's data from March to July 2026, nearly all the wait between an incident and its published report came before the reporter recorded the status change (see Item 44, *Why are reports submitted days to months after the incident?*). For a system that reports its own status, the draft would arrive the moment the change happens, with any report fields its data holds, whatever holds the reporter up. Only systems that report their own status, and it is worth most if their late changes are ones commands needed sooner (see A53, *the late reports are the ones commands need*). Readers want it too: on 30 September 2026 a component command receiving its first units asked for their reporting to be automated from the start, and a former commander called putting OPSCAP and SYSCAP reports together a waste of their time. In a follow-up, the component command's operations cell said a system it believes is working but isn't puts the mission at risk, and that a report days after the change is not acceptable (see A53). Addresses A12, *no system reports its own status*, A34, *systems can be connected without code*, A47, *a system's own data can fill in report fields*, A50, *the call comes first*, A51, *the time of incident is the real one*, A52, *late recording is local*, and A53.
- **Confidence 50%.** We don't know whether any system reports its own status (see A12), where that data is kept or who owns it, what it holds (see A47), or whether it can be connected without code (see A34), so we don't yet know where to start.
- **Complexity 5.** An integration for each system, on data and interfaces we haven't seen and whose owners we don't know, that the product team must keep working after handoff. We can't size it until we know where to start.

**Epic 13 — Know my report was published** · Score 0.33
- **Value 2.** The vision's *reach every unit*, a little. Every reporter after every submission, but before it went live few reporters called to check a report or submitted one twice, so it saves few calls or duplicate reports, and what it gives reporters is being sure, from the product, that subscribers see their report. It addresses no open assumption.
- **Confidence 50%.** Only our belief that reporters take publishing on trust and want to be sure, so Item 74, *See that my report was published*, a probe, ships the publishing state and asks reporters how sure they are before and after it.
- **Complexity 3.** Reading each report's publishing state back from the published dataset is simple, adds no field to it, and can be taken down again, but the product team judges reading back the time it was published much harder, so that is Item 82, *See the time my report was published*, built only once the probe confirms the problem. Showing a failed report being retried is left to Epic 14, *Get my report published even when publishing fails*, so this epic doesn't wait on A14, *a failed publish can be detected and retried*.

**Epic 19 — Link a status change to the change that caused it** · Score 0.33
- **Value 2.** The vision's *mission relevant*, a little. Only a subscriber who needs to see which reports share an incident, perhaps for later analyses. Subscribers haven't asked for it, and watch officers need each reportable's latest status, not the incident. Addresses A24, *a unit may have any number of reportables*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** We don't know who would use the link, or why (see Item 17, *Does any subscriber need to see which reports share an incident?*), or whether SYSCAP reportables belong to OPSCAP ones (see A24).
- **Complexity 3.** A link between status changes, published with each report, on a model of reportables that changes if A24 is false.

**Epic 37 — See which part of a system is broken** · Score 0.33
- **Value 2.** The vision's *mission relevant*, a little. Only reports of SYSCAP reportables, and one component command has asked for it. The status reason may already name the part. Addresses A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** One reader's request, and we don't know whether status reasons already name the part, or whether other readers need it as its own value (see Item 84, *Do the published reports say what is broken and when it will be back?*).
- **Complexity 3.** A list of parts for each SYSCAP reportable, kept only in Secret production because it may be sensitive, an optional report field chosen from it, and a new field in the published dataset, which subscribers may build on and which must reach TOP SECRET (see A55).

**Epic 38 — Add my unit's reportables without the product team** · Score 0.25
- **Value 2.** The vision's *adaptable*, which comes last. It takes the product team out of the gate on what units report, so the published dataset can grow without it, but the changes are rare, and it helps only if the product owner names people outside the product team to make them, which is leadership's choice between the options in the options brief. Addresses A62, *a safe form can be built with low-code tools*.
- **Confidence 50%.** Only our belief that anyone outside the product team would keep the data (see Item 86, *Who should keep units and their reportables up to date?*), and the product team's judgement that a form safe enough for them could be very hard (see A62).
- **Complexity 4.** A form with guards on kind, status levels and classification, limited to named people and their units, that must apply Warp Core markings correctly, which the product team expects to be very hard with low-code tools, and whose need rests on a decision leadership hasn't made. It waits on Epic 23, *Keep each unit's list of systems as data, not code*, for the data it writes.

**Epic 17 — See how long a draft has been waiting** · Score 0.25
- **Value 1.** None of the vision directly. It helps the reporter time the call to the command with tactical control, which goes by phone, not through the published dataset, so the dataset gets neither more up to date nor further-reaching. And if reporters record a status change only after that call, as we believe (see A50, *the call comes first*), no draft exists while they time it, so it helps nobody. Addresses A50.
- **Confidence 50%.** Problem unconfirmed. The reporting instruction sets a waiting period for some reportables, but reports are submitted long after it ends, so showing the time left in it would help nobody.
- **Complexity 2.** One elapsed time per draft from the product's clock, but keeping it up to date without a reload may need a custom widget beyond the low-code tools.

---

## Epic 33 — See 2 NWS's status now it is released to allies

**As a** watch officer at an allied stakeholder, **I want** 2 NWS's status changes shown to me in the published dataset, now an order releases it to allies, **so that** I read its status in my own products like every other subscriber.

**Problem**
Every reportable of 10 SOPS and 2 NWS was classified SECRET with the NOFORN caveat, so their status changes carried it too, and allied stakeholders reading the published dataset could not see them. Each report keeps the classification its reporter gave it, so where a reporter released it, an allied stakeholder could read the report's fields but not which reportable had changed, its status level or the time of incident (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md, whose case 9.3 shows a report classified lower than its reportable). An order now directs that 2 NWS be released to allies. 10 SOPS is not released, and stays the only unit with the NOFORN caveat. 2 NWS cannot be released with no caveat, so it is classified SECRET with the REL TO FVEY caveat, as the product team did before for other units whose status changes allies could not see. The order covers every status change 2 NWS has recorded, earlier ones included, but not their reports, which keep the classification each reporter gave them. Reporters cannot change a reportable's classification, so the product team has to.

**Output**
- The product team changes every reportable of 2 NWS from SECRET with the NOFORN caveat to SECRET with the REL TO FVEY caveat, which releases them to allied stakeholders. No other real unit's reportables change: 10 SOPS keeps the NOFORN caveat, and every other unit already has the REL TO FVEY caveat.
- The change is to the data alone, made with a custom Action, one of Warp Core's low-code tools, on Secret staging and then in Secret production. Nothing in the product's code or screens changes, so no workflow does.
- If the change goes wrong, the product team changes the same reportables back to SECRET with the NOFORN caveat, and their status changes take it with them.
- The product team changes the test squad's reportables the same way, so it matches 2 NWS, and a problem an allied stakeholder has with a unit's status can be replicated on it. Nothing else about the test squad changes, so it stays open only to the product team and allied stakeholders never see it.
- Every status change of those reportables takes the new classification, those recorded before the change included, since a status change has its reportable's classification (see Epic 10, *Record a status change*, in spec.md).
- Reports are untouched. Each keeps the classification its reporter gave it, and every version is unchanged, so an ally sees an earlier report's fields only if its reporter classified it with the REL TO FVEY caveat.
- Reporters set each new report's classification as before. An allied stakeholder sees a report's fields only when the report is classified SECRET with the REL TO FVEY caveat (see A44, *reporters drop the NOFORN caveat on 2 NWS's reports*).
- Each published report keeps its own classification and its status change's, so 2 NWS's reports that still carry the NOFORN caveat can be counted.

**User outcome**
The allied watch officer reads 2 NWS's status changes in their own products from the published dataset, instead of report text with no reportable, status level or time of incident.

**Impact**
Allied stakeholders act on the same reports as every other subscriber, so 2 NWS publishes once to them too.

**Validation signal**

**33.V1 · Outcome reached**
- **Given** Watch officers at the allied stakeholders who could not see 2 NWS's status changes, named by the product owner
- **When** Over the sample period after the change, we ask them how they got each of 2 NWS's status changes
- **Then** They read them in their own products from the published dataset
- **If not** Ask them what still stops them, and change the epic

**33.V2 · A44**
- **Given** 2 NWS's reports published since the change, from the product's data (see case 33.1)
- **When** Over the sample period, we count those whose report classification still carries the NOFORN caveat
- **Then** None does. Close A44 as confirmed
- **If not** Close A44 as disproved, and ask the product owner whether Epic 29, *Warn me before I classify a report lower than its reportable*, should also warn when a report is classified higher than its reportable

Tested by discovery items: none. Item 57, *Does the order release what the two units reported before it?*, is done: the order covers every status change, earlier ones included, and leaves reports as they are. It has no *Problem is real* item: allied stakeholders could not see 10 SOPS's or 2 NWS's reportables or status changes, and the order to release 2 NWS confirms the problem for it, so 33.V1 measures the outcome directly, without a baseline.

**Test cases**

**33.1 · Success**
- **Given** Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat
- **Then** A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's

**33.3 · Failure**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset
- **Then** They see System 1 and its status change, but not the report fields

**33.4 · In progress**
- **Given** A draft for Unit A's System 1 was recorded before the change
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat
- **Then** Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields

**33.5 · Empty**
- **Given** Unit A's System 2 has never had a status change
- **When** The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset
- **Then** There is no status change or report of System 2 for them to see

**33.6 · Success**
- **Given** Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat
- **Then** Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's current status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields

**33.7 · Success**
- **Given** The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The product team changes System 9 to SECRET with the REL TO FVEY caveat
- **Then** System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team

**33.8 · Success**
- **Given** Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B
- **When** The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat
- **Then** System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees neither System 3 nor its status changes

**33.9 · Reverted**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat, and has status changes from before and after the change
- **When** The product team changes System 1 back to SECRET with the NOFORN caveat
- **Then** System 1 and every one of its status changes carry the NOFORN caveat again, so a user from an allied stakeholder sees neither. Each report keeps its own classification and every version is unchanged

---

## Epic 32 — Get the status of every operational unit presented to or retained by my command

**As a** watch officer at a command that CFC's operational units are presented to or retained by, **I want** every one of those units to publish its status through the product, and its published reports to reach the platform where my command builds its products, **so that** I read their status, and why each reportable is down, in my command's products instead of relying on second-hand reporting.

**Problem**
About 20 of CFC's roughly 40 operational units publish their status through the product. The product owner told us on 6 October 2026 that the product must reach every operational unit that is presented to a command or retained by one. Until a unit publishes, the commands it is presented to or retained by get its status second-hand, from CSpOC, other commands' reporting, other people and other commands' pages, which may be out of date or disagree with what the unit reported, and each unit is asked for its status by every command that needs it. Status that is late or wrong is worse than none, because commands decide on it. Mission Delta 3's (MD3's) units, the electronic warfare units of CFC, are being presented to component commands and are the first to join. Today the product team adds each unit in the product's code, which won't keep pace with 20 units joining (see A68, *the remaining units can be added within quarters*). A unit joining may also need to report something the product doesn't offer yet (see A69, *a new unit can report with what the product does today*). Which units, and which of their statuses, each command needs is still being gathered.

The component commands build their products on Maven, the joint force's instance of the platform, where the combatant commands build theirs too. Their products show that a unit's reportable is down, but not why. SPACEFOR-NORTH, one of them, told us this on 30 September 2026, and said it would rather read the status from the source. Its staff pull unit status from many places, including chat, three times a week to brief their commander, and a new operations cell with a small staff updates its status page on Maven by hand from each status email. A reader who sees only a status level, or the colour their own products give it, may also not know what it means, since each command with tactical control sets its own status levels (see A60, *readers know what each status level means*). The published reports already hold why a reportable is at its status, what that means for the mission, what the unit is doing about it and the ETRO, with every earlier version. Maven already receives the published dataset, and Palantir says the way the product publishes makes sending the published reports there simple, but nobody has checked that they arrive, rather than only the published reportables with their current status. Where SPACEFOR-NORTH learns why a unit is down today is being gathered (see Item 83, *Where does the component command learn why a unit is down?*). MD3's units also want to know their component command can read what it needs before they report through the product (see A58, *presented units report once their component command can read them*).

**Output**
- Each operational unit that doesn't publish yet is added to the product with its reportables: first one unit, whose reporters try it out, then the rest in the order the commands need them, starting with MD3's units. The first unit is added as units are added today, so it doesn't wait. The rest are added as data (see Epic 23, *Keep each unit's list of systems as data, not code*), by the product team with Warp Core's own data tools, with no code change. Each still reaches reporters through a release.
- The same data records the command with tactical control of the unit, which the activity dashboard needs to roll its activity up to the command (see Epic 31, *Keep reports reaching my command's network*, in spec.md). It is classified, and is entered only in production.
- The unit's reporters report from its unit page. Epic 23 generates the page from the unit's data if it can (see A65, *a unit's page can be generated from its data*). If it can't, the product team builds the page, as every unit's page is built today, so the units don't wait on it. They get unit permission from the shared identity service, as every reporter does (see Epic 6, *Change only the units I have permission for*, in spec.md).
- A unit that stops reporting through the product is retired. It is no longer offered for new status changes, and its reports stay in its history and in the published dataset.
- Every published report reaches Maven, every version with its report fields and the latest version marked, beside the published reportables, with the same fields as in Warp Core Secret. No field is added, renamed or removed. Palantir says the way the product publishes makes this simple, so the product team checks that they arrive, and connects them only if they don't.
- Each report reaches Maven with its own classification and its status change's, and Maven shows a reportable, its status changes and each report only to users allowed to see them, as on Warp Core Secret (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- Going from a reportable's status to its report and earlier versions, in a command's own products, is theirs to build (see *What subscribers build* in spec.md, and A59, *a component command builds its own view of the reports*).

**User outcome**
The watch officer reads the status of every operational unit presented to or retained by their command in their command's products, and learns why a reportable is down and when it will be back from the unit's own report, instead of relying on second-hand reporting and other commands' pages.

**Impact**
Every command plans and tasks on each operational unit's own account of its status, the same one every other subscriber reads, and each unit reports once instead of to every command that asks. Because units are added as data, the published dataset can keep growing the same way, even where a unit's page must still be built.

**Validation signal**

**32.V1 · Outcome reached**
- **Given** The baseline from Item 56, *Which operational units, and which of their statuses, does each command need?*
- **When** After each unit launches, over the sample period, we check in the published dataset which of the units the commands named publish, and ask the same watch officers how they get those units' status
- **Then** Every named unit publishes, and the watch officers get its status from their products instead of second-hand
- **If not** Ask the watch officers and the units what still stops them, and change the epic

**32.V2 · A42**
- **Given** Units added after launch, and the members of the product team who added them
- **When** After each unit is added, we ask whoever added it whether they needed Rise8, and the unit's reporters whether they needed Rise8 to submit their first report
- **Then** Neither did. Close A42 as confirmed
- **If not** Close A42 as disproved, and add to the epic what they needed from Rise8, such as a guide for a new unit's reporters

**32.V3 · Outcome reached**
- **Given** The baseline from Item 83: where SPACEFOR-NORTH's products got unit status and its reasons before launch, from the pages its staff shared
- **When** After launch, over the sample period, we ask its watch officers where they learned why each MD3 unit's reportable was down, and check its products' sources again
- **Then** They learned it from the published reports, not from second-hand reporting or other commands' pages
- **If not** Ask them what the published reports leave out, and add an epic to the roadmap for it, or rescore Epic 37, *See which part of a system is broken*

**32.V4 · A58**
- **Given** The units added, named by the product owner, and their reports in the published dataset
- **When** Over the sample period after each unit launches, we count its reports in the published dataset, and ask its reporters whether they sent its status any other way
- **Then** Each unit reports its status through the product. Close A58 as confirmed
- **If not** Close A58 as disproved, ask the units what else their commands need before they switch, and rescore the epic

**32.V5 · Outcome reached**
- **Given** The baseline from Item 56: how up to date and how accurate the status each command got of each named unit was before the unit published, and whether it was enough to decide on, from the commands' watch officers
- **When** Over the sample period after each unit launches, we ask the same watch officers the same questions about its published status
- **Then** They find its published status at least as up to date and accurate as before, and enough to decide on
- **If not** Ask them what is late, wrong or missing, and add an epic to the roadmap for it, or rescore the one that covers it, such as Epic 14, *Get my report published even when publishing fails*, or Epic 20, *Get a draft from a system's own status*

Tested by discovery items in backlog.md: Item 56 (Problem is real), Item 83 (Problem is real, A59, A60), Item 94, *If a unit's data were ready tomorrow, how soon could its reporters try the product?* (A68), Item 95, *Which unit joins first, and what must it report?* (A69), and Item 97, *How do reporters feel about reporting through the product?* (A67, *reporters keep using the product they report through*). Item 96, *Try reporting my unit's status through the product*, a probe, also tests A69. A65 is tested for Epic 23 by a probe, Item 91, *Report from a page generated for my unit*.

**Test cases**

**32.1 · Success**
- **Given** Unit C is not in the product. Command 1 has tactical control of it, and it has System 5, which allows FMC and NMC
- **When** The product team adds Unit C with System 5 and Command 1, and a reporter with unit permission for Unit C records and submits a status change of System 5
- **Then** The report appears in the published dataset, and each network's activity dashboard shows Unit C's activity under Command 1

**32.2 · Failure**
- **Given** A user who is not on the product team
- **When** They try to add a unit in the data
- **Then** No change is offered, and a unit added anyway is refused

**32.3 · In progress**
- **Given** Unit C has been added, and a user has no unit permission for it yet
- **When** They open Unit C's page
- **Then** The page is read-only, and says they have no unit permission and how to request it from the identity service

**32.4 · Empty**
- **Given** Unit C has been added with no reportables
- **When** A reporter with unit permission for Unit C opens its page
- **Then** No reportables are listed, and no status change can be recorded

**32.5 · Reverted**
- **Given** Unit C has published reports, and it stops reporting through the product
- **When** The product team retires Unit C
- **Then** Unit C is no longer offered for new status changes. Its reports stay in its history and in the published dataset

**32.6 · Success**
- **Given** Unit A has published a report for System 1 at NMC with every required report field
- **When** A subscriber on Maven reads the published dataset
- **Then** They see System 1 at NMC, and the report with its status reason, mission impact, actions taken, ETRO and submission time, the same as on Warp Core Secret

**32.7 · Success**
- **Given** A report of Unit A has been corrected twice
- **When** A subscriber on Maven reads it
- **Then** All three versions are there in order, and the latest is marked as the one subscribers see

**32.8 · Success**
- **Given** One of Unit A's reports for System 1 has been invalidated
- **When** A subscriber on Maven reads the published dataset
- **Then** The report is there, marked invalid, and System 1's current status comes from its remaining valid reports

**32.9 · Failure**
- **Given** A user on Maven is not allowed to see System 3's classification, and System 3's reports have its classification
- **When** They read the published dataset on Maven
- **Then** System 3, its status changes and its reports are not shown

**32.10 · Failure**
- **Given** A report for System 3 is classified lower than System 3, and a user on Maven is allowed to see only the report's classification
- **When** They read the published dataset on Maven
- **Then** They see its report fields but not System 3 or its status change

**32.11 · In progress**
- **Given** Unit A has a draft for System 2 waiting
- **When** A subscriber on Maven reads the published dataset
- **Then** Nothing of the draft is there, and System 2's current status comes from its last published report

**32.12 · Empty**
- **Given** Unit B has never reported
- **When** A subscriber on Maven reads Unit B's reports
- **Then** They find none, and no error

---

## Epic 23 — Keep each unit's list of systems as data, not code

**As a** unit reporter, **I want** a reportable my unit gains, or a change to the status levels a reportable allows, to reach the product without waiting on an engineer, **so that** I report it through the product instead of by phone or email.

**Problem**
A unit's reportables change over time: it takes on a new system, retires one, or the command with tactical control of the unit changes the status levels a reportable allows. The product team has made every such change so far, so it knows they come less than once a quarter, usually as a batch when a unit moves to a new command's tactical control, because each command has its own levels. Each has taken it a few days to reach the product, because what a unit reports is set partly in the product's code, so every change needs an engineer and a release. Kept as data, a change still needs a release, but no engineer. A unit also reports from its own unit page, so a unit added only as data would have nowhere to report from until a page is built for it (see A65, *a unit's page can be generated from its data*). Until it is made, the reporter cannot report the new reportable through the product and reports it the old way, and subscribers reading the published dataset don't find it there. Whoever maintains the product, a change that needs code waits longest, and if the product is handed to a team that doesn't write code (see A29, *the team taking over uses only low-code tools*), it could wait until an engineer is found. A restricted reportable also needs someone cleared for its classification to add it (see A30, *the team taking over is cleared for every reportable*). The changes are rare, but we haven't confirmed with the product owner or users which of them must reach the product, or what a missing reportable costs in the meantime.

**Output**
- Units, their reportables, and each reportable's kind (OPSCAP or SYSCAP), status levels and classification are kept as data in Warp Core Secret, not in code. The real status levels are classified and are entered only in Secret production.
- The product team adds, changes and retires them with Warp Core's own data tools, with no code change. Each change still reaches reporters through a release. Only the product team holds edit rights on the data. A form through which people the product owner names outside the product team make the same changes is Epic 38, *Add my unit's reportables without the product team*.
- The data refuses a reportable without a kind, status levels or classification.
- A unit added as data gets a unit page generated from its data, so its reporters can report from the release that adds it, with no page built for it. Units already in the product keep their pages.
- A retired reportable is no longer offered for new status changes. Its reports stay in the history and the published dataset.

**User outcome**
The reporter reports a new reportable through the product from the release that adds it, instead of reporting it the old way until an engineer changes the code.

**Impact**
The product keeps matching the units it serves, whoever maintains it, so the published dataset stays the one place subscribers find unit status.

**Validation signal**

**23.V1 · Outcome reached**
- **Given** The baseline from Item 62, *What does a reportable missing from the product cost?*, and the reportables added as data
- **When** After launch, over the sample period, we ask reporters whether they reported any reportable outside the product because the product did not have it yet
- **Then** Fewer were than in the baseline, and none of the changes the product owner says must reach the product
- **If not** Ask the product team what slowed the change, and change the epic

**23.V2 · A29, *the team taking over uses only low-code tools***
- **Given** The team taking over, once the product owner names it, before handoff
- **When** They add a reportable to the test squad with Warp Core's own data tools and their own permissions
- **Then** They add it without code or help. Close A29 as confirmed
- **If not** Close A29 as disproved, and give them the permissions or tools they lack before handoff (see Epic 26, *Get the problems I report fixed after handoff*), or the form from Epic 38

**23.V3 · A63, *every data change can be made with the platform's own tools***
- **Given** The product team and the test squad, once units and reportables are data
- **When** They make one change of each kind on the test squad with Warp Core's own data tools: add a reportable, remove a status level, change a classification, and retire a reportable
- **Then** Every change is made without code. Close A63 as confirmed
- **If not** Close A63 as disproved, and move whatever still needs code into data under this epic's Output

Tested by a discovery item in backlog.md: Item 62 (Problem is real). A65 is tested by a probe, Item 91, *Report from a page generated for my unit*. A30, *the team taking over is cleared for every reportable*, is answered for Epic 26, *Get the problems I report fixed after handoff*, by Item 41, *Is the team taking over cleared for every reportable?*

**Test cases**

**23.1 · Success**
- **Given** Unit A gains System 4, which allows FMC and NMC
- **When** The product team adds System 4 to Unit A as SYSCAP, with its status levels and classification, in the data, releases the change, and the reporter then records a status change
- **Then** System 4 is offered, with only FMC and NMC, and no code was changed

**23.2 · Success**
- **Given** System 1 no longer allows PMC
- **When** The product team removes PMC from System 1 in the data
- **Then** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**23.3 · Failure**
- **Given** A reportable for Unit A without a kind, status levels or classification (one case each)
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.4 · Failure**
- **Given** A user who is not on the product team
- **When** They try to change Unit A's reportables in the data
- **Then** The change is refused, and Unit A's page is unchanged

**23.5 · In progress**
- **Given** The reporter has a draft for System 1 waiting
- **When** The product team adds System 4 to Unit A
- **Then** The draft is unchanged, and System 4 is offered for the next status change

**23.6 · Reverted**
- **Given** System 4 has published reports
- **When** The product team retires it
- **Then** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**23.7 · Empty**
- **Given** Unit B has no reportables
- **When** The product team opens Unit B in the data
- **Then** Unit B holds no reportables, and its page lists none

**23.8 · Success**
- **Given** Unit C is added in the data with System 5, which allows FMC and NMC, and the change is released
- **When** A reporter with unit permission for Unit C opens the product
- **Then** Unit C has a unit page, generated from its data, listing System 5, and they can record a status change of it

---

## Epic 27 — See the drafts I left waiting

**As a** unit reporter, **I want** the drafts I left waiting shown where I can't miss them, **so that** I submit or dismiss each one soon after I call the command, not days or months later.

**Problem**
Once the reporter has called the command with tactical control, the timing standard is met, and the draft in the product has no deadline of its own (see Epic 7, *Hold a status change until it's confirmed*). Drafts are listed newest first, which suits finding the one just recorded, in a list that can be collapsed. Each new draft pushes the older ones further down, so a draft left waiting sinks out of sight and the list keeps growing. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change, but some waited hours or days, and a report that waits may be one a command needed sooner (see A53, *the late reports are the ones commands need*). Meanwhile stakeholders who read the published dataset, such as HQ, see an old status and ask the unit for their own copy. We believe old drafts are buried rather than left on purpose, but haven't confirmed it with users.

**Output**
- The unit page shows the unit's stale drafts above its list of drafts, oldest first. The list itself stays newest first.
- While the list is collapsed, it still shows how many stale drafts the unit has.
- Only drafts the user may see are shown or counted (see Epic 9, *Show each reportable only to people cleared for it*).

**User outcome**
The reporter submits or dismisses each draft soon after the call, instead of letting old drafts pile up under newer ones.

**Impact**
The published dataset shows each unit's current status, so stakeholders other than the command with tactical control can rely on it instead of asking the unit.

**Validation signal**

**27.V1 · Outcome reached**
- **Given** The baseline from Item 63, *See my stale drafts above the list*: the reports submitted after their draft became stale, from the product's data before it went live
- **When** After launch, over the sample period, we count from the product's data the reports submitted after their draft became stale, and ask the reporter of each why it waited
- **Then** Fewer than in the baseline, and none waited because it was buried under newer drafts
- **If not** Ask reporters why stale drafts still wait, and change the epic

**27.V2 · Outcome reached**
- **Given** The baseline from Item 63: the stale drafts on the day it went live, from the product's data
- **When** At the end of the sample period, we count the stale drafts in the product's data
- **Then** Fewer drafts are stale than in the baseline
- **If not** Ask reporters why they leave stale drafts, and change the epic

**27.V3 · A53, *the late reports are the ones commands need***
- **Given** Watch officers at several commands, and the reports submitted after their draft became stale, from the product's data before and after it went live
- **When** Once 27.V1 has its counts, we ask the watch officers of the command with tactical control of each late report whether they needed it sooner to plan, task or brief
- **Then** Some were needed sooner. Close A53 as confirmed
- **If not** Close A53 as disproved, and rescore this epic and Epic 20, *Get a draft from a system's own status*, down, since the late reports they remove mattered little

Tested in backlog.md by Item 63, a probe that ships the output and takes the baselines (Problem is real). 27.V1 counts each late report rather than a share on time, because one late report may be the one a command needed (see A53).

**Test cases**

**27.1 · Success**
- **Given** Unit A has a stale draft for System 1 and a newer draft for System 2
- **When** The reporter opens Unit A's page
- **Then** The System 1 draft is shown above the list as stale, and the list still shows System 2 first

**27.2 · Success**
- **Given** Unit A has three stale drafts, and its list of drafts is collapsed
- **When** The reporter opens Unit A's page
- **Then** The collapsed list says three drafts are stale

**27.3 · In progress**
- **Given** A draft for System 1 has not yet waited long enough to be stale
- **When** The reporter opens Unit A's page
- **Then** It is shown only in the list, not as stale

**27.4 · Failure**
- **Given** Unit A has a stale draft for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When** They open Unit A's page
- **Then** The System 3 draft is neither shown nor counted

**27.5 · Success**
- **Given** Unit A has a stale draft for System 1
- **When** The reporter submits it
- **Then** The report is published, and the draft is no longer shown or counted as stale

**27.6 · Reverted**
- **Given** Unit A has a stale draft for System 1
- **When** The reporter dismisses it
- **Then** Nothing is published, and the draft is no longer shown or counted as stale

**27.7 · Empty**
- **Given** Unit A has drafts, none of them stale
- **When** The reporter opens Unit A's page
- **Then** Nothing is shown above the list, and the collapsed list shows no stale count

---

## Epic 29 — Warn me before I classify a report lower than its reportable

**As a** unit reporter, **I want** to be warned when I set a report's classification lower than its reportable's, **so that** I don't hide its status change from subscribers by mistake.

**Problem**
A report may be classified lower than its reportable (see Epic 9, *Show each reportable only to people cleared for it*). A subscriber allowed to see only the report's classification then sees the report text but not the published status change, so they read why something changed without knowing which reportable or its new status. Nobody has named a reason to do this on purpose, so we believe reporters do it by mistake, but haven't confirmed it with users.

**Output**
- When the reporter sets a report classification lower than its reportable's, the draft warns that subscribers allowed to see only that classification will see the report text but not the status change.
- The warning also shows when several drafts are submitted together with one classification (see Epic 28, *Report an incident's status changes together*), and names each draft whose reportable is classified higher.
- The reporter may still submit.
- Each published report keeps its own classification and its status change's, so the reports classified lower than their reportable can be counted.

**User outcome**
The reporter classifies a report lower than its reportable only when they mean to.

**Impact**
Subscribers get each report with its status change, instead of text about a reportable they cannot identify.

**Validation signal**

**29.V1 · Outcome reached**
- **Given** The baseline from Item 64, *Be warned before I classify a report lower than its reportable*: the published reports classified lower than their reportable, from the product's data before it went live
- **When** After launch, over the sample period, we count the published reports classified lower than their reportable, and ask the reporters of each whether they meant it
- **Then** Fewer than the baseline, and each one was meant
- **If not** Ask reporters why they submitted anyway, and ask the product owner whether Epic 9 should block it instead

Tested in backlog.md by Item 64, a probe that ships the output and takes the baseline (Problem is real).

**Test cases**

**29.1 · Success**
- **Given** A draft for System 3
- **When** The reporter sets a report classification lower than System 3's
- **Then** The draft warns that subscribers allowed to see only that classification will see the report text but not the status change

**29.2 · Success**
- **Given** A draft for System 3 shows the warning
- **When** The reporter submits anyway
- **Then** The report is published with its own classification, and its status change keeps System 3's

**29.3 · Failure**
- **Given** System 3's classification cannot be loaded
- **When** The reporter sets a report classification
- **Then** The draft says the classification could not be checked. It does not show the classification as safe

**29.4 · Empty**
- **Given** A draft for System 3
- **When** The reporter sets a report classification the same as or higher than System 3's
- **Then** No warning is shown

**29.5 · In progress**
- **Given** The reporter has selected drafts for System 1 and System 3, and System 3 is classified higher than System 1
- **When** They set one report classification at System 1's
- **Then** The warning names System 3's draft only

**29.6 · Reverted**
- **Given** A draft for System 3 shows the warning
- **When** The reporter raises the report classification to System 3's
- **Then** The warning goes away, and the draft keeps its other report fields

---

## Epic 21 — Say why I invalidated a report

**As a** unit reporter, **I want** to give a reason when I invalidate a report, **so that** subscribers know why without calling me.

**Problem**
An invalidated report shows only that it is invalid (see Epic 11, *Invalidate a report whose status change was wrong*). Subscribers cannot tell why, or whether a replacement is coming, and may call the unit to ask in the middle of the incident. We believe this, but haven't confirmed it with users (see A25, *invalidating needs no reason*).

**Output**
- Invalidating a report asks for a reason, and cannot be confirmed without one.
- The reason is saved in the invalid version and published with it (see Epic 1, *Report once, reach every subscriber*).

**User outcome**
The reporter explains an invalidation once, in the product, instead of answering calls about it.

**Impact**
Subscribers know at once whether to wait for a replacement report, and the reason stays on the record.

**Validation signal**

**21.V1 · Outcome reached**
- **Given** The baseline from Item 26, *Do subscribers call about invalidated reports?*
- **When** After launch, over the sample period, we count the same again
- **Then** Calls and messages about invalidated reports fall below the baseline
- **If not** Ask subscribers what the reason leaves out, and change the epic

Tested by a discovery item in backlog.md: Item 26 (Problem is real). A25, *invalidating needs no reason*, and A55, *a field added on SECRET reaches TOP SECRET*, wait until its delivery starts.

**Test cases**

**21.1 · Success**
- **Given** Unit A published System 1 at NMC, but it was System 2 that changed
- **When** The reporter invalidates the report with the reason "Reported against the wrong system" and confirms
- **Then** The invalid version is published with the reason

**21.2 · Failure**
- **Given** The reporter has chosen to invalidate a report and left the reason empty
- **When** They confirm
- **Then** Invalidation is blocked and the reason is asked for. Nothing is published

**21.3 · In progress**
- **Given** The reporter has typed a reason but not confirmed
- **When** A subscriber reads the published dataset
- **Then** The report still counts toward current status, and no reason is shown

**21.4 · Reverted**
- **Given** The reporter has typed a reason
- **When** They cancel
- **Then** Nothing is saved or published, and the report still counts toward current status

**21.5 · Empty**
- **Given** A report has never been invalidated
- **When** A subscriber reads it
- **Then** It has no invalidation reason

---

## Epic 18 — Show me how to fix a wrong status change on a draft

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Problem**
A draft's reportable, status and time of incident cannot be edited (see Epic 7, *Hold a status change until it's confirmed*). A reporter who tries to change one finds it locked, and may not know that the fix is to dismiss the draft and record a new status change. We believe this, but haven't confirmed it with users.

**Output**
- When the reporter tries to change a draft's reportable, status or time of incident, the draft tells them to dismiss it and record a new status change, and offers both.
- Before dismissing, it warns that the report fields already filled in won't carry over to the new status change.
- Each time the guidance is shown, the product records it with its unit and time, and whether the reporter then dismissed the draft.

**User outcome**
The reporter fixes a wrong status change on a draft themselves, first time, instead of asking someone how.

**Impact**
Wrong status changes are fixed before they are submitted, so fewer mistakes reach subscribers.

**Validation signal**

**18.V1 · Outcome reached**
- **Given** The baseline from Item 73, *Be told how to fix a locked draft field*: the product team's requests for help with a locked field before it went live
- **When** After launch, over the sample period, we count the times the guidance was followed by a dismissal, and the requests for help with a locked field
- **Then** Reporters dismiss and re-record after the guidance, and requests for help fall below the baseline
- **If not** Ask reporters what was unclear, and change the guidance

Tested in backlog.md by Item 73, a probe that ships the output and takes the baseline (Problem is real).

**Test cases**

**18.1 · Success**
- **Given** A draft for a status change of System 1 to NMC
- **When** The reporter tries to change its reportable, status or time of incident (one case each)
- **Then** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with Unit A and the time

**18.2 · In progress**
- **Given** The reporter has filled in some report fields on the draft
- **When** They choose to dismiss it from the guidance
- **Then** They are warned that the report fields won't carry over before the draft is dismissed

**18.3 · Reverted**
- **Given** The guidance is showing
- **When** The reporter closes it
- **Then** The draft is unchanged

**18.4 · Failure**
- **Given** The user has no unit permission for Unit A
- **When** They view one of Unit A's drafts
- **Then** No guidance or change controls are offered (see Epic 6, *Change only the units I have permission for*)

**18.5 · Empty**
- **Given** The reporter changes only report fields on the draft
- **When** They edit them
- **Then** No guidance is shown

---

## Epic 14 — Get my report published even when publishing fails

**As a** unit reporter, **I want** the product to retry publishing my report a few times if publishing fails, and to get it fixed if it keeps failing, **so that** my report still reaches every subscriber without my submitting it again.

**Problem**
A submitted report is saved in the private dataset and then published to the published dataset. If publishing fails, the reporter has no way to know it or fix it, so subscribers may never see the change. Publishing has failed: data stopped reaching Warp Core Top Secret, and the activity dashboard caught it (see Epic 31, *Keep reports reaching my command's network*, in spec.md). The dashboard shows a stop on a whole network, but not one report that failed, and nothing retries it. The product team expects to catch a failed publish in the product and retry it, but hasn't yet seen how publishing fails in Warp Core Secret (see A14, *a failed publish can be detected and retried*). After handoff, the product team fixing it will not write code (see A33, *a failed publish can be fixed without code*).

**Output**
- If a submitted report cannot be published because of a fault that can clear on its own, such as a timeout or the platform being unavailable, the product retries on the reporter's behalf, waiting longer before each retry. The report stays in the private dataset and is never lost.
- Each version is published once, by its identity, so a retry never adds a second copy of a version that was published before its attempt reported a failure.
- If retrying still fails after a set number of retries, or the fault is one retrying cannot clear, such as a report the published dataset refuses, the product team is notified with the report, the failure and the steps to fix it in Warp Core's own tools, so they can get the report to subscribers as soon as possible. The product then stops retrying the report, and it waits in the private dataset until the product team publishes it. A fault that retrying cannot clear is not retried.
- A fault that fails several reports sends the product team one notification listing them, and a reminder at a set interval until they are published, not one notification per report.
- The private dataset records every attempt to publish a report: its version, the attempt number, the time and the error, so the product team can see what failed and how often.
- Reports for the same reportable are published in the order they were submitted, so a retried report never replaces a later one.
- While a report is being retried, the reporter sees it as "Not published yet", and that it is being retried, where Epic 13, *Know my report was published*, shows its publishing state.

**User outcome**
The reporter submits once and returns to the incident, even when publishing fails. They don't re-submit or fall back to email, chat or phone.

**Impact**
A publishing fault doesn't stop a status change reaching subscribers, and it is fixed sooner.

**Validation signal**

**14.V1 · Outcome reached**
- **Given** The published dataset and reporters
- **When** After launch, over the sample period, we count the reports submitted twice for the same status change, and ask reporters whether they sent a report another way because publishing failed
- **Then** None was re-submitted or sent another way because publishing failed
- **If not** Ask reporters why, and change the epic

**14.V2 · A33**
- **Given** A publishing fault staged during the handover period
- **When** The product team fixes it from the notification's steps, with Warp Core's own tools
- **Then** They fix it without code or Rise8. Close A33 as confirmed
- **If not** Close A33 as disproved, and name who fixes publishing faults after handoff (see Epic 26, *Get the problems I report fixed after handoff*)

Tested in backlog.md by Item 78, *Get my report published after publishing fails*, a probe that ships the retry and records every attempt (A14). Item 25, *Does publishing fail often enough to handle?* (Problem is real), is done: publishing to Warp Core Top Secret has failed.

**Test cases**

**14.1 · Success**
- **Given** Publishing Unit A's report fails once
- **When** The product retries
- **Then** The report appears in the published dataset exactly once. The reporter does nothing

**14.2 · Failure**
- **Given** Publishing Unit A's report keeps failing
- **When** Retrying does not succeed
- **Then** The product team is notified with the report, the failure and the steps to fix it. The report stays in the private dataset

**14.3 · In progress**
- **Given** Unit A's report is being retried
- **When** A subscriber reads the published dataset
- **Then** The report is not there yet, and Unit A's last published report is still shown

**14.4 · In progress**
- **Given** An earlier report for System 1 is being retried
- **When** A later report for System 1 is submitted
- **Then** Both are published in the order they were submitted, and the later one stays the latest

**14.5 · Success**
- **Given** The product team has fixed a publishing fault
- **When** Publishing resumes
- **Then** Every waiting report appears in the published dataset exactly once, in submission order

**14.6 · Empty**
- **Given** Every report has been published
- **When** No publish fails
- **Then** The product team gets no notification

**14.7 · Failure**
- **Given** Publishing Unit A's report has failed, and the product is retrying it
- **When** The reporter views the report
- **Then** It shows "Not published yet" and that it is being retried

**14.8 · In progress**
- **Given** Publishing Unit A's report has failed twice
- **When** The product retries a third time
- **Then** The private dataset holds a record of each of the three attempts, with the report's version, the attempt number, its time and its error

**14.9 · Failure**
- **Given** Publishing Unit A's report fails with a fault retrying cannot clear, such as a report the published dataset refuses
- **When** The product handles the failure
- **Then** It does not retry. The product team is notified at once with the report, the failure and the steps to fix it. The report stays in the private dataset

**14.10 · Failure**
- **Given** One publishing fault fails the reports of Unit A and Unit B
- **When** Retrying still fails after the set number of retries
- **Then** The product team gets one notification listing both reports, then a reminder at the set interval until both are published, not a notification per report

**14.11 · Failure**
- **Given** Publishing Unit A's report has failed the set number of retries, and the product team has been notified
- **When** The fault clears without anyone fixing it
- **Then** The product does not retry again. The report stays in the private dataset, unpublished, until the product team publishes it

---

## Epic 26 — Get the problems I report fixed after handoff

**As a** unit reporter, **I want** the problems I report to be fixed by the team that runs the product after handoff, **so that** I keep reporting status through the product instead of going back to phone and email.

**Problem**
If leadership hands the product to another team, as it is exploring, a problem a reporter reports (see Epic 24, *Tell the team that runs the product when something is wrong*) reaches a product team that did not build the product and does not write code (see A29, *the team taking over uses only low-code tools*). If they don't know what the product is made of, how to find a problem's cause, what they must never change, or who fixes what they can't, the problem stays open. The reporter works around it by phone and email, and stops trusting the product. Some parts of the product may have nobody to fix them once Rise8 leaves (see A36, *every part built with code has an owner after handoff*). We believe this, but haven't confirmed it (see A35, *the product team can learn to fix problems without Rise8*).

**Output**
- A map of the product, kept in Warp Core Secret next to it. For everything a reporter sees on a unit page, it shows the Warp Core resource behind it and what that resource does.
- A triage guide, linked from every problem notification (see Epic 24). For each kind of problem reported so far, in bug reports and incidents, and each kind reporters send after, it gives the likely cause, where to look and the fix. It is written for a reader who knows Palantir Foundry, the platform Warp Core runs on (see A64, *the team taking over knows Palantir Foundry*). Most triage needs coding experience, so where a fix needs code, the guide says so and names who to pass it to. It also says what must never be changed: a submitted version, a field of the published dataset (see *Published dataset* in the spec.md glossary), or a reportable's classification without an order to change it (see Epic 33, *See 2 NWS's status now it is released to allies*).
- An escalation list naming who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, and whoever owns each part built with code.
- The product team's access, in place before handoff: edit rights on the product, markings for every reportable's classification (see A30, *the team taking over is cleared for every reportable*), and the problem, failed-submission and publishing-fault notifications (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md, and Epic 14, *Get my report published even when publishing fails*).
- A handover period in which Rise8 and the product team fix reported problems together, until the product team fixes each kind on its own. Each fix is recorded on its problem with when it was fixed and whether the product team could have made it alone, and a problem whose fix is undone shows as open again.

**User outcome**
The reporter's problems keep getting fixed after handoff, so they keep reporting status through the product instead of going back to phone and email.

**Impact**
The product outlives Rise8's part in it. Units keep publishing once, and commands keep one source of unit status.

**Validation signal**

**26.V1 · Problem is real**
- **Given** The problems reported during the handover period (see Epic 24)
- **When** We count those the product team could not fix without Rise8, and why (see case 26.4)
- **Then** Some needed Rise8
- **If not** Shorten the handover period, and rescore the epic

**26.V2 · Outcome reached**
- **Given** Each problem's reported and fixed times (see Epic 24 and case 26.4), and reporters' count of reports sent by phone or email because the product went wrong, before handoff
- **When** After handoff, over the sample period, we measure both again
- **Then** The time from reported to fixed stays within the target the product owner sets, and reports by phone or email do not rise
- **If not** Extend the handover period for the kinds of problem that miss the target

**26.V3 · A35**
- **Given** The fixes recorded during the handover period (see case 26.4)
- **When** At the end of the handover period, we check each kind of problem
- **Then** The product team fixed every kind on its own at least once. Close A35 as confirmed
- **If not** Close A35 as disproved, and extend the handover period or name an owner for the kinds they cannot fix

**26.V4 · A29**
- **Given** The product team, during the handover period
- **When** They make one change in each part of the product the map shows, alone, with Warp Core's low-code tools and their own permissions
- **Then** Every change is made without code or help. Close A29 as confirmed
- **If not** Close A29 as disproved, and add the missing permissions to their access or name an owner in the escalation list

**26.V5 · A33, *a failed publish can be fixed without code***
- **Given** A publishing fault staged during the handover period
- **When** The product team fixes it from the notification's steps, with Warp Core's own tools
- **Then** They fix it without code or Rise8. Close A33 as confirmed
- **If not** Close A33 as disproved, and name who fixes publishing faults in the escalation list

Tested by discovery items in backlog.md: Item 43, *Does every part built with code have an owner after handoff?* (A36), Item 41, *Is the team taking over cleared for every reportable?* (A30), Item 88, *Does the team taking over know Palantir Foundry?* (A64).

**Test cases**

**26.1 · Success**
- **Given** After handoff, a reporter reports "System 4 is missing"
- **When** The product team follows the triage guide from the notification
- **Then** They add System 4 as data, with Warp Core's own data tools (see Epic 23, *Keep each unit's list of systems as data, not code*), and mark the problem fixed, without Rise8. The reporter sees it fixed

**26.2 · Failure**
- **Given** A reported problem is a permission the shared identity service refuses
- **When** The product team looks it up in the triage guide
- **Then** The guide names the identity service's owners to pass it to, and the problem stays open until they fix it

**26.3 · Failure**
- **Given** The quickest fix for a problem would change a submitted version or a field of the published dataset
- **When** The product team checks the triage guide
- **Then** The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field

**26.4 · In progress**
- **Given** During the handover period, a reporter reports a problem
- **When** Rise8 and the product team fix it together
- **Then** The fix is recorded with when it was fixed and whether the product team could have made it alone, and the triage guide gains an entry if it had none

**26.5 · Reverted**
- **Given** The product team's fix breaks Unit A's page
- **When** They undo it from the change history in Warp Core
- **Then** Unit A's page is as it was before the fix, and the problem shows as open again

**26.6 · Empty**
- **Given** A problem of a kind the triage guide has no entry for
- **When** The product team looks it up
- **Then** The guide names who to pass unknown problems to, and the team adds an entry once it is fixed

**26.7 · Success**
- **Given** Unit A's page shows its reportables, its drafts and the feedback tool
- **When** The product team looks each of them up in the map
- **Then** Each has an entry naming the Warp Core resource behind it and what that resource does

**26.8 · Success**
- **Given** The product owner has named Team B to take over the product, and Team B is cleared for every classification of Unit A's reportables
- **When** Before handoff, each member of Team B opens Unit A's page, and a reporter sends a problem and a submission fails
- **Then** Each member can edit the product, sees every reportable of Unit A, and receives the problem notification and the failed-submission notification

**26.9 · Failure**
- **Given** A reported problem whose fix needs code
- **When** The product team looks it up in the triage guide
- **Then** The guide says the fix needs code and names the owner of that part from the escalation list, and the problem stays open until they fix it

---

## Epic 24 — Tell the team that runs the product when something is wrong

**As a** unit reporter, **I want** to tell the team that runs the product about a problem from the page where I found it, **so that** it reaches the people who can fix it without my finding out who to call.

**Problem**
When the product goes wrong, for example a reportable is missing or recording a status change fails, the reporter has to tell someone who can fix it. The feedback tool on every unit page already lets them tell the product team, and reporters have used it. But it doesn't record which unit or page they were on. It notifies the product team only in the product, where a problem can wait until someone looks: when submitting broke, the reporters' problems waited several days, because only one person with access to Warp Core Secret checked it, two days a week. More of the product team is getting access (see A39, *the product team sees in-app notifications in time*). It records each problem with its reporter and time, so the product team can ask the reporter where they were, and we believe it needs the unit and page so it doesn't have to (see A40, *the product team needs the unit and page of each problem*). After handoff, the people they knew at Rise8 are gone, and they may not know who the new product team is (see A32, *reporters know how to reach the product team*). They report status by phone or email instead, and the problem stays unfixed. We believe this, but haven't confirmed it with users.

**Output**
- Every unit page offers the feedback tool's "Report Issue". Every signed-in reporter can send a problem, whatever groups they hold in the shared identity service. The reporter describes the problem, and the product records it with the unit, the page, the reporter and the time, and notifies the product team.
- Reporting a problem never changes the unit's data, and needs no unit permission.

**User outcome**
The reporter reports a problem with the product from inside it, and keeps reporting status through it, instead of hunting for someone to call.

**Impact**
Problems reach the product team after handoff, instead of being lost or reaching people who have left. Getting them fixed is Epic 26, *Get the problems I report fixed after handoff*, and showing the reporter what became of each is Epic 39, *Know my problem is being worked on*.

**Validation signal**

**24.V1 · Problem is real**
- **Given** Rise8 and the program office, after handoff
- **When** Over the sample period, we count the calls and messages about the product that reach them instead of the product team
- **Then** Some do. The count is the baseline for 24.V2
- **If not** Delete the epic

**24.V2 · Outcome reached**
- **Given** The baseline from 24.V1
- **When** After launch, over the sample period, we count the problems reported through the product and the calls and messages that reach Rise8 or the program office, and ask reporters how many status reports went by phone or email because the product went wrong
- **Then** Problems arrive through the product, calls and messages fall below the baseline, and fewer reports go by phone or email
- **If not** Ask reporters why they didn't use the form, and change the epic

**24.V3 · A32**
- **Given** Reporters at each unit, after handoff
- **When** We ask who runs the product and how to reach them
- **Then** They name the product team and how to reach it. Close A32 as confirmed, and rescore the epic
- **If not** Close A32 as disproved, and rescore the epic

**24.V4 · A39, *the product team sees in-app notifications in time***
- **Given** The feedback tool's records, and the product team's own records of when it picked up each problem
- **When** Alongside the epic's delivery, over the sample period, we compare the two, and once the team taking over is named, ask them whether they will watch the product's notifications
- **Then** Every problem was picked up within the time the product owner accepts, and the team taking over will watch the notifications. Close A39 as confirmed
- **If not** Close A39 as disproved, and add a delivery item that also notifies the product team outside the product, in a way the platform owners offer

Tested in backlog.md by the probe Item 51, *Report a problem with the unit and page it's about* (A40). Every case above except 24.V4 needs the product handed over. Item 50, *Report a problem from any unit page*, the feedback tool reporters already use, was the epic's first slice, and Item 72, *Send a problem whatever groups I hold*, confirmed every signed-in reporter can send a problem (A54, *every reporter can send a problem*).

**Test cases**

**24.1 · Success**
- **Given** The reporter is on Unit A's page, and System 4 is missing
- **When** They report the problem "System 4 is missing"
- **Then** The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified

**24.3 · Failure**
- **Given** The reporter has left the description empty
- **When** They send the problem
- **Then** Sending is refused and the description is asked for. Nothing is recorded

**24.7 · Success**
- **Given** A signed-in reporter, whatever groups they hold in the shared identity service
- **When** They send the problem "System 4 is missing" from Unit A's page
- **Then** The problem is recorded and the product team is notified. No message says "The values for these parameters are invalid: Group"

**24.8 · In progress**
- **Given** The reporter has typed "System 4 is missing" into "Report Issue" on Unit A's page, and not sent it
- **When** They close the form
- **Then** Nothing is recorded, and the product team is not notified

**24.9 · Empty**
- **Given** No reporter has sent a problem
- **When** The product team opens its notifications
- **Then** No problem is waiting

---

## Epic 39 — Know my problem is being worked on

**As a** unit reporter, **I want** to see whether each problem I reported is open, fixed or withdrawn, **so that** I trust it is being worked on and keep reporting through the product while it is.

**Problem**
A reporter tells the product team about a problem through the feedback tool on every unit page (see Epic 24, *Tell the team that runs the product when something is wrong*). Once it is sent, they can't see it again. What's new tells every user what was released and fixed, but it is written for everyone rather than for them, and says nothing of a problem still open. So the reporter can't tell whether anyone is working on their problem, and we believe they ask the product team, or stop using the part of the product that broke and report its status by phone or email instead (see A41, *reporters need to see what became of a problem*). We believe this, but haven't confirmed it with users.

**Output**
- Each problem has a state: open when it is sent, fixed when the product team marks it so, or withdrawn when its reporter withdraws it. The product team no longer sees a withdrawn problem as open.
- The reporter sees each problem they reported, with when they reported it and its state. They see only their own. Each time a reporter opens their list of problems, the product records it with the reporter and the time.
- None of this changes a unit's data, or needs unit permission.

**User outcome**
The reporter checks their list instead of asking the product team, and keeps reporting through the part of the product that broke while their problem is open, instead of falling back on phone and email.

**Impact**
Reporters keep trusting the product when it goes wrong, so their reports keep reaching every subscriber from the published dataset. The problem's state is also what Epic 26, *Get the problems I report fixed after handoff*, records each fix against.

**Validation signal**

**39.V1 · Outcome reached**
- **Given** The follow-up questions about reported problems, counted from the product team's records before the list was built (see Item 52, *See what became of each problem I reported*)
- **When** After launch, over the sample period, we count the follow-up questions again, and ask the reporters who reported a problem whether they reported status by phone or email for the part that broke while it was open
- **Then** Follow-up questions fall below the baseline, and reporters kept reporting that part through the product
- **If not** Ask the product owner whether the epic should stay, and take the list down if not

Tested in backlog.md by the probe Item 52 (A41), which also takes 39.V1's baseline.

**Test cases**

**39.1 · Success**
- **Given** The reporter's problem is open
- **When** The product team marks it fixed
- **Then** The reporter sees it as fixed

**39.2 · In progress**
- **Given** The reporter's problem is open
- **When** They open their problems
- **Then** It shows as open, with when they reported it, and the product records that they opened the list, and when

**39.3 · Reverted**
- **Given** The reporter's problem is open, and they find it was their own mistake
- **When** They withdraw it
- **Then** It shows as withdrawn, and the product team no longer sees it as open

**39.4 · Empty**
- **Given** The reporter has never reported a problem
- **When** They open their problems
- **Then** The page says they have reported none

**39.5 · Failure**
- **Given** Reporter B has reported a problem, and Reporter A has reported none
- **When** Reporter A opens their problems
- **Then** Reporter B's problem isn't shown, and the page says Reporter A has reported none

---

## Epic 20 — Get a draft from a system's own status

**As a** unit reporter, **I want** a status change that a system reports about itself to arrive as a draft, **so that** I confirm it instead of typing it in.

**Problem**
A status change reaches the product only once a reporter notices it and types it in, with every report field, while working the incident. Some systems may already report their own status, but we don't know which, where that data is kept, who owns it, or whether the product could reach it. If they do, the reporter types a change the product could have received, and the change waits for them, or never reaches the published dataset. We don't know whether any system reports its own status (see A12, *no system reports its own status*), whether its data holds any report field (see A47, *a system's own data can fill in report fields*), or whether the product team can connect a system without code (see A34, *systems can be connected without code*).

**Output**
- For a system that reports its own status, the product receives each status change and records it, with its reportable, status and time of incident, which drafts a report (see Epic 7, *Hold a status change until it's confirmed*).
- Each report field that the system's own data holds is filled in on the draft, and the reporter may change it.
- The reporter fills in the other report fields and submits or dismisses the draft like any other. Nothing is published until the reporter submits.

**User outcome**
The reporter confirms the status changes and report fields that systems report, instead of typing them in.

**Impact**
A system's status changes reach the published dataset sooner, and fewer go unreported, so every subscriber sees a more up-to-date status.

**Validation signal**

**20.V1 · Outcome reached**
- **Given** The baseline its *Problem is real* item takes once its delivery starts: how late each system's own status changes reach the published dataset, or whether they reach it at all
- **When** After launch, over the sample period, we take the same measures for each connected system from its own data and the published dataset
- **Then** For every connected system, the time falls and fewer of its changes go unreported
- **If not** Ask its reporters what still holds its drafts back, and change the epic

Tested by a discovery item in backlog.md: Item 44, *Why are reports submitted days to months after the incident?* (A50, *the call comes first*, A51, *the time of incident is the real one*, A52, *late recording is local*). Its other questions wait until its delivery starts: whether its problem is real, where systems' own status is kept and who owns it, and A12, *no system reports its own status*, A47, *a system's own data can fill in report fields*, and A34, *systems can be connected without code*. A53, *the late reports are the ones commands need*, is measured by Epic 27, *See the drafts I left waiting* (27.V3).

**Test cases**

**20.1 · Success**
- **Given** System 1 of Unit A reports its own status, and goes from FMC to NMC
- **When** The product receives the change
- **Then** A draft for System 1 at NMC is made, with the time of incident System 1 reported. Nothing is published

**20.6 · Success**
- **Given** System 1's own data holds a description of its fault, which the product owner has matched to the status reason
- **When** The product receives a change from FMC to NMC, and the reporter opens its draft
- **Then** The status reason is filled in with the fault description, and the reporter may change it. Every other report field is empty

**20.2 · Failure**
- **Given** System 1 reports a status it does not allow
- **When** The product receives it
- **Then** No draft is made, and the product team is notified

**20.3 · In progress**
- **Given** A draft from System 1 is waiting
- **When** System 1 reports another change
- **Then** A second draft is made. Each is submitted or dismissed on its own

**20.4 · Reverted**
- **Given** A draft from System 1 is waiting, and the change was a false positive
- **When** The reporter dismisses it
- **Then** Nothing is published, and System 1's current status is unchanged

**20.5 · Empty**
- **Given** System 2 does not report its own status
- **When** Its status changes
- **Then** No draft is made. The reporter records the change by hand (see Epic 10, *Record a status change*)

---

## Epic 13 — Know my report was published

**As a** unit reporter, **I want** to see that my report was published and when, **so that** I'm confident it reached the published dataset without calling anyone to check.

**Problem**
After submitting, the reporter cannot tell whether the report made it into the published dataset. Few reporters call a command to check, and few submit the same report again (see Item 74, *See that my report was published*). We believe they take publishing on trust instead, so they can't be sure that subscribers see their report, but we haven't confirmed it with reporters.

**Output**
- Each submitted report shows its publishing state: "Publishing" until it appears in the published dataset, then "Published" with the publish time. Showing that a failed report is being retried is Epic 14, *Get my report published even when publishing fails*.
- The state covers the published dataset on SECRET only. Nothing comes back down the diode, so the report cannot show that it reached the TOP SECRET network.

**User outcome**
The reporter knows from the product, not on trust, that the report reached the published dataset, and follows up only when it stays unpublished.

**Impact**
Reporters can see that publishing once reached every subscriber, so they keep trusting the published dataset and have no reason to send the report another way to be sure.

**Validation signal**

**13.V1 · Outcome reached**
- **Given** The baseline from Item 74: how sure reporters said they were, before it went live, that their reports reached the published dataset, and how they knew
- **When** After launch, over the sample period, we ask the same reporters the same questions
- **Then** More reporters say they are sure, and name the publishing state as how they know
- **If not** Ask reporters what would make them sure, and change the epic, or ask the product owner whether it should stay

Tested in backlog.md by Item 74, a probe that ships the publishing state and takes the baseline (Problem is real). Item 82, *See the time my report was published*, adds the publish time once the probe has confirmed the problem.

**Test cases**

**13.1 · Success**
- **Given** Unit A's report has been published
- **When** The reporter views it
- **Then** It shows "Published"

**13.3 · In progress**
- **Given** The reporter has submitted, and the report is not yet in the published dataset
- **When** The reporter views the report
- **Then** It shows "Publishing" until the dataset confirms it, then "Published"

**13.4 · Empty**
- **Given** Unit A has not submitted any reports
- **When** The reporter opens its reports
- **Then** The page says there are no submitted reports

**13.5 · Failure**
- **Given** Unit A's report was submitted, but never reached the published dataset
- **When** The reporter views it
- **Then** It shows "Publishing", never "Published"

**13.6 · Success**
- **Given** Unit A's report has been published
- **When** The reporter views it
- **Then** It shows the time the report was published, beside "Published"

---

## Epic 19 — Link a status change to the change that caused it

**As a** unit reporter, **I want** to link a status change to the one that caused it, **so that** subscribers see one incident instead of unrelated reports.

**Problem**
One incident can change several reportables, for example when an OPSCAP reportable drops because a SYSCAP one did. Reporters record and submit those changes together (see Epic 28, *Report an incident's status changes together*), but each reaches subscribers as its own report, and the reporter explains the connection in each status reason or by phone. Subscribers haven't asked for reports to be grouped, and we don't know who would use the connection, or why. We believe some subscriber needs it, but haven't confirmed it (see A24, *a unit may have any number of reportables*).

**Output**
- When recording a status change, the reporter may choose another status change of the same unit as its cause. Only one whose report has been submitted can be chosen.
- Each report is still drafted, submitted and published on its own (see Epic 1, *Report once, reach every subscriber*), and the link is published with it.

**User outcome**
The reporter links related changes once, instead of explaining the connection in each report or by phone.

**Impact**
Subscribers see which degradations share a cause, and act on the incident rather than on each report.

**Validation signal**

**19.V1 · Outcome reached**
- **Given** The baseline from Item 17, *Does any subscriber need to see which reports share an incident?*
- **When** After launch, over the sample period, we count the status reasons that refer to another reportable's change, and ask reporters again
- **Then** Fewer status reasons explain a connection, and reporters no longer phone to explain one
- **If not** Ask reporters why, and change the epic

Tested by a discovery item in backlog.md: Item 17 (Problem is real). A24, *a unit may have any number of reportables*, and A55, *a field added on SECRET reaches TOP SECRET*, wait until its delivery starts.

**Test cases**

**19.1 · Success**
- **Given** Unit A has submitted a report of System 1 at NMC, and its OPSCAP reportable drops to PMC because of it
- **When** The reporter records the OPSCAP change with System 1's change as its cause, and submits its report
- **Then** The OPSCAP report is published with a link to System 1's status change

**19.2 · Failure**
- **Given** Unit A and Unit B both have submitted reports
- **When** The reporter chooses a cause for a status change of Unit A
- **Then** Only Unit A's status changes are offered

**19.3 · In progress**
- **Given** System 1's status change is still a draft
- **When** The reporter chooses a cause for the OPSCAP change
- **Then** System 1's change is not offered until its report is submitted

**19.4 · Reverted**
- **Given** The reporter has chosen System 1's change as the cause of the OPSCAP change, before submitting
- **When** They remove the cause
- **Then** The OPSCAP draft has no cause and keeps its report fields

**19.5 · Empty**
- **Given** Unit A has no submitted reports
- **When** The reporter records a status change
- **Then** No cause is offered, and the change is recorded without one

---

## Epic 37 — See which part of a system is broken

**As a** watch officer, **I want** each report of a SYSCAP reportable to say which of its parts is broken, as a value my command's products can show and count, **so that** I know what is broken without asking the unit.

**Problem**
A SYSCAP reportable's status says the whole system is degraded. Which part is broken is in the status reason only if the reporter types it, in their own words, so a command's products cannot show it beside the status, or count how often the same part fails, and the watch officer asks the unit or CSpOC. A component command asked on 30 September 2026 to see which part is broken. We don't know whether status reasons already name it, or whether other readers need it as its own value (see Item 84, *Do the published reports say what is broken and when it will be back?*, in backlog.md).

**Output**
- A SYSCAP reportable may have a list of its parts, kept in the product's configuration in Secret production with its status levels, and with the reportable's classification, because which part of a system is broken can be sensitive.
- A SYSCAP reportable's draft offers an optional report field, the broken parts, chosen only from its reportable's list. OPSCAP reportables don't offer it.
- It is filled in, submitted and corrected like any other report field (see Epic 1, *Report once, reach every subscriber*, and Epic 8, *Correct a report I got wrong*, in spec.md), and published with each version as a new field of the published reports (see A55, *a field added on SECRET reaches TOP SECRET*).
- A user sees a reportable's parts only if they are allowed to see its classification (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).

**User outcome**
The watch officer reads which part of a system is broken in their command's products, instead of asking the unit or CSpOC.

**Impact**
Commands judge how long a system will be down, and whether the same fault recurs, from what the unit reported.

**Validation signal**

**37.V1 · Outcome reached**
- **Given** The baseline from Item 84: the share of published status reasons of SYSCAP reportables below FMC that name a part, and how often watch officers asked a unit or CSpOC which part was broken, before launch
- **When** After launch, over the sample period, we count the reports of SYSCAP reportables below FMC whose broken parts are filled in, and ask the same watch officers again
- **Then** More reports name the broken part than in the baseline, and watch officers ask less often
- **If not** Ask reporters why they leave it empty, and ask the product owner whether it should be required

Tested by a discovery item in backlog.md: Item 84 (Problem is real). A55 waits until its delivery starts.

**Test cases**

**37.1 · Success**
- **Given** System 1 of Unit A is SYSCAP, with Part 1 and Part 2 on its list, and a draft sets it to NMC
- **When** The reporter chooses Part 1 and submits
- **Then** The report is published with Part 1 as its broken part

**37.2 · Failure**
- **Given** A draft for System 1
- **When** The reporter tries to choose a part that is not on System 1's list
- **Then** It is not offered, and a value sent anyway is refused

**37.3 · Empty**
- **Given** System 2 is SYSCAP and has no list of parts
- **When** The reporter opens its draft
- **Then** No broken part is offered, and the report can be submitted without one

**37.4 · Success**
- **Given** A draft for Unit A's OPSCAP reportable
- **When** The reporter opens it
- **Then** No broken part is offered

**37.5 · In progress**
- **Given** The reporter has chosen Part 1 on a draft for System 1 but not submitted
- **When** A subscriber reads the published dataset
- **Then** Nothing of the draft is there

**37.6 · Reverted**
- **Given** A published report for System 1 names Part 1, and Part 1 was not broken
- **When** The reporter corrects the report and clears its broken parts
- **Then** A new version is published with no broken part, and the earlier version is kept

**37.7 · Failure**
- **Given** A user is not allowed to see System 3's classification
- **When** They read the published dataset
- **Then** System 3's parts are not shown

---

## Epic 38 — Add my unit's reportables without the product team

**As a** unit reporter, **I want** someone the product owner names at my command or unit to add a reportable my unit gains, or change the status levels it allows, through a form in the product, **so that** it is in the product as soon as it is real without waiting on the product team.

**Problem**
Once units and reportables are kept as data (see Epic 23, *Keep each unit's list of systems as data, not code*), the product team changes them with Warp Core's own data tools. People outside the product team can't be given those tools: they assume someone who knows the product's data, they let a mistake through, such as a reportable with no classification or the wrong one, which could show it to someone not cleared for it (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md), and they give edit rights on all the product's data to anyone who makes one change. So every change still waits on the product team, and the published dataset grows only as fast as it does. We believe the product owner will name people outside the product team, at the commands or the units, to keep units and reportables up to date, but haven't confirmed it (see Item 86, *Who should keep units and their reportables up to date?*), and a form safe enough for them may be very hard to build with low-code tools (see A62, *a safe form can be built with low-code tools*).

**Output**
- A form in the product through which a person the product owner names adds a reportable to a unit with its kind, status levels and classification, changes the status levels a reportable allows, and retires a reportable, with no code change, though each change still reaches reporters through a release. It writes the data from Epic 23, and the rest of the product reads it as before.
- The form refuses a reportable without a kind, status levels or classification and names the missing value. It offers only the classifications the person holds the markings for, and refuses any other.
- Only the product team and the people the product owner names may use the form, and a named person may change only the units they are named for. Anyone else is refused, and so is a change to any other unit.
- The form records who made each change and when, so the product team can see which changes were made without it.
- Built with Warp Core's low-code tools.

**User outcome**
The reporter reports a new reportable through the product from the day their command or unit adds it, instead of waiting for the product team to add it.

**Impact**
The published dataset keeps matching the units it serves without the product team as the gate, so it can grow to as many units as commands need, whoever maintains the product.

**Validation signal**

**38.V1 · Outcome reached**
- **Given** The people the product owner named, and the form's record of who made each change and when
- **When** After launch, over the sample period, we count the changes made through the form by people outside the product team and those the product team still made for their units, and ask the named people what stopped them making any they didn't
- **Then** The named people made the changes to their units, and the product team made none for those units
- **If not** Ask the product owner whether anyone outside the product team should keep the data, and if not, delete the epic

Tested by a discovery item in backlog.md: Item 86 (Problem is real). A62, *a safe form can be built with low-code tools*, is tested when the epic's delivery starts.

**Test cases**

**38.1 · Success**
- **Given** The product owner has named Person 1 for Unit A, and Unit A gains System 4, which allows FMC and NMC
- **When** Person 1 adds System 4 to Unit A as SYSCAP, with its status levels and classification, through the form, and the reporter then records a status change
- **Then** System 4 is offered, with only FMC and NMC, and the form records that Person 1 added it and when

**38.2 · Success**
- **Given** Person 1 is named for Unit A, and System 1 no longer allows PMC
- **When** Person 1 removes PMC from System 1 through the form
- **Then** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**38.3 · Failure**
- **Given** Person 1 enters a reportable without a kind, status levels or classification (one case each)
- **When** They save it
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**38.4 · Failure**
- **Given** A user who is neither on the product team nor named by the product owner
- **When** They open the form
- **Then** No change is offered, and a change sent anyway is refused

**38.5 · Failure**
- **Given** Person 1 is named for Unit A only
- **When** They try to change Unit B's reportables through the form
- **Then** Unit B is not offered, and a change sent anyway is refused

**38.6 · Failure**
- **Given** Person 1 does not hold the marking for a classification
- **When** They add a reportable
- **Then** That classification is not offered, and a change sent with it anyway is refused

**38.7 · In progress**
- **Given** The reporter has a draft for System 1 waiting
- **When** Person 1 adds System 4 to Unit A through the form
- **Then** The draft is unchanged, and System 4 is offered for the next status change

**38.8 · Reverted**
- **Given** System 4 has published reports
- **When** Person 1 retires it through the form
- **Then** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**38.9 · Empty**
- **Given** Unit B has no reportables, and Person 2 is named for Unit B
- **When** Person 2 opens Unit B in the form
- **Then** The form says Unit B has no reportables, and offers to add one

---

## Epic 17 — See how long a draft has been waiting

**As a** unit reporter, **I want** each draft to show how long it has been since the time of incident, **so that** I can judge how much longer I can wait to confirm a change before I risk missing the timing standard.

**Problem**
While a draft waits (see Epic 7, *Hold a status change until it's confirmed*), the reporter has to work out for themselves how long it has been since the incident. During a busy incident they can lose track, and call the command with tactical control too early or too late for the timing standard, which at its strictest is about 5 minutes. We believe this, but haven't confirmed it with users. It also rests on the draft existing before the call: if reporters record a status change only after calling the command (see A50, *the call comes first*), there is no draft to show the time on.

**Output**
- Each draft shows the time elapsed since its time of incident, and keeps it up to date while the reporter is on the page.

**User outcome**
The reporter calls the command with each confirmed change in time, without working out the elapsed time in their head.

**Impact**
More status changes reach the command with tactical control within the timing standard.

**Validation signal**

**17.V1 · Outcome reached**
- **Given** Each reportable's timing standard, from the product owner, and the share of calls to the command that missed it over the sample period before launch, from the units' records
- **When** After launch, over the sample period, we compare the time of each call, from the units' records, with the time of incident of its status change
- **Then** A smaller share of calls misses its timing standard
- **If not** Ask reporters why they still miss it, and change the epic

Tested by a discovery item in backlog.md: Item 44, *Why are reports submitted days to months after the incident?* (A50), whose answer deletes the epic if the call comes first. Whether its problem is real waits until its delivery starts.

**Test cases**

**17.1 · Success**
- **Given** A draft has a time of incident in the past
- **When** The reporter opens it
- **Then** It shows the time elapsed since the time of incident

**17.2 · In progress**
- **Given** The reporter has a draft open
- **When** Time passes
- **Then** The elapsed time goes up without a page reload

**17.3 · Failure**
- **Given** The reporter's device clock is wrong
- **When** The reporter opens a draft
- **Then** The elapsed time is worked out from the product's clock, not the device's

**17.4 · Empty**
- **Given** Unit A has no drafts
- **When** The reporter opens Unit A's page
- **Then** No elapsed time is shown

---

# Open assumptions

The open assumptions and risks that the product team can do something about. Each names the item that tests it, or the epic whose validation case does when the test needs the running product, and that item's or epic's priority counts it. A belief that nothing tests is not listed. Each is a bold line with its ID, its name, which other parts quote after its ID, and its priority, then a bullet each for the fields below.

- **Assumption.** Something taken for granted or accepted as true without formal proof.
- **Risk.** A future uncertain event that, if it occurs, will have a negative impact if the assumption is wrong.
- **Addressed by.** The item that tests the assumption, with its epic in brackets, or the epic and validation case that test it once the epic is live, or, for a roadmap epic that holds its one question elsewhere, the epic, tested when its delivery starts.
- **Severity (1–3).** The degree or magnitude of impact if the risk actually occurs.
- **Uncertainty (1–3).** The level of uncertainty or distrust we have in our data, assumptions or estimates.
- **Priority.** Severity × Uncertainty.

Open assumptions are grouped under spec.md's themes, plus one for roadmap epics that fit none of them, each under the theme of the epic whose risk it carries, and sorted by priority, highest first. Ties go to the higher severity, then the older date. Closed assumptions are in archive/closed-assumptions.md, most recently closed first, with the date each closed and how: *Confirmed*, *Disproved* or *Withdrawn*, then who settled it and where the answer now lives.

## Reporting a status change

**A14 · A failed publish can be detected and retried** · Priority 9
- **Opened** 2026-09-25 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The product can tell when publishing a report from the private dataset to the published dataset fails, retry it, and notify the product team.
- **Risk.** Warp Core Secret gives no way to detect or retry a failed publish, so a report sits unpublished, nobody knows, and no subscriber sees the change.
- **Addressed by.** Item 78, *Get my report published after publishing fails* (Epic 14)

**A33 · A failed publish can be fixed without code** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** After handoff, the product team can find and fix a failed publish with Warp Core's own tools, without writing code.
- **Risk.** A publishing fault needs an engineer the product team doesn't have, so reports sit unpublished until one is found and no subscriber sees the change.
- **Addressed by.** Epic 14, *Get my report published even when publishing fails* (14.V2); Epic 26, *Get the problems I report fixed after handoff* (26.V5)

**A37 · Stakeholders stop asking for their own copy** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Once a unit publishes a report, stakeholders other than the command with tactical control, such as HQ, read it in their own products and stop asking the reporter for their own copy by email, chat or phone.
- **Risk.** Stakeholders keep asking for their own copy, so the reporter still re-sends each status and Epic 1, *Report once, reach every subscriber*, saves them no time.
- **Addressed by.** Epic 1, *Report once, reach every subscriber* (1.V3)

**A50 · The call comes first** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The reporter records a status change in the product only after calling the command with tactical control, so the recording delay is the wait for the call and the call itself.
- **Risk.** Recording waits for another reason, such as the fault being fixed first or nobody being free to type it, so a fix aimed at the call leaves the delay in place.
- **Addressed by.** Item 44, *Why are reports submitted days to months after the incident?* (Epics 20, 17)

**A51 · The time of incident is the real one** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The time of incident a reporter gives is when the status actually changed, not when they record it.
- **Risk.** Reporters give the time they record it, so the product's data hides the recording delay, reports look more up to date than they are, and subscribers read the wrong time of incident.
- **Addressed by.** Item 44, *Why are reports submitted days to months after the incident?* (Epics 20, 17)

**A53 · The late reports are the ones commands need** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The few reports that reach the published dataset hours or days after the incident include status changes a command needed sooner to plan, task or brief, so a high share of reports on time does not make the dataset up to date.
- **Risk.** The late reports are changes nobody needed sooner, so the effort spent on them buys little, and the typical time would have been the better measure.
- **Addressed by.** Item 3, *Does the time of incident matter to the commands and other subscribers?* (Epic 10); Epic 27, *See the drafts I left waiting* (27.V3)

**A61 · Commands need the current status, not the time of incident** · Priority 9
- **Opened** 2026-09-30 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The command with tactical control, the subscriber that matters most, uses each unit's current status to plan, task and brief, not the exact time it changed, so a time of incident that is late or wrong costs it nothing.
- **Risk.** Commands or other subscribers use the time of incident itself, such as to tell how long a system has been down, so a time of incident given as the moment the reporter typed it misleads them.
- **Addressed by.** Item 3, *Does the time of incident matter to the commands and other subscribers?* (Epic 10)

**A34 · Systems can be connected without code** · Priority 6
- **Opened** 2026-09-27 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** A system that reports its own status can be connected to the product with Warp Core's low-code data tools, without writing code.
- **Risk.** Each connection needs code the product team cannot maintain after handoff, so it breaks when the system's data changes and drafts stop arriving without anyone noticing.
- **Addressed by.** Epic 20, *Get a draft from a system's own status* (when its delivery starts)

**A47 · A system's own data can fill in report fields** · Priority 6
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The data of a system that reports its own status holds more than the status, such as a description of the fault, and it can fill in report fields on the draft.
- **Risk.** It holds only the status, so the reporter still types every report field, and drafts from systems wait as long as the rest.
- **Addressed by.** Epic 20, *Get a draft from a system's own status* (when its delivery starts)

**A48 · A failed submit in one go can be retried** · Priority 6
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** When a reporter records status changes and submits their reports in one go, the product saves the status changes first and then submits the reports. If submitting fails, the reporter can still submit those reports, or nothing is left saved and they record them again.
- **Risk.** The saved status changes are left with no draft and no report, so the reporter cannot see or submit them. They record the incident again, leaving stray status changes in the private dataset, or give up and report by phone.
- **Addressed by.** Item 60, *What is left when submitting in one go fails?* (Epic 28)

**A12 · No system reports its own status** · Priority 4
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** No system sends a machine-readable signal of its own status, such as a fault or health message, that the product could receive. We don't know where such a signal would be kept, or who owns it, so there is no one place to look. Every status change reaches the product because the reporter notices it and records it.
- **Risk.** Some systems do send one, so their reporters type changes the product could have received, which takes their time during the incident and lets mistakes in.
- **Addressed by.** Epic 20, *Get a draft from a system's own status* (when its delivery starts)

**A24 · A unit may have any number of reportables** · Priority 4
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A unit may have any number of OPSCAP and SYSCAP reportables, including none of either.
- **Risk.** Every unit has exactly one OPSCAP reportable, or each SYSCAP reportable belongs to an OPSCAP one, and the product models units the wrong way.
- **Addressed by.** Epic 19, *Link a status change to the change that caused it* (when its delivery starts)

**A25 · Invalidating needs no reason** · Priority 4
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Invalidating a report needs no reason from the reporter.
- **Risk.** Subscribers cannot tell why a report was invalidated, or whether a replacement is coming, and keep calling the unit to ask.
- **Addressed by.** Epic 21, *Say why I invalidated a report* (when its delivery starts)

**A52 · Late recording is local** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A few units cause most of the long recording delays, month after month.
- **Risk.** The long delays are spread across units, so help for a few units leaves most late reports late.
- **Addressed by.** Item 44, *Why are reports submitted days to months after the incident?* (Epics 20, 17)

**A55 · A field added on SECRET reaches TOP SECRET** · Priority 3
- **Opened** 2026-09-29 · **Severity** 1 · **Uncertainty** 3
- **Assumption.** When the published dataset in Warp Core Secret gains a field that its copy in Warp Core Top Secret doesn't have yet, reports keep crossing the diode and arrive there with the new field, whichever network gets the change first.
- **Risk.** The transfer fails, or drops the field, until Warp Core Top Secret has the change, so watch officers on the TOP SECRET network stop getting reports, or get them without the field, and the order of deployment has to be managed. No command relies on the published reports there today: when they stopped arriving there, NSDC, the only command reading the published dataset there, kept its unit status, because it reads only the published reportables and their current status, which kept arriving. A field added to the published reportables would put NSDC's unit status at risk, and a command that comes to rely on the published reports there would lose them, and the product may take on a customer that works on the TOP SECRET network, which is not confirmed. Raise the severity if it is.
- **Addressed by.** Epic 21, *Say why I invalidated a report* (when its delivery starts); Epic 19, *Link a status change to the change that caused it* (when its delivery starts); Epic 37, *See which part of a system is broken* (when its delivery starts)

## Who may change and see a unit's data

**A44 · Reporters drop the NOFORN caveat on 2 NWS's reports** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Once 2 NWS's reportables are classified SECRET with the REL TO FVEY caveat, their reporters classify each report SECRET with the REL TO FVEY caveat too.
- **Risk.** They keep classifying reports with the NOFORN caveat, so allied stakeholders see each status change without its status reason, mission impact, actions taken or ETRO.
- **Addressed by.** Epic 33, *See 2 NWS's status now it is released to allies* (33.V2)

**A9 · Refusing changes during an identity outage is acceptable** · Priority 2
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 1
- **Assumption.** Refusing every change while the shared identity service is unreachable is acceptable (Epic 6, *Change only the units I have permission for*, case 6.5: *a submission is refused while the identity service is unreachable*).
- **Risk.** An identity service outage during an incident stops units publishing, so subscribers don't see the change until it ends, and reporters send it by phone or email instead.
- **Addressed by.** Epic 6, *Change only the units I have permission for* (6.V2)

## Reading a unit's status

**A60 · Readers know what each status level means** · Priority 9
- **Opened** 2026-09-30 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** A watch officer at a component command who reads a reportable's status level in their products knows what it means, though the command with tactical control of the unit sets the levels and the reporter applies their criteria.
- **Risk.** They read a level, or the colour their products give it, differently from the unit that reported it, and plan on a system being able to do what it can't. A component command's staff told us they would need to agree what the colours on their pages mean, asking what a white status is.
- **Addressed by.** Item 83, *Where does the component command learn why a unit is down?* (Epic 32)

**A68 · The remaining units can be added within quarters** · Priority 9
- **Opened** 2026-10-06 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Once a unit's reportables are known, the product team can add it and put the product in its reporters' hands quickly enough to add the roughly 20 operational units that don't publish yet within months to quarters, as the product owner plans.
- **Risk.** Each unit takes longer than planned, so units wait to join, commands keep getting their status second-hand, and the product misses the reach the product owner set.
- **Addressed by.** Item 94, *If a unit's data were ready tomorrow, how soon could its reporters try the product?* (Epic 32)

**A58 · Presented units report once their component command can read them** · Priority 6
- **Opened** 2026-09-30 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** MD3's units, which CFC presents to component commands, report their status through the product once the published reports reach the component command's products with what it needs.
- **Risk.** They keep reporting the old way whatever the component command can read, so their status never reaches the published dataset, and the component command keeps relying on second-hand reporting. Units being presented to one component command have said they won't take up a new way of reporting until they know it meets their component command's needs.
- **Addressed by.** Epic 32, *Get the status of every operational unit presented to or retained by my command* (32.V4)

**A67 · Reporters keep using the product they report through** · Priority 6
- **Opened** 2026-10-06 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** Reporters at the units that publish find the product easy enough that they keep reporting through it, rather than avoiding it and reporting by phone or email.
- **Risk.** Frustrated reporters avoid the product, so the published status falls out of date and stops being worth deciding on, however many units join.
- **Addressed by.** Item 97, *How do reporters feel about reporting through the product?* (Epic 32)

**A69 · A new unit can report with what the product does today** · Priority 6
- **Opened** 2026-10-06 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** A unit joining the product can report its OPSCAP and SYSCAP to its commands with the kinds of reportable, status levels and report fields the product already offers.
- **Risk.** A unit needs something the product doesn't offer, so it can't switch and keeps reporting the old way, and its commands keep getting its status second-hand.
- **Addressed by.** Item 95, *Which unit joins first, and what must it report?* (Epic 32); Item 96, *Try reporting my unit's status through the product* (Epic 32)

**A59 · A component command builds its own view of the reports** · Priority 6
- **Opened** 2026-09-30 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** A component command's own team adds the published reports to its products on Maven, so its watch officers can go from a unit's status to why it is down.
- **Risk.** It has no team, or no time, to build it, so its watch officers still see only a status level though the reports reach Maven, and ask the product team to build a view for them (see *What subscribers build* in spec.md). A new operations cell at one component command has a small staff and updates its status page on Maven by hand from each status email, so it can edit pages there but may not have time to build on the published dataset.
- **Addressed by.** Item 83, *Where does the component command learn why a unit is down?* (Epic 32)

**A66 · CSpOC builds its own view of the reports** · Priority 4
- **Opened** 2026-10-02 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** CSpOC's development team can build the view its watch officers need in OPS 360 from the published dataset and the views Warp Core already has for reading reports, and keep it up, because CSpOC's choice of which systems and statuses it wants changes rarely.
- **Risk.** Its watch officers keep reading the detail on the OPSCAP dashboard, CSpOC asks the product team to shape the dashboard to its mission, and each new subscriber may ask the same, so the published dataset reaches readers only through what the product team builds. CSpOC's team worries that a view of its own would be hard to keep up.
- **Addressed by.** Item 93, *Can CSpOC build the view it needs in OPS 360 from the published data?* (Epic 40)

## Keeping the product working

**A35 · The product team can learn to fix problems without Rise8** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The product team can learn to fix the problems reporters report from a map of the product, a triage guide and a handover period of fixes made with Rise8, without an engineer.
- **Risk.** Some kinds of problem still need Rise8 when the handover period ends, so after handoff they stay open and reporters go back to phone and email. The product team already judges that most triage needs coding experience (see A64, *the team taking over knows Palantir Foundry*).
- **Addressed by.** Epic 26, *Get the problems I report fixed after handoff* (26.V3)

**A36 · Every part built with code has an owner after handoff** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Every part of the product that the product team cannot change without code has an owner who will fix it after handoff. Who that is, is a decision for S9LA's leadership, set out in the options brief: the engineers S9LA contracts, Rise8 or another firm, maintaining it alongside their other projects, the platform developers who already build CSpOC's and NSDC's products, or a named owner for each part, such as the platform owners or the owners of the shared identity service.
- **Risk.** A fault in such a part, for example the live permission check from Epic 6, *Change only the units I have permission for*, has nobody to fix it (in summer 2026 an update to the shared identity service changed the shape of its permissions and user groups, and several units could not report for a day or two, until Rise8 created the groups and permissions the new version expected), and the epics resting on it stop working.
- **Addressed by.** Item 43, *Does every part built with code have an owner after handoff?* (Epic 26)

**A42 · Units can be onboarded without Rise8** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The product team can add a new unit with its reportables and the command with tactical control of it, and the unit's reporters can submit their first report, without help from Rise8.
- **Risk.** Every new unit waits on Rise8, so the published dataset stops growing when Rise8 leaves, and commands keep calling the units that aren't in it.
- **Addressed by.** Epic 32, *Get the status of every operational unit presented to or retained by my command* (32.V2)

**A65 · A unit's page can be generated from its data** · Priority 9
- **Opened** 2026-10-02 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Once units are kept as data, Warp Core's low-code tools can generate a unit page for a unit added as data, with every control a unit page offers, so a new unit needs no page built for it.
- **Risk.** Each new unit needs a page built for it, which may need an engineer, so adding a unit, such as MD3's units joining now, is not only a data change and waits on the product team.
- **Addressed by.** Item 91, *Report from a page generated for my unit* (Epic 23)

**A29 · The team taking over uses only low-code tools** · Priority 6
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** The team taking over the product are Warp Core users, not engineers. They hold the permissions to change the product's data, forms, pages and pipelines in Warp Core Secret, and change it only with Warp Core's low-code tools.
- **Risk.** They cannot make the changes the product needs, such as adding a unit's new reportable, because those need code or permissions they lack, so the product falls behind the units and reporters go back to phone and email.
- **Addressed by.** Epic 23, *Keep each unit's list of systems as data, not code* (23.V2); Epic 26, *Get the problems I report fixed after handoff* (26.V4)

**A64 · The team taking over knows Palantir Foundry** · Priority 6
- **Opened** 2026-10-01 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** At minimum, the team taking over the product has experience with Palantir Foundry, the platform Warp Core runs on. The product team judges that most triage needs coding experience, so the triage guide is written for a reader who knows Foundry, and passes fixes that need code to the escalation list.
- **Risk.** They don't, so they can't follow the triage guide or find a problem's cause from the map of the product, every problem waits on the escalation list or on Rise8, and reporters go back to phone and email.
- **Addressed by.** Item 88, *Does the team taking over know Palantir Foundry?* (Epic 26)

**A32 · Reporters know how to reach the product team** · Priority 6
- **Opened** 2026-09-27 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** After handoff, reporters know who the product team is and how to reach them.
- **Risk.** Reporters take problems with the product to people who have left, the problems go unfixed, and units go back to reporting by phone and email.
- **Addressed by.** Epic 24, *Tell the team that runs the product when something is wrong* (24.V3)

**A39 · The product team sees in-app notifications in time** · Priority 6
- **Opened** 2026-09-28 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The product team sees each problem sent through the feedback tool soon enough from its notification in the product, without being told any other way.
- **Risk.** Problems wait unseen until someone on the product team opens the product, above all after handoff, so they stay unfixed and reporters go back to phone and email.
- **Addressed by.** Epic 24, *Tell the team that runs the product when something is wrong* (24.V4)

**A45 · End-to-end tests can run in Warp Core Secret** · Priority 6
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The end-to-end tests, which run on the copy of the product on NIPR, can also run against the product in Warp Core Secret, where reporters use it.
- **Risk.** They can't, so the covered workflows are checked only on NIPR, and a change that breaks one only in Warp Core Secret reaches reporters before anyone knows.
- **Addressed by.** Item 59, *Can the end-to-end tests run in Warp Core Secret?* (Epic 34)

**A62 · A safe form can be built with low-code tools** · Priority 6
- **Opened** 2026-10-01 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** A form through which people outside the product team add and change units and their reportables, with guards on kind, status levels and classification, limited to the units they are named for, and applying Warp Core markings correctly, can be built with Warp Core's low-code tools.
- **Risk.** It can't, or it costs far more than the few changes a year it saves, so Epic 38, *Add my unit's reportables without the product team*, needs code and an owner for it after any handoff (see A36, *every part built with code has an owner after handoff*), or isn't built, and every change keeps waiting on the product team. The product team already judges it could be very hard.
- **Addressed by.** Epic 38, *Add my unit's reportables without the product team* (when its delivery starts)

**A30 · The team taking over is cleared for every reportable** · Priority 4
- **Opened** 2026-09-27 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** The team that takes over the product at handoff is cleared for every reportable's classification, so it can add and change restricted reportables. Rise8, the product team until handoff, is cleared for every one, so the risk starts only at handoff, and nobody can check it until the product owner names that team.
- **Risk.** After handoff, nobody on the product team can see a restricted reportable, so it cannot be added or kept up to date, and units report it outside the product (see Epic 9, *Show each reportable only to people cleared for it*).
- **Addressed by.** Item 41, *Is the team taking over cleared for every reportable?* (Epic 26)

**A41 · Reporters need to see what became of a problem** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A reporter who reported a problem through the feedback tool needs to see whether it was fixed, or they ask the product team or stop using the part that broke.
- **Risk.** Reporters can't tell that a problem was fixed, so they keep reporting status by phone or email for that part of the product. Or they don't care, and we build what nobody uses.
- **Addressed by.** Item 52, *See what became of each problem I reported*, a probe (Epic 39)

**A46 · The team taking over can run the end-to-end tests** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** After handoff, the team taking over runs the end-to-end tests on a government-furnished Windows machine on each change it makes, and reads their results, without Rise8.
- **Risk.** They can't, so they go back to hours of testing by hand or skip testing, and each change reaches reporters later or breaks a workflow they rely on.
- **Addressed by.** Epic 34, *Get changes to the product without waiting on manual testing* (34.V2)

**A63 · Every data change can be made with the platform's own tools** · Priority 4
- **Opened** 2026-10-01 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Once units and reportables are kept as data, the product team makes every kind of change to them, adding a reportable, removing a status level, changing a classification and retiring a reportable, with Warp Core's own data tools, with no code, though each still goes out in a release.
- **Risk.** Some change, such as re-marking a classification, still needs code, so it still needs an engineer, and a maintainer who doesn't write code can't make it. Epic 33, *See 2 NWS's status now it is released to allies*, is being made partly in code today, because the order can't wait.
- **Addressed by.** Epic 23, *Keep each unit's list of systems as data, not code* (23.V3)

**A38 · Reporters report a failed status change through the feedback tool** · Priority 3
- **Opened** 2026-09-28 · **Severity** 3 · **Uncertainty** 1
- **Assumption.** When recording a status change fails, the reporter tells the product team through the feedback tool, so faults in recording get fixed although recording is not monitored.
- **Risk.** Reporters work around a failed recording by phone or email without telling anyone, so recording stays broken, no drafts are made, and subscribers don't see the changes.
- **Addressed by.** Epic 30, *Get a failed submission fixed without reporting it* (30.V2)

**A40 · The product team needs the unit and page of each problem** · Priority 2
- **Opened** 2026-09-29 · **Severity** 1 · **Uncertainty** 2
- **Assumption.** The product team cannot find the cause of many problems sent through the feedback tool without knowing which unit and page they came from.
- **Risk.** The feedback tool never records them, so the product team keeps asking reporters, and problems take longer to fix. Or it doesn't need them, and we build what nobody uses.
- **Addressed by.** Item 51, *Report a problem with the unit and page it's about*, a probe (Epic 24)
