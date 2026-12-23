# Backlog

This is the product team's working document for what we build. It keeps everything in one place, so the team can work through it from top to bottom. It has three parts. *Items* ranks every open slice we build and holds each one. *Roadmap epics* ranks every epic not yet delivered and gives the reasons behind each score. It also holds each epic with its validation cases. Each epic's test cases are in test-cases.csv. *Open assumptions* holds the beliefs and risks that the items, the discovery items and the validation cases test. Some questions about the epics are still open: whether a problem is real, whether an epic can be built and what it must do. These are discovery items in discovery.md. spec.md describes what the product already does, and its glossary defines the terms used here. Done and withdrawn items are in archive/done-items.md. Closed assumptions are in archive/closed-assumptions.md.

The document has no links or tables, so it pastes into Palantir Foundry. To find an epic, item or assumption, search for its ID exactly as written, such as "Epic 7", "Item 15" or "A19". You can also jump to its heading in the outline. If an item isn't here, it is a discovery item in discovery.md. Assumptions have no heading of their own, so search for them under *Open assumptions*.

# Items

Each item is one slice we build. It is either part of a roadmap epic being delivered, or a change to a delivered epic in spec.md. Delivery is the default. In our world, delivering a slice and finding out is often faster than asking. So discovery covers only what a slice can't answer safely, and it lives in discovery.md.

All open items are in one list. The priority list ranks them, and the items follow it in the same order, so this part reads from top to bottom. Each item names its epic in its first line. It keeps its number wherever it sits.

Each item is the story an engineer builds. Where the epic stays high level, each item says what exists today and exactly what to build and not build. It also lists the test cases it makes pass and says when it is done. Exactly one item covers each test case of a roadmap epic in delivery. Each item has a kind:

- **Delivery.** A slice we build because the epic is being delivered, or a change to a delivered epic.
- **Probe.** A slice we ship because building it answers a question more cheaply or safely than discovery could. It says what it tests and how the running product shows the answer.
- **Upkeep.** A slice that changes how the product is built but not what it does, such as making its code simpler to change. It names the delivered epics whose parts it changes and adds no test case. It is done when their test cases still pass, unchanged.

## Item priority

Score = (Stake × Odds) ÷ Effort, for every item. Stake (1–5) is how much rides on the item. It is the epic's Value when the slice delivers what the epic is for, and less when the slice builds only part of it. For a delivered epic, Stake is the size of the change. A probe takes the larger of the value it ships and the build its answer could save. Odds (1–3) is how likely the item is to change what we or users do. It is 1, 2 or 3 when its epic's Confidence is 50%, 80% or 100%. For a probe, Odds is how likely its answer is to change what we build. For an assumption, that is the assumption's Uncertainty. Effort (1–5) is how long it takes to build and verify the slice, and how many people. Effort is 5 for an item that has to wait for another epic to go live.

We fix defects first, then build in the roadmap's order. A defect is an item that makes the product do what a delivered epic in spec.md already says, or stop doing something wrong that users meet. Every defect comes first, because users already rely on what it breaks. Next come the delivery items and probes for roadmap epics, in the order of the epic priority list under *Roadmap epics*. An item on two epics sits with the higher-ranked epic. Every other delivery or upkeep item on a delivered epic comes last. Within the defects, within each epic and within the last group, the highest score comes first. Ties go first to a probe, then to an item that blocks another, then to the higher stake, then to the lower effort. No item comes before an item that blocks it. If it would, it sits directly below the last of its blockers. An item blocked by a discovery item waits for it in discovery.md. An item is ready when everything that blocks it is done. The team works this list from the top, alongside the list in discovery.md. It takes up as many ready items as it can at once. Engineers build and test on the copy of the product on NIPR before they promote a slice to Warp Core Secret.

**Item 115 — Have every change to a unit's data refused unless I have unit permission for it** · Score 6.00
- **Epic** Epic 6 — Change only the units I have permission for · **Kind** Delivery · **Blocked by** nothing
- **Stake 4.** The vision's *up to date and accurate*. Today, a user offered the UI to change data can change any unit's data. This is because the product checks unit permission only to decide what the page shows. So someone without permission could change a unit's status, and every subscriber would read it as that unit's report.
- **Odds 3.** The product team found the defect on 21 October 2026. Epic 6 already says the product refuses such a change, including a submission made after unit permission is removed.
- **Effort 2.** Check unit permission at the point where each of five changes is made. Add an automated test for each, plus a check on Secret staging.

**Item 107 — Get real submission faults noticed, without false alarms from reporting in one go** · Score 6.00
- **Epic** Epic 30 — Get a failed submission fixed without reporting it · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** It changes nothing a reporter sees. It removes the false alarms from the product team's failure notifications, so a real fault in submitting stands out.
- **Odds 3.** Reporting in one go refuses any time of incident in the future. Each time it does, the product team gets a failure notification, even though nothing failed.
- **Effort 1.** Remove the failure notification from one way of submitting, and add three automated tests.

**Item 119 — Get a status email with no ETRO line when my report is at FMC** · Score 6.00
- **Epic** Epic 43 — Send my report by email without retyping it · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The vision's *up to date and accurate*. When a report is at FMC, its status email ends with "ETRO: undefined". The reporter has to delete the line. Otherwise the stakeholder reads a meaningless ETRO in an email meant to match the published report. Nothing wrong is published.
- **Odds 3.** Yi Liu reproduced it in the product on 21 October 2026. Epic 43 now says the line is left out at FMC.
- **Effort 1.** Leave out one line of the status email when the report has no ETRO, using low-code tools. Add one automated test.

**Item 120 — See which tab of my unit's reports I'm reading** · Score 6.00
- **Epic** Epic 5 — Look back at what was reported · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The vision's *up to date and accurate*. The *Reportable Events* panel marks none of its *Unreported*, *Reported* and *Dismissed* tabs as open. So a reporter can't use the tabs to tell drafts from submitted or dismissed reports. They may mistake a draft for a report already sent. Nothing wrong is published.
- **Odds 3.** Yi Liu saw it in the product on 21 October 2026. Epic 5 now says the panel marks the open tab.
- **Effort 1.** Mark the open tab, using low-code tools. Add one automated test.

**Item 125 — Get unit permission from my unit administrators, without an old outage notice sending them elsewhere** · Score 6.00
- **Epic** Epic 6 — Change only the units I have permission for · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The vision's *up to date and accurate*. A unit administrator who follows the banner sends a new member's name to someone who has left the team. So the member doesn't get unit permission and can't report for their unit. Nothing wrong is published.
- **Odds 3.** Yi Liu saw the banner on NIPR Dev on 29 October 2026. The outage it describes is over, and its contact has left the team.
- **Effort 1.** Remove one banner from each copy of FS2 Self Service with low-code tools, then check each copy by hand.

**Item 141 — See which view of my unit's reportables I'm in** · Score 6.00
- **Epic** Epic 28 — Report an incident's status changes together · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The vision's *up to date and accurate*. On a unit with multiselect enabled, the *Card View* and *Multi Select* buttons look the same whichever view is open. So a reporter can't tell from the buttons which view they are in, or why they can or can't select several reportables. Nothing wrong is published.
- **Odds 3.** Yi Liu saw it in the product on 9 December 2026. Epic 28 now says the page marks the open view.
- **Effort 1.** Mark the open view, using low-code tools. Add one automated test.

**Item 118 — Get the right working status back when I dismiss a draft with a revert** · Score 4.50
- **Epic** Epic 7 — Hold a status change until it's confirmed · **Kind** Delivery · **Blocked by** nothing
- **Stake 3.** The vision's *up to date and accurate*. When another draft for the same reportable is waiting, a revert sets the working status to the reported status. So the unit page shows a status that nobody recorded last. A job aid counts the working status, so a reportable that depends on it may get the wrong calculated status (see Epic 44, *See the status my job aid gives a reportable*). Reporters repair it by hand: they record the right status and dismiss it without a revert. Nothing wrong is published.
- **Odds 3.** Yi Liu reproduced it in the product on 21 October 2026 by dismissing either of two waiting drafts. The product's own warning on the revert choice says there may be discrepancies.
- **Effort 2.** Find the rule the revert follows today. Change it to take the latest status change that is left. Then test both orders on the NIPR copy and the test squad.

**Item 144 — Switch between the Training and Operations installations, offered only the one I'm not on** · Score 3.00
- **Epic** Epic 42 — Train on the product before I report for real · **Kind** Delivery · **Blocked by** nothing
- **Stake 4.** The vision's *up to date and accurate*, and *mission relevant*. It takes over a defect: a window about [FS2] Squadron can trap a reporter in the mode they were in. A reporter stuck in training can't report for real, so their unit's published status goes out of date. A reporter stuck in operations can't train, so a joining unit's reporters learn on real reports that reach every subscriber. It also gives each installation one set of data, so the product team changes and tests the product faster.
- **Odds 3.** The product team ran into the defect itself on 15 October 2026. Yi Liu watched Capt Lancaster of 10 SOPS switch between training and operations without help. Capt Lancaster found the flow intuitive. So the switch keeps its flow and loses only the choice that does nothing.
- **Effort 4.** Set up a second installation in Secret production that keeps the training dataset. Take the mode out of every read and write. Find what opens the [FS2] window. Then check every case of Epic 42 on both installations.

**Item 138 — Report an earlier time of incident without a popup, and see why my statuses are what they are** · Score 3.00
- **Epic** Epic 10 — Record a status change · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The vision's *up to date and accurate*. When a reporter reports an earlier time of incident than a report already has, a popup stands between them and the command. The popup also shows when it shouldn't. Nothing wrong is published, but each interruption delays a report.
- **Odds 3.** The product team has seen the popup show when it shouldn't, but couldn't repeat it. Epic 10 now says nothing interrupts recording or submitting.
- **Effort 2.** Remove the popup from three forms. Then make three changes with low-code tools: add the same description to each form's time of incident, add the time of incident to the form that submits a draft's report, and unmark the fields the reporter can't change. Add automated tests for both cases.

**Item 103 — Invalidate a report whose status change was wrong** · Score 4.00
- **Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **Blocked by** Item 118
- **Stake 4.** The whole of Epic 11.
- **Odds 2.** Epic 11's confidence is 80%.
- **Effort 2.** We build an Action that asks for confirmation, then saves a version marked invalid in the private dataset. The published dataset leaves the invalidated report out, so it gains no field. On the unit page and in the published reportables, reported status skips an invalidated report. Then the mark shows in the unit's history and versions. Last, we regression-test the OPSCAP dashboard on Warp Core Secret and Warp Core Top Secret.

**Item 128 — Invalidate a wrong report and submit its replacement in one step** · Score 3.00
- **Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **Blocked by** Item 103
- **Stake 3.** Part of Epic 11, and the vision's *up to date and accurate*. Without it, every subscriber sees the reportable fall back to its earlier status between the invalidation and the right report. That earlier status may show a capability as available when it is not.
- **Odds 2.** Epic 11's confidence is 80%.
- **Effort 2.** We extend Item 103's Action so it also records and submits the replacement, as reporting in one go does. The Action then saves and publishes both in one step. Then we check on Secret staging that the published reportables never show the earlier status.

**Item 137 — Start a replacement from the wrong report, changing only what was wrong** · Score 4.00
- **Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **Blocked by** Item 128
- **Stake 2.** Part of Epic 11. It also serves the vision's *up to date and accurate*, a little. A replacement usually differs from the wrong report in one value. Without this item, the reporter retypes every report field while working the incident. That delays the replacement and may add a new mistake.
- **Odds 2.** Epic 11's confidence is 80%.
- **Effort 1.** Default each field of Item 128's form to the wrong report's value, using low-code tools. Add two automated tests and check it on Secret staging.

**Item 63 — See my stale drafts above the list** · Score 3.00
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Probe · **Blocked by** nothing
- **Stake 2.** The whole of Epic 27. The reporters of 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1 see it first. Epic 27 is deleted if few drafts were stale before it went live. Tests Problem is real.
- **Odds 3.** Only our belief that drafts wait because they are buried.
- **Effort 2.** A small view built with low-code tools and shown only to a feature flag's group. Plus counts from the product's data before and after it goes live.

**Item 147 — Find the reporter list under a name that says what it shows** · Score 1.00
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **Blocked by** nothing
- **Stake 1.** It changes nothing a reporter sees. But the tab that lists reporters is named *Stale draft experiment*, so the product team could read reporters' times as the experiment's result. Renaming it frees the name for Item 113.
- **Odds 1.** Epic 27's confidence is 50%.
- **Effort 1.** Rename one Quiver tab. Plus one automated test.

**Item 113 — Get the stale-draft view judged by how soon my reports go in** · Score 2.00
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **Blocked by** Item 147
- **Stake 2.** It changes nothing a reporter sees. But it shows the product team whether the view gets the six units' reports submitted sooner after the status change than at units without it. It also shows whether the difference is significant. That answer decides whether Item 106 shows the view to every unit. Epic 27's Value is 2.
- **Odds 1.** Epic 27's confidence is 50%.
- **Effort 1.** One Quiver tab over records the product already keeps, built with low-code tools. It has a before-and-after comparison, a significance test and a raw-data download. Plus six automated tests.

**Item 139 — Get asked why my unit's reports are slow** · Score 2.00
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** It changes nothing a reporter sees. But it shows the product team who to ask about late reports, as 27.V1 and Item 63 need. It also gives Item 44's survey of the slowest units its list of reporters. Today that list is joined by hand. Epic 27's Value is 2.
- **Odds 1.** Epic 27's confidence is 50%.
- **Effort 1.** One Quiver tab over records the product already keeps, joined to Warp Core's directory and built with low-code tools. Plus four automated tests.

**Item 106 — See my stale drafts above the list, whatever my unit** · Score 0.40
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **Blocked by** Item 63, Item 113
- **Stake 2.** The whole of Epic 27, for every unit's reporters rather than six units'.
- **Odds 1.** Epic 27's confidence is 50%.
- **Effort 5.** It waits for Item 63 to be live for the sample period. Then the counts come from the product's data. Removing the flag is a small low-code change.

**Item 142 — Have my report's classification start at my unit's usual one, or else at its reportable's** · Score 2.00
- **Epic** Epic 29 — Default my report's classification to its reportable's, and Epic 51 — Start my report's classification at the one my unit uses most · **Kind** Probe · **Blocked by** nothing
- **Stake 2.** The whole of Epic 29, and Epic 51 for 10 SOPS. Its count also shows which other units would gain from Epic 51. Epic 29 is deleted if no report was classified lower by mistake. Epic 51 is deleted if no unit's reports mostly use a classification other than their reportables'. Tests Problem is real for both epics, A77, *a unit's reportables share one classification*, and A84, *a unit's usual release is safe as a default*.
- **Odds 3.** Nobody has counted how any unit's reports are classified. Nobody knows why a report would be classified lower on purpose.
- **Effort 3.** Count the published reports by unit and classification, once. Then, with low-code tools, add one value to the unit's data. Also add a default to the report classification in each of the three ways of submitting.

**Item 73 — Be told how to fix a locked draft field** · Score 3.00
- **Epic** Epic 18 — Show me how to fix a wrong status change on a draft · **Kind** Probe · **Blocked by** nothing
- **Stake 2.** The whole of Epic 18, which is deleted if reporters don't get stuck. A wrong status change fixed before it is submitted keeps the published status accurate. Tests Problem is real.
- **Odds 3.** Only our belief.
- **Effort 2.** Guidance on the draft built with low-code tools, and counts of requests for help before and after it goes live.

**Item 89 — Read every report on Maven Top Secret, beside each unit's status** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **Blocked by** nothing
- **Stake 3.** It lets component commands on the TOP SECRET network, if any work there, read why a unit is down from its own report. This is part of Epic 32 (see A71, *MD3's component commands read on Maven Top Secret*). The rest of what it was for is done, because the published dataset already reaches Maven Secret without any developer work.
- **Odds 2.** Epic 32's confidence is 80%.
- **Effort 2.** First, check what reaches Maven Secret and Maven Top Secret. Only if the published dataset doesn't reach Maven Top Secret, connect it there with the platform's own tools. Nobody on the product team has done this on the TOP SECRET network.

**Item 91 — Spike and guide: get my unit's page generated from the template** · Score 2.00
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Probe · **Blocked by** nothing
- **Stake 3.** Epic 23's Value. Without a page, a unit added as data can't report. So every unit Epic 32 adds needs a page built for it. The units already in the product move onto generated pages only once one has been generated. Tests A65, *a unit's page can be generated from its data*.
- **Odds 2.** A65's uncertainty. The test squad's page already lists a unit's reportables from a layout group. But nobody knows what else it takes to produce a page for a new unit.
- **Effort 3.** The engineers found five steps on the NIPR copy. First, change the Create Function action to take a unit kept only in the new squadron type, and check it from every page that launches it. Next, enter a placeholder unit's Functions in one layout group. Then produce its page. After that, register the page in the OPSCAP / SYSCAP INPUT TOOL. Last, have a second team member follow the guide with a second placeholder unit.

**Item 98 — See a demo of my unit's page and settle it in our first meeting** · Score 6.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Probe · **Blocked by** Item 91
- **Stake 4.** Every unit that joins goes through this step. So what it learns changes how all of Epic 32's units join. Its page on the NIPR copy can be taken down again, so Stake is no more than Epic 32's complexity of 4. Tests A70, *one demonstration settles what a unit reports*, A68, *the remaining units can be added within quarters*, and A69, *a new unit can report with what the product does today*.
- **Odds 3.** A70's uncertainty. Today a unit needs a meeting to ask what it reports, then a wait for what it sends afterwards, then a page built, then a second meeting to review it. Nobody has tried doing it in one meeting.
- **Effort 2.** For the first unit: ask the unit what its page needs before its first meeting, and enter what it tells us as Functions in one layout group on the NIPR copy. Then produce the first demo page from Item 91's guide, and give one demonstration.

**Item 133 — See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half** · Score 1.00
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Delivery · **Blocked by** Item 91
- **Stake 2.** Part of Epic 23, whose Value is 3. Each joining unit's reportables are entered once as what they are, so its page shows its OPSCAP and its SYSCAP apart. Later, its Functions can roll up into a Mission and its Systems can break into Subsystems, without anyone entering them again. It reaches no unit by itself.
- **Odds 1.** Epic 23's confidence is 50%.
- **Effort 2.** Move three Create actions to the new squadron type, as Item 91 does for Create Function. Default each reportable's type in the template. Split the generated page into an OPSCAP half and a SYSCAP half. Add each step to the guide, and check it on the NIPR copy.

**Item 96 — Report my unit's real status through the product** · Score 3.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Probe · **Blocked by** Item 98, Item 133
- **Stake 3.** The reporters of the first newly onboarded unit get its generated page for real reporting. This is part of Epic 32. Whatever these reporters can't do changes what every later unit needs. Its users are that unit's reporters, not reporters at the units that already publish. The unit can be taken out again, so Stake is no more than Epic 32's complexity of 4. Tests A69, *a new unit can report with what the product does today*.
- **Odds 2.** A69's uncertainty.
- **Effort 2.** We add one unit in Secret production as data. It gets its generated page, what its demonstration settled and its real status levels. Then its reporters make their first real reports.

**Item 90 — See each new unit's status on the OPSCAP dashboard** · Score 4.00
- **Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **Blocked by** Item 96
- **Stake 4.** The whole of what Epic 32 is for: watch officers read the status of the operational units that don't publish yet on the OPSCAP dashboard, from the published dataset, instead of calling them.
- **Odds 2.** Epic 32's confidence is 80%.
- **Effort 2.** Checking each new unit's status shows on the OPSCAP dashboard on both Warp Core networks, and adding the unit, its command and its reporters' permissions to the data Item 91 creates, and retiring one, with Warp Core's own tools, and releasing it, with its page generated if Item 91 shows it can be, or built as unit pages are today if not.

**Item 143 — Have my report's classification start at the one my unit uses most, at the units that report most** · Score 0.80
- **Epic** Epic 51 — Start my report's classification at the one my unit uses most · **Kind** Delivery · **Blocked by** Item 142
- **Stake 2.** The whole of Epic 51, at the units that submit the most reports.
- **Odds 2.** Epic 51's confidence is 80%.
- **Effort 5.** It waits for Item 142 to be live for the sample period. After that, setting each unit's default is a change to its data.

**Item 87 — Get a new reportable offered without waiting on an engineer** · Score 0.67
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Delivery · **Blocked by** Item 90
- **Stake 2.** Part of Epic 23, whose Value is 3. It moves the units already in the product into data, so changing any unit's reportables needs no engineer. It also keeps the guide up to date that a team taking over would use to maintain the data. It serves the vision's *up to date and accurate* and *adaptable*, but adds no unit, because these units already publish. So Stake is less than Epic 23's Value. It waits until Item 90 has shown that joining units report from pages generated from their data. It is re-evaluated then.
- **Odds 1.** Epic 23's confidence is 50%.
- **Effort 3.** Move each unit already in the product onto a page generated from its data. Units move one at a time, fewest reportables first, starting with 15 SPSS's one reportable. The move must not change what any unit lists or has reported. Each kind of change is added to the guide. A unit with many reportables can be much harder to move.

**Item 130 — Read only the reports that still stand from one published output** · Score 1.50
- **Epic** Epic 49 — Read only the reports that still stand, without my command building a filter · **Kind** Delivery · **Blocked by** Item 103
- **Stake 3.** The whole of Epic 49.
- **Odds 1.** Epic 49's confidence is 50%.
- **Effort 2.** We build the current reports as a view of the published reports with low-code tools, and check their fields match. Then we check they reach Maven Secret and Warp Core Top Secret, and tell subscribers' development teams with Item 103's notice.

**Item 124 — Find every copy of the product's apps from one directory** · Score 2.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Blocked by** nothing
- **Stake 1.** Every fix after handoff starts by finding the copy the problem is on. The list grows with each app the product team builds. But it is a small part of Epic 26, whose Value is 2 now that handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 1.** The Notepad page and its template already exist. We fill in one row for each copy of each app, as it is today.

**Item 66 — Find the fix for a reported problem from its notification** · Score 1.33
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The triage guide and escalation list are most of Epic 26. Its Value is 2 now that handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 3.** An entry for each kind of problem in the bug reports and incidents so far, an escalation list, and a link from each notification. These are written alongside the map from Item 65, *Find the Warp Core resource behind anything on a unit page*.

**Item 65 — Find the Warp Core resource behind anything on a unit page** · Score 1.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Blocked by** nothing
- **Stake 1.** The map that every fix after handoff starts from. It is a small part of Epic 26, whose Value is 2 now that handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 2.** One entry per thing on a unit page, written with Warp Core's own tools.

**Item 67 — Give the team taking over the access it needs** · Score 1.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Blocked by** Item 41
- **Stake 1.** Without access, the team taking over can fix nothing once Rise8 leaves, but handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 2.** Granting permissions, markings and notifications with Warp Core's and the identity service's own tools, once the team is named and Item 41 is done.

**Item 135 — Join my command's data to each EW squadron's systems by weapon system ID** · Score 1.00
- **Epic** Epic 50 — Join my command's data to each published system by its weapon system ID · **Kind** Delivery · **Blocked by** Item 134, Item 96
- **Stake 2.** The whole of Epic 50: the component field commands join each EWS reportable to their own data by its weapon system ID. Tests A55, *a field added on SECRET reaches TOP SECRET*.
- **Odds 1.** Epic 50's confidence is 50%.
- **Effort 2.** Enter each EWS reportable's weapon system ID as data, and publish it as one new field of the published reportables. Tell subscribers' development teams before release. Then check that it reaches Maven Secret and crosses the diode to Warp Core Top Secret.

**Item 51 — Report a problem with the unit and page it's about** · Score 2.00
- **Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Probe · **Blocked by** nothing
- **Stake 1.** The unit and page save the product team a question. They are a small part of Epic 24, and are taken off again if the product team doesn't use them. Tests A40, *the product team needs the unit and page of each problem*.
- **Odds 2.** A40's uncertainty.
- **Effort 1.** Two fields the product fills in from where the form was opened, and a count of the problems the product team had to ask about.

**Item 52 — See what became of each problem I reported** · Score 1.00
- **Epic** Epic 39 — Know my problem is being worked on · **Kind** Probe · **Blocked by** nothing
- **Stake 1.** The whole of Epic 39, whose Value is 1. It is cut if reporters don't open the list. Items 68 and 69 build on each problem's state. Tests A41, *reporters need to see what became of a problem*.
- **Odds 2.** A41's uncertainty.
- **Effort 2.** A state on each problem and a list for its reporter, built with low-code tools, and a count of follow-up questions from the product team's records.

**Item 68 — Get each problem fixed with Rise8 during the handover period** · Score 1.00
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Blocked by** Item 52, Item 66
- **Stake 1.** The handover period is how the team taking over learns each kind of fix. 26.V1 to 26.V3 count what it records. But handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 2.** Two fields on each fix, a reopen action, and guide entries added as fixes are made.

**Item 69 — Get a missing reportable added from the triage guide after handoff** · Score 0.40
- **Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **Blocked by** Item 52, Item 66
- **Stake 1.** One kind of problem, a missing reportable, in an epic whose Value is 2 now that handoff is quarters away.
- **Odds 2.** Epic 26's confidence is 80%.
- **Effort 5.** One guide entry. But it waits for Epic 23, *Keep each unit's list of systems as data, not code*, to go live, so that a reportable can be added as data without code.

**Item 131 — Get every release checked all the way to the OPSCAP dashboard, in Secret staging before production** · Score 6.00
- **Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **Blocked by** nothing
- **Stake 4.** The vision's *up to date and accurate*. In the November publishing outage, statuses stopped updating in Secret staging first. Nobody noticed, because the release checks there stopped short of the OPSCAP dashboard. A check that went that far would have caught it before it reached readers. Secret staging still doesn't publish statuses, so no release can be checked there until it is fixed.
- **Odds 3.** The outage and the gap in the checks are on record. On 18 November 2026, the product team asked for the check in both release checklists, with the emphasis on SIPR.
- **Effort 2.** Set up Secret staging exactly like Secret production, on the views the engineers made by hand. Then add one check to the SIPR and NIPR release checklists, and run it once in Secret staging.

**Item 109 — Get a change that breaks the OPSCAP dashboard's list stopped before it reaches me** · Score 4.50
- **Epic** Epic 34 — Get changes to the product without waiting on manual testing; Epic 1 — Report once, reach every subscriber · **Kind** Delivery · **Blocked by** nothing
- **Stake 3.** The vision's *up to date and accurate*. Every report reaches watch officers through the published dataset. It reaches readers such as HQ leadership through the OPSCAP dashboard. A change might drop a report from the dashboard, or add a report state subscribers don't expect. Unless a test stops it, that change reaches them all. Item 77, *Get changes to reporting sooner, from one path through each workflow*, was released on 29 October 2026 without these checks. So these checks now guard the one path it left in each workflow.
- **Odds 3.** On 15 October 2026 the refactor of Item 77 dropped a corrected report from the dashboard and added a new report state. The product team caught both only by hand.
- **Effort 2.** Three end-to-end checks of the dashboard on the NIPR copy, and one automated test of the report state.

**Item 146 — Get my unit's fixes released on SIPR by anyone on the product team, from one release guide** · Score 4.50
- **Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **Blocked by** nothing
- **Stake 3.** The vision's *up to date and accurate*. Today a release on SIPR takes several pages and places. Only the people who have done it know the way through them. So a release waits for one of them. A missed step can also stop statuses updating, as the November publishing outage showed. It changes nothing a reporter sees.
- **Odds 3.** The product team raised it on 12 December 2026. Finishing each install means jumping between several pages. The outage, and the checks that stopped short of publishing, are on record.
- **Effort 2.** Gather the steps from the pages they are on today into one guide, with a release log and the checks to run after a release. Then someone who has never released on SIPR runs the next release with it. The product team fixes the guide wherever that person got stuck.

**Item 136 — Keep my command's statuses publishing safely in every environment until the pipeline is removed** · Score 4.00
- **Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **Blocked by** nothing
- **Stake 4.** The vision's *up to date and accurate*. In the November publishing outage, a release re-marked the views that the SIPR-to-SIPR pipeline reads. Every subscriber's statuses stopped updating. Secret production now runs on views the engineers made by hand, and the release is only half done. Until the pipeline is removed, any release that installs the ontology objects or the pipeline could break publishing again. This risk remains unless every environment reads views that a release can't re-mark.
- **Odds 3.** The outage and how it happened are on record. On 18 November 2026 the engineers recommended keeping the views made by hand in every environment. They planned to finish the release on 1 December 2026.
- **Effort 3.** Test the latest installs in Secret staging and record their marking settings. Finish the release in Secret staging, then in production, and check both networks and the OPSCAP dashboard. Add the step and the setup guide to the SIPR release checklist.

**Item 116 — Report an allied unit at a classification every ally cleared as I am can read** · Score 4.00
- **Epic** Epic 9 — Show each reportable only to people cleared for it · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The product already does this, and a tester's check passed. The case guards this, so a change can't let an allied reporter classify a report above what other allies can read.
- **Odds 2.** A tester proposed the case, and the product passed it. Nobody has asked for a change to what the product does.
- **Effort 1.** One automated test.

**Item 123 — Keep my permissions working on each copy of the product while changes are tried** · Score 3.00
- **Epic** Epic 6 — Change only the units I have permission for · **Kind** Upkeep · **Blocked by** nothing
- **Stake 2.** It changes nothing a reporter sees. Engineers build and test every change on NIPR before they promote it to Warp Core Secret. But NIPR Staging checks permissions against FS Integration. It doesn't check them against FS Staging, which sits one step before FS Prod. So a change to permissions can pass in NIPR Staging and still fail in NIPR Prod.
- **Odds 3.** FS Dev is unstable. It sometimes breaks the permissions that NIPR Dev checks. The product team has had to correct them each time.
- **Effort 2.** Point two environments at a different FS environment. Set up the groups and permissions their testers use in that FS environment. Also run the full suite on each.

**Item 101 — Get asked about the status emails I draft** · Score 3.00
- **Epic** Epic 43 — Send my report by email without retyping it · **Kind** Delivery · **Blocked by** nothing
- **Stake 1.** It changes nothing a reporter sees. It records who drafts a status email and shows the product team each unit's count on a Quiver dashboard. This lets 43.V1 find the reporters to ask who still wants their status by email.
- **Odds 3.** The product team asked for it on 8 October 2026, because without it they can't tell who uses the action.
- **Effort 1.** One record written when the action runs and one Quiver dashboard of it, built with low-code tools. Plus two automated tests.

**Item 132 — Get my command's statuses back quickly after an outage, without waiting on the SIPR-to-SIPR pipeline** · Score 2.25
- **Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **Blocked by** nothing
- **Stake 3.** The vision's *up to date and accurate*. Today the published dataset's views can only be generated through the SIPR-to-SIPR pipeline. So when publishing breaks, every subscriber reads old statuses until that pipeline runs again.
- **Odds 3.** In the publishing outage that began by 10 November 2026, the product team found recovery hard, because recovery depends on the pipeline. A rollback didn't restore publishing.
- **Effort 4.** It changes how the published dataset that every subscriber builds on is produced. So before the pipeline is retired, the new views must be compared field by field with today's. The comparison runs on the NIPR copy, Secret staging and both networks in production.

**Item 121 — Keep my reports crossing to the TOP SECRET network, whatever characters they hold** · Score 2.00
- **Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **Blocked by** nothing
- **Stake 3.** The vision's *up to date and accurate*. A character the diode couldn't carry stopped the published reports reaching the TOP SECRET network for 2 months. A filter stops only the characters already known, so a new character could stop them again.
- **Odds 2.** The outage and the hand check in every release are on record. But no character has stopped the reports since the filter. And the platform owners may say the diode's guard blocks encoded fields (see A78, *the diode passes encoded fields*).
- **Effort 3.** First, a question to the platform owners. Then a step that encodes on Warp Core Secret and one that decodes on Warp Core Top Secret. We try it on the test squad before every unit.

**Item 117 — Get failure notifications checked in every full regression test, before a change reaches me** · Score 2.00
- **Epic** Epic 30 — Get a failed submission fixed without reporting it · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** It changes nothing a reporter sees outside the test squad. After each change, it lets the product team prove that a failed submission still reaches them. So a fault in submitting still gets fixed before reporters have to report it.
- **Odds 2.** The product team proposed it on 21 October 2026, so that it can check case 30.1 in the running product. On 29 October 2026, Item 77, *Get changes to reporting sooner, from one path through each workflow*, changed the workflows that hold the notification.
- **Effort 2.** A check of the flag in the path that saves a report, only for the test squad. Plus four automated tests and a check in Secret production.

**Item 100 — Get my joining unit's changes made from one squadron type** · Score 1.33
- **Epic** Epic 23 — Keep each unit's list of systems as data, not code, and each delivered epic whose parts the inventory finds still reading [FS] Squadron · **Kind** Upkeep · **Blocked by** nothing
- **Stake 2.** The vision's *adaptable* only: it reaches no new unit and changes nothing a reporter sees. Units sit in two squadron types. While they do, nobody can open a joining unit kept only as [FS2] Squadron in the resource management pages. So each change to it takes manual steps in Foundry, and a team taking over inherits both types.
- **Odds 2.** The engineers found the legacy type already blocking one change, to Create Function. They name four more actions and the resource management pages that still read it. But nobody has counted how much the rest slows changes.
- **Effort 3.** Move Create Component and the resource management pages to [FS2] Squadron, because Item 133 moves the other three Create actions. Reconcile every link between the two types. Retire the legacy type only after every part that read it passes, on the NIPR copy and in Secret production.

**Item 140 — Get questions about how I report answered without waiting on an engineer** · Score 1.33
- **Epic** Epic 27 — See the drafts I left waiting · **Kind** Upkeep · **Blocked by** Item 113, Item 139
- **Stake 2.** The vision's *adaptable* only: it changes nothing a reporter sees. The product keeps separate tables of who recorded, submitted, corrected and dismissed what. So each new question about how units report needs an engineer to join them. The survey's reporter list needs this now. One combined dataset lets anyone on the product team, and later the team taking over, answer such questions themselves.
- **Odds 2.** The product team is joining the tables by hand for the survey, and Items 113 and 139 each join them again. But nobody has counted how often this slows the team.
- **Effort 3.** Join the records into one dataset and describe each column. Move the *Stale draft experiment* and *Reporting time by reporter* tabs onto it, so their cases still pass unchanged. Check that a team member who isn't an engineer can answer a new question with it.

**Item 145 — Read each app's release notes in shared services from What's new** · Score 1.33
- **Epic** Epic 52 — Read what's new in the app I'm using · **Kind** Delivery · **Blocked by** nothing
- **Stake 2.** The vision's *adaptable* only. Users still read release notes from What's new, on a different page. But the product team writes them in one place, which shared services runs. So a team taking over inherits that place rather than an editor in each app.
- **Odds 2.** The product team raised it on 12 December 2026. Shared services already holds both apps' notes. No user has asked for it. We don't yet know whether shared services' release notes run on JWICS (see A85, *shared services' release notes run on every network the apps do*).
- **Effort 3.** Ask shared services where its release notes run. Then use low-code tools to repoint What's new in every copy of the two apps, on NIPR, SIPR and JWICS. Remove the internal release notes link from every copy. Add ten automated tests and check each copy.

**Item 122 — Keep my unit permission when the shared identity service moves to version 2.1** · Score 0.80
- **Epic** Epic 6 — Change only the units I have permission for · **Kind** Upkeep · **Blocked by** Item 123
- **Stake 2.** It changes nothing a reporter sees, because reporters work on SIPR and this item moves the product on NIPR. But engineers build and test every change on NIPR first. Every change there is checked against the shared identity service. In summer 2026 an update to that service changed the shape of its permissions and groups. Several units could not report for a day or two.
- **Odds 2.** Shared services runs FS and plans to move it to version 2.1. We don't yet know whether version 2.1 changes the permissions and groups the product checks (see A79, *FS version 2.1 keeps the product's permissions*).
- **Effort 5.** It waits for shared services to release version 2.1, which is planned but not yet scheduled. Then the product team moves each environment to version 2.1 in turn, with any groups and permissions it expects. The product team runs the full suite and checks each change on NIPR Staging before NIPR Prod moves.

---

## Item 115 — Have every change to a unit's data refused unless I have unit permission for it

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Delivery · **For** unit reporter · **Covers** 6.3; 6.6; 6.8–6.10 · **Blocked by** nothing

**As a** unit reporter, **I want** the product to check my unit permission on every change to a unit's data, not only when it shows me the UI to change data, **so that** nobody without permission can change my unit's status, and subscribers can trust every report.

**Context**
When the product shows a unit page, it asks the shared identity service whether the user has unit permission. It uses the answer to decide whether to offer the UI to change data. But nothing checks again when the user makes the change itself. So once the product offers a user the UI to change data, it accepts any change they send, for any unit. Epic 6's case 6.3 said the product refuses a change sent anyway. The product has never done that. This is a defect, and the product team found it on 21 October 2026. It could let someone change a unit's status without permission. The published dataset could then carry a report from someone not allowed to make it. Epic 6's Output and case 6.3 now say the product checks unit permission on each change, before it saves anything. This slice builds that check for the four changes: recording a status change, dismissing a draft, submitting a report and correcting one. A draft can't be changed, only submitted or dismissed. Item 103, *Invalidate a report whose status change was wrong*, builds invalidating a report with the same check (Epic 11's cases 11.9 and 11.10). Case 6.6, *refused once unit permission is removed*, fails today for the same reason. If a user's unit permission is removed while they have a draft open, they keep the UI to change data, so the product accepts their submission. The check on each change fixes this too.

**We ship**
- Each time a user records a status change, dismisses a draft, submits a report or corrects one, the product checks with the shared identity service. Before it saves or publishes anything, it asks whether the user has unit permission for the unit the change is for.
- If the user lacks unit permission for that unit, the product refuses the change. Nothing is saved or published, and the unit's data is unchanged but still readable.
- The product checks the change itself. So the check holds however the change reaches the product, whether or not the unit page offered the UI to change data. The product checks submitting several drafts at once, and recording and submitting in one go, the same way (see Epic 28, *Report an incident's status changes together*).
- As today, the unit page offers the UI to change data only to a user with unit permission.
- The product still records each allowed change with who made it and when. As today, it still records a change refused because the identity service can't be reached (see Epic 6's case 6.5, *refused while the identity service is unreachable*).
- The check goes in each action that changes a unit's data. Where that action is built with Warp Core's low-code tools, the check is built with them too. Where the workflow runs through code, the check goes in that code. The item's result says which. Since 29 October 2026 each workflow takes one path through the code (see Item 77, *Get changes to reporting sooner, from one path through each workflow*, in archive/done-items.md), so the check goes on that path once.
- No field of the published dataset changes.

**Out of scope**
- The check on invalidating a report: Item 103 covers it. Item 128, *Invalidate a wrong report and submit its replacement in one step*, covers it when there is a replacement.
- Recording each change refused for lack of unit permission: nothing, because Epic 6 doesn't ask for it.
- One path through each workflow: nothing, because Item 77 built it before this item.

**Test cases**
Copied from Epic 6 in test-cases.csv. Make any change there first.

**6.3 · Failure · A status change to a unit without permission is hidden and refused**
- **Given** The user has unit permission for 4 SOPS only
- **When** They open Unit B's page, then record a status change for Unit B anyway, without the page's UI
- **Then** Unit B's page offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit B's data and that Unit B's unit administrators can give them unit permission. The product checks unit permission when the status change is made and refuses it. Unit B's data is unchanged but still readable

**6.8 · Failure · Dismissing a draft of a unit without permission is hidden and refused**
- **Given** The user has unit permission for 4 SOPS only
- **When** They open Unit B's page, then dismiss a draft of Unit B anyway, without the page's UI
- **Then** Unit B's page offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit B's data and that Unit B's unit administrators can give them unit permission. The product checks unit permission when the dismissal is made and refuses it. Unit B's data is unchanged but still readable

**6.9 · Failure · Submitting a report of a unit without permission is hidden and refused**
- **Given** The user has unit permission for 4 SOPS only
- **When** They open Unit B's page, then submit a draft of Unit B anyway, without the page's UI
- **Then** Unit B's page offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit B's data and that Unit B's unit administrators can give them unit permission. The product checks unit permission when the submission is made and refuses it. Unit B's data is unchanged but still readable

**6.10 · Failure · Correcting a report of a unit without permission is hidden and refused**
- **Given** The user has unit permission for 4 SOPS only
- **When** They open Unit B's page, then correct a published report of Unit B anyway, without the page's UI
- **Then** Unit B's page offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit B's data and that Unit B's unit administrators can give them unit permission. The product checks unit permission when the correction is made and refuses it. Unit B's data is unchanged but still readable

**6.6 · In progress · Submission refused after permission is removed mid-draft**
- **Given** The user's unit permission for 4 SOPS is removed while they have a draft open on 4 SOPS's page
- **When** They submit
- **Then** The submission is refused. The draft is kept and nothing is published

**Done when**
- Each of cases 6.3 and 6.8 to 6.10 has an automated test that cites its ID. Each test sends the change for Unit B as a user permitted only for Unit A. Each test fails against today's product and passes once the check ships. The view-only title and banner in these cases already pass today. Cases 6.1, 6.2, 6.4, 6.5, 6.7 and 6.11 to 6.13 still pass.
- An automated test citing case 6.6 removes the user's unit permission for Unit A while their draft is open, then submits. It fails against today's product and passes once the check ships.
- On Secret staging, a tester without unit permission for the test squad sends each of the four changes to the test squad's data without using its unit page. The product refuses each one, and the test squad's data is unchanged. A tester with unit permission makes each change, and the product allows it. Then the product team removes that tester's unit permission while they have a draft open, and the product refuses their submission.
- In Secret production, a reporter records, submits and corrects a report on the test squad. Each works as before.

---

## Item 107 — Get real submission faults noticed, without false alarms from reporting in one go

**Epic** Epic 30 — Get a failed submission fixed without reporting it · **Kind** Delivery · **For** unit reporter · **Covers** 30.1, 30.3, 30.7, 30.12, 30.16 · **Blocked by** nothing

**As a** unit reporter, **I want** the product team's failure notifications to hold only real faults, **so that** a fault that stops my report is noticed and fixed, not lost among false alarms.

**Context**
A reporter can record several status changes and submit their reports in one go (see Epic 28, *Report an incident's status changes together*). The product checks the time of incident only after the whole form is sent. It refuses a time of incident in the future. In one go, the status change and its report go in one submission. So today, each time the product refuses a time of incident in the future, it tells the product team that a submission failed. In fact, nothing failed. These false alarms make a real fault harder to see. The product team found this defect in its own failure notifications by 15 October 2026. To tell a refusal apart from a fault, the product would need a first step that checks the time of incident before the rest of the form. That was rejected, because the extra step slows every report in one go. So the product stops notifying any failure in one go. Instead, the activity dashboard catches a real fault (see Epic 31, *Keep reports reaching my command's network*). If many reports go in one go, a fault in one go shows on the dashboard as a drop in activity. If few do, reporters can still record each status change and submit its report the regular way, so reporting goes on. Epic 30's *Output*, 30.V1 and cases 30.1 and 30.12 now say so. Case 30.7 is new. Epic 31's *Output* changed to match. Case 30.16 already said a refused time of incident in one go notifies no one, but the product does notify today.

**We ship**
- When the reporter records status changes and submits their reports in one go, the product sends the product team no failure notification. This holds whatever the failure, including a refused time of incident in the future and a report that fails to save.
- Submitting one draft, submitting several drafts at once and correcting a report still notify the product team of a failure and when it happened, as today.
- The reporter sees the same refusal or error as today, in one go and everywhere else. A time of incident in the future is still refused in all three ways of reporting.
- No field is added to, removed from or renamed in the published dataset.

**Out of scope**
- Telling a refused time of incident apart from a fault: nothing, because it needs a first step that slows every report in one go.
- A new alert on the activity dashboard: nothing, because it already shows each command's activity (see Epic 31).

**Test cases**
Copied from Epic 30 in test-cases.csv. Make any change there first.

**30.1 · Success · The product team notified of a failed submission on its own**
- **Given** Every required report field filled in for All EHF C2 Node Systems of 4 SOPS
- **When** The reporter submits its draft on its own, and saving a report fails
- **Then** The product team is notified that a submission failed, and when

**30.12 · Success · The product team notified of a failed submission with other drafts**
- **Given** Every required report field filled in for All EHF C2 Node Systems of 4 SOPS
- **When** The reporter submits it with Endurance Mission's draft at once, and saving a report fails
- **Then** The product team is notified that a submission failed, and when

**30.3 · Failure · No notification when a future time of incident is refused on its own**
- **Given** The time of incident is later than now
- **When** The reporter records a status change on its own, and it is refused (see case 10.2)
- **Then** The product team is not notified

**30.16 · Failure · No notification when a future time of incident is refused in one go**
- **Given** The time of incident is later than now
- **When** The reporter records a status change and submits its report in one go, and it is refused (see case 28.10)
- **Then** The product team is not notified

**30.7 · Failure · No notification when recording and submitting in one go fails**
- **Given** Every required report field filled in for All EHF C2 Node Systems and Endurance Mission of 4 SOPS, and a time of incident in the past
- **When** The reporter records both and submits their reports in one go, and saving a report fails
- **Then** The product team is not notified

**Done when**
- Each case of 30.1, 30.3, 30.7, 30.12 and 30.16 has an automated test that cites its ID. Each test fails against a stub and passes against the product. Epic 28's case 28.10, *in one go refused with a time of incident in the future*, still passes.
- In Secret production, on the test squad, a reporter records two reportables and submits their reports in one go with a time of incident in the future. The product refuses them, and the product team gets no notification.

---

## Item 119 — Get a status email with no ETRO line when my report is at FMC

**Epic** Epic 43 — Send my report by email without retyping it · **Kind** Delivery · **For** unit reporter · **Covers** 43.9 · **Blocked by** nothing

**As a** unit reporter, **I want** the status email drafted from a report at FMC to leave out the ETRO line, **so that** I can send it as drafted, without deleting a line that means nothing.

**Context**
This is a defect. A reporter drafts a status email from a submitted report, and the product opens it in Notepad (see Epic 43). A report at FMC has no ETRO, because the field isn't shown (see Epic 1's case 1.7, *no ETRO field at FMC*). On 21 October 2026, Yi Liu compared the product team's manual regression cards with the spec. While doing this, Yi drafted status emails from three reports on the test squad. The email from the report at FMC ended with "ETRO: undefined". That is the product's empty value, shown as text. The two emails from reports at NMC were right. The status email already leaves out the Threat Determination line when the report has none. The ETRO line now follows the same rule. Epic 43 says so. Case 43.9 is new and fails today. Cases 43.1 to 43.8 already pass.

**We ship**
- When the report has no ETRO, its status email has no ETRO line. Every other line is unchanged.
- When the report has an ETRO, including one the reporter chose as unknown, the ETRO line shows it as today.
- Nothing is published or sent, as today.
- We build it with Warp Core's low-code tools, because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- We do nothing yet about what the ETRO field holds or about the ETRO Time field, because the spec doesn't describe them. The product team is settling this with the regression cards.

**Test cases**
Copied from Epic 43 in test-cases.csv. Make any change there first.

**43.9 · Empty · A status email without an ETRO**
- **Given** 4 SOPS published a report of All EHF C2 Node Systems at FMC, so it has no ETRO
- **When** The reporter drafts an email from it
- **Then** The status email has no ETRO line. It ends with the impact

**Done when**
- An automated test for case 43.9, citing its ID, fails against a stub and passes against the product. Cases 43.1 to 43.8 still pass.
- On the test squad in Secret production, a reporter drafts a status email from a report at FMC and one at NMC. The first has no ETRO line, and the second shows its ETRO.

---

## Item 120 — See which tab of my unit's reports I'm reading

**Epic** Epic 5 — Look back at what was reported · **Kind** Delivery · **For** unit reporter · **Covers** 5.8 · **Blocked by** nothing

**As a** unit reporter, **I want** the *Reportable Events* panel to mark the tab I have open, **so that** I can tell at a glance whether I'm reading drafts, submitted reports or dismissed drafts.

**Context**
This is a defect. On the unit page, the *Reportable Events* panel has three tabs: *Unreported* for the unit's drafts, *Reported* for its history, and *Dismissed* for its dismissed drafts (see Epic 5, and Epic 7, *Hold a status change until it's confirmed*). On 21 October 2026, Yi Liu compared the product team's manual regression cards with the spec. While doing this, Yi saw that the panel shows all three tabs the same way, whichever is open. Only the panel's title stands out. So the reporter can't tell which tab they are reading except from the reports in it. Epic 5 now says the panel marks the open tab. Case 5.8 is new and fails today.

**We ship**
- On every unit page, the *Reportable Events* panel marks the open tab, and only that one. The mark moves when the reporter opens another tab.
- The tabs, their names and what each lists are unchanged.
- We build it with Warp Core's low-code tools, because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- Which tab opens first when the page loads: nothing, because neither Epic 5 nor Epic 7 says.

**Test cases**
Copied from Epic 5 in test-cases.csv. Make any change there first.

**5.8 · Success · The open history tab is marked**
- **Given** The reporter has 4 SOPS's page open
- **When** They open the "Unreported", "Reported" and "Dismissed" tabs in turn
- **Then** Each time, the tab they opened is marked as open and the other two are not

**Done when**
- An automated test for case 5.8, citing its ID, fails against a stub and passes against the product. The rest of Epic 5's cases that pass today still pass.
- On the test squad in Secret production, a reporter opens each tab in turn and can tell which one is open.

---

## Item 125 — Get unit permission from my unit administrators, without an old outage notice sending them elsewhere

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Delivery · **For** unit reporter · **Covers** no case: Epic 6 says nothing about the notice, and every test case of Epic 6 still passes, unchanged · **Blocked by** nothing

**As a** unit reporter, **I want** FS2 Self Service to show my unit administrators no notice of an outage that is over, **so that** they add me to my unit's group there, rather than asking someone who has left the team.

**Context**
This is a defect. A unit administrator gives unit permission by adding a member to the unit's group in the shared identity service's self-service portal. That portal is FS2 Self Service, the legacy app the product team runs for it (see Item 124, *Find every copy of the product's apps from one directory*). On 29 October 2026, Yi Liu saw a banner at the top of FS2 Self Service on NIPR Dev. The banner says the panel is having an outage. It asks unit administrators to email or phone a named contact with the names to add to their unit. The outage is over, and the contact no longer works with the product team. So a unit administrator who reads the banner may not use the panel. Their request then goes to someone who won't act on it. Meanwhile the member can't change their unit's data. Nobody has yet checked which other copies of FS2 Self Service show the banner. This item removes it from every copy, on every network and in every environment.

**We ship**
- No copy of FS2 Self Service shows the outage banner, on NIPR, SIPR or JWICS, in Dev, Staging or Prod.
- Nothing else on the page changes. Unit administrators add and remove members as today.
- We remove it with Warp Core's low-code tools, because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- A way to post and take down notices on the product's apps: nothing asks for it.
- Listing every copy of FS2 Self Service: Item 124.

**Test cases**
None of its own, because the spec says nothing about the banner. Every test case of Epic 6 still passes, unchanged.

**Done when**
- Every test case of Epic 6 still passes, unchanged.
- In every copy of FS2 Self Service, on each network and in each environment, a member of the product team opens the panel and sees no outage banner. A unit administrator can still add a member to their unit's group.

---

## Item 141 — See which view of my unit's reportables I'm in

**Epic** Epic 28 — Report an incident's status changes together · **Kind** Delivery · **For** unit reporter · **Covers** 28.11 · **Blocked by** nothing

**As a** unit reporter, **I want** the unit page to mark which view of its reportables I have open, **so that** I know whether I can select several reportables before I start.

**Context**
This is a defect. On a unit with multiselect enabled, the unit page offers two views of its reportables, *Card View* and *Multi Select*. Only *Multi Select* lets the reporter select several reportables or drafts (see Epic 28). On 9 December 2026, Yi Liu saw that the two buttons look the same whichever view is open. So the reporter can tell which view they are in only from the reportables below the buttons. Epic 28 now says the page marks the open view. Case 28.11 is new and fails today. The same fault on the history tabs is Item 120, *See which tab of my unit's reports I'm reading*.

**We ship**
- On every unit page with multiselect enabled, the page marks the open view, *Card View* or *Multi Select*, and only that one. The mark moves when the reporter switches view.
- The views, their names and what each shows are unchanged. A unit without multiselect enabled still shows *Card View* only.
- We build it with Warp Core's low-code tools, because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- Which view opens first when the page loads: nothing, because Epic 28 doesn't say.

**Test cases**
Copied from Epic 28 in test-cases.csv. Make any change there first. Unless a case says otherwise, every case of Epic 28 assumes that Unit A has multiselect enabled and the reporter is in the Multi Select view.

**28.11 · Success · The open reportables view is marked**
- **Given** The reporter has 4 SOPS's page open in Card View
- **When** They switch to Multi Select, then back to Card View
- **Then** Each time, the view they switched to is marked as open and the other is not

**Done when**
- An automated test for case 28.11, citing its ID, fails against a stub and passes against the product. The rest of Epic 28's cases that pass today still pass.
- On the test squad in Secret production, a reporter switches between the two views and can tell which one is open.

---

## Item 118 — Get the right working status back when I dismiss a draft with a revert

**Epic** Epic 7 — Hold a status change until it's confirmed · **Kind** Delivery · **For** unit reporter · **Covers** 7.13, 7.17 · **Blocked by** nothing

**As a** unit reporter, **I want** a dismissal with a revert to leave my reportable at the status of the draft still waiting, **so that** the unit page and my job aid show the status I actually recorded.

**Context**
This is a defect. When a reporter dismisses a draft, they choose whether to revert the status (see Epic 7). With a revert, the dismissed status change should stop counting toward the reportable's working status. The working status should then come from the latest status change left. On 21 October 2026, Yi Liu tested this in the product while comparing the product team's manual regression cards with the spec. With one draft waiting, a revert works. With two, it doesn't. The reporter recorded NMC, then PMC with a later time of incident. Dismissing the NMC draft with a revert left the working status at FMC, the reported status, not PMC. Dismissing the PMC draft instead also left it at FMC, not NMC. So the revert sets the working status to the reported status and ignores any draft still waiting. The product warns of this beside the choice: "If multiple status changes happen on the same object, there may be discrepancies." A job aid counts the working status (see Epic 44, *See the status my job aid gives a reportable*). So a reportable that depends on it may get the wrong calculated status. Nobody has checked that yet. To repair the working status, reporters record the right status and dismiss it without a revert. Epic 7 now says what the revert does, and the glossary defines *Working status*. Cases 7.11, 7.12, 7.14 and 7.15 already pass. Case 7.13 is new and fails today. Item 103, *Invalidate a report whose status change was wrong*, uses the same rule when a report is invalidated.

**We ship**
- When a reporter dismisses a draft with a revert, its status change no longer counts toward the reportable's working status. The working status comes from the status change left with the latest time of incident, whether its report is a draft or submitted. On a tie, the one recorded later wins.
- This holds whichever draft is dismissed, and when several drafts are dismissed at once.
- A dismissal without a revert, and the reported status, work as they do today.
- Nothing is published. No field is added to, removed from or renamed in the published dataset.
- We build it with Warp Core's low-code tools where the cause allows. If the fix needs code, the item's result says so. This is because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- Taking an invalidated report's status change out of the working status: Item 103.
- The wording of the warning beside the revert choice: nothing, because neither Epic 7 nor the glossary describes it.

**Test cases**
Copied from Epic 7 in test-cases.csv. Make any change there first.

**7.13 · Reverted · Reverting the NMC draft of two leaves the PMC draft's status**
- **Given** All EHF C2 Node Systems of 4 SOPS has a reported status of FMC. The reporter records a status change to NMC, then one to PMC with a later time of incident, and both drafts wait
- **When** The reporter dismisses the NMC draft with a revert
- **Then** All EHF C2 Node Systems' working status is PMC, that of the draft still waiting. Its reported status stays FMC

**7.17 · Reverted · Reverting the PMC draft of two leaves the NMC draft's status**
- **Given** All EHF C2 Node Systems of 4 SOPS has a reported status of FMC. The reporter records a status change to NMC, then one to PMC with a later time of incident, and both drafts wait
- **When** The reporter dismisses the PMC draft with a revert
- **Then** All EHF C2 Node Systems' working status is NMC, that of the draft still waiting. Its reported status stays FMC

**Done when**
- Cases 7.13 and 7.17 each have an automated test that cites the case ID. Each test fails against a stub and passes against the product. Cases 7.7 to 7.12, 7.14 to 7.16, 7.18 and 7.19 still pass.
- The item's result records the rule the revert followed before the fix.
- On the test squad in Secret production, a reporter repeats Yi Liu's test in both orders. Each time, the working status is that of the draft still waiting. If a reportable with a job aid depends on the one tested, its calculated status follows.

---

## Item 144 — Switch between the Training and Operations installations, offered only the one I'm not on

**Epic** Epic 42 — Train on the product before I report for real · **Kind** Delivery · **For** unit reporter · **Covers** 42.1 to 42.9, changed, and 42.10 to 42.13, new · **Blocked by** nothing

**As a** unit reporter, **I want** to switch between the Training and Operations installations, offered only the one I'm not on, **so that** I can train, and then report my unit's real status, without a wasted click or a window I can't close.

**Context**
Today the product is one installation with two modes, training mode and operations mode. Every read and write checks the mode, so training reports stay in the training dataset and real reports go to the private and published datasets. A reporter changes mode from a selector that offers both modes, including the one they are already in. Choosing that one does nothing, so it only wastes clicks. A confirmation window then names the mode they are about to enter. On 15 October 2026 the product team found a defect. When a reporter tries to change mode, a window about [FS2] Squadron opens. They can't close it or change anything in it, so they stay in the mode they were in. Nobody knows yet what opens it. The product's data is part way through moving units from a legacy squadron type, [FS] Squadron, to a new one, [FS2] Squadron (see Item 100, *Get my joining unit's changes made from one squadron type*). So the change may ask for a squadron it can't find. Item 108 was to fix that defect, and this item replaces it.

The product team wants simpler code and data, so it can build and test changes faster. So this slice replaces the two modes with two installations in Warp Core Secret. The Training installation holds only the training dataset. The Operations installation holds the private and published datasets. Then nothing in the product needs to check the mode. Yi Liu watched Capt Lancaster of 10 SOPS switch between training and operations without help, and the flow was intuitive to them. So the switch keeps its flow. It drops only the choice of the installation the reporter is already on. Epic 42's *Output* and the glossary now describe the two installations and the installation switcher. Cases 42.1 to 42.9 now name installations instead of modes, and cases 42.10 to 42.12 are new.

**We ship**
- Two installations of the product in Warp Core Secret production, each with its own apps and data. The Operations installation saves what a reporter records and submits in the private dataset. It publishes it to the published dataset, as today. The Training installation saves it only in the training dataset and publishes nothing.
- The Training installation keeps the training dataset as it is. So the drafts and reports that reporters recorded and submitted in training mode are there on the Training installation.
- The modes are removed. No read or write in the product checks a mode to choose its data, because each installation reads and writes only its own.
- An installation switcher on both installations, where the mode selector is today. It names the other installation, Training or Operations, and offers Cancel. It never offers the installation the reporter is already on.
- Choosing the other installation switches the reporter to it. Cancel closes the switcher and leaves them on the installation they were on. Clicking outside the switcher doesn't close it.
- During the switch, no window opens that the reporter can't close. This holds for every unit in the product, whether it is kept as [FS] Squadron and [FS2] Squadron or only as [FS2] Squadron.
- Unit permission and classification work on both installations as they do today (see Epic 6, *Change only the units I have permission for*, and Epic 9, *Show each reportable only to people cleared for it*).
- Nothing is published from the Training installation. No field is added to, removed from or renamed in the published dataset, and every subscriber reads as before.
- Built with Warp Core's low-code tools where the cause allows. If anything needs code, the item's result says so, because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- A switcher on a copy of the product that is neither installation, such as the NIPR copy or Secret staging: nothing.
- Moving the rest of the product off [FS] Squadron: Item 100.

**Test cases**
Copied from Epic 42 in test-cases.csv. Make any change there first.

**42.1 · Success · A training report stays in the training dataset**
- **Given** A reporter on the Training installation, on 4 SOPS's page, and every required report field filled in for All EHF C2 Node Systems
- **When** They record a status change for All EHF C2 Node Systems to NMC and submit its report
- **Then** The report is in the training dataset, with the reporter as status changed by and submitted by. It is not in the private or published dataset, and All EHF C2 Node Systems' reported status in the published dataset is unchanged

**42.2 · Success · Reporters on the Training installation share drafts**
- **Given** Reporter 1 and Reporter 2 are both on the Training installation, and Reporter 1 has recorded a status change for All EHF C2 Node Systems of 4 SOPS
- **When** Reporter 2 opens 4 SOPS's page on the Training installation, once while Reporter 1 is still working and once after Reporter 1 has signed out
- **Then** Both times Reporter 2 sees Reporter 1's draft for All EHF C2 Node Systems

**42.3 · Success · An operations report stays out of the training dataset**
- **Given** A reporter on the Operations installation, on 4 SOPS's page, and every required report field filled in for All EHF C2 Node Systems
- **When** They record a status change for All EHF C2 Node Systems to NMC and submit its report
- **Then** The report is in the private and published datasets, as Epic 1, "Report once, reach every subscriber", says, and not in the training dataset

**42.4 · Failure · A training draft can't be submitted on the Operations installation**
- **Given** A reporter has a draft for All EHF C2 Node Systems of 4 SOPS on the Training installation
- **When** They open 4 SOPS's page on the Operations installation
- **Then** The training draft is not offered there, so it can't be submitted to the published dataset

**42.5 · Empty · The Training installation shows none of the unit's real reports**
- **Given** The training dataset holds nothing for 4 SOPS, and 4 SOPS has published reports on the Operations installation
- **When** A reporter opens 4 SOPS's page on the Training installation
- **Then** No drafts or reports are offered, and none of 4 SOPS's published reports appear

**42.6 · In progress · A training draft survives signing out**
- **Given** A reporter has recorded a status change for All EHF C2 Node Systems of 4 SOPS on the Training installation and not submitted its draft
- **When** They sign out, sign back in and open 4 SOPS's page on the Training installation
- **Then** The draft is still there, unsubmitted, and nothing for it is in the private or published dataset

**42.7 · Reverted · Switching back to Operations hides training reports**
- **Given** A reporter has submitted reports for 4 SOPS on the Training installation
- **When** They switch to the Operations installation and open 4 SOPS's page, then switch back to the Training installation and open it again
- **Then** On the Operations installation they see only 4 SOPS's operations drafts and published reports. Back on the Training installation, their training reports are still there

**42.8 · Success · Switching from Operations to Training and back takes effect**
- **Given** A reporter on 4 SOPS's page, on the Operations installation
- **When** They open the installation switcher and choose the other installation, then switch back the same way
- **Then** Each time, the switcher names the installation they are about to switch to, and the switch takes effect: they are on the installation they chose. No window is left open that they can't close

**42.13 · Success · Switching from Training to Operations and back takes effect**
- **Given** A reporter on 4 SOPS's page, on the Training installation
- **When** They open the installation switcher and choose the other installation, then switch back the same way
- **Then** Each time, the switcher names the installation they are about to switch to, and the switch takes effect: they are on the installation they chose. No window is left open that they can't close

**42.9 · Reverted · A cancelled switch keeps the Operations installation**
- **Given** A reporter on 4 SOPS's page, on the Operations installation
- **When** They open the installation switcher, click outside it, then choose Cancel
- **Then** Clicking outside leaves the switcher open. Cancel closes it, and they stay on the Operations installation, on 4 SOPS's page

**42.10 · Failure · The switcher on Operations offers only Training**
- **Given** A reporter on 4 SOPS's page, on the Operations installation
- **When** They open the installation switcher
- **Then** It offers only the Training installation and Cancel. The Operations installation is not offered, so they can't choose it

**42.11 · Reverted · A cancelled switch keeps the Training installation**
- **Given** A reporter on 4 SOPS's page, on the Training installation
- **When** They open the installation switcher, click outside it, then choose Cancel
- **Then** Clicking outside leaves the switcher open. Cancel closes it, and they stay on the Training installation, on 4 SOPS's page

**42.12 · Failure · The switcher on Training offers only Operations**
- **Given** A reporter on 4 SOPS's page, on the Training installation
- **When** They open the installation switcher
- **Then** It offers only the Operations installation and Cancel. The Training installation is not offered, so they can't choose it

**Done when**
- Each case from 42.1 to 42.13 has an automated test that cites its ID. Each new or changed test fails against a stub and passes against the product.
- No read or write in the product checks a mode. Only the Training installation reads and writes the training dataset. Only the Operations installation reads and writes the private and published datasets.
- The item's result records what opened the [FS2] Squadron window, or that the switch no longer opens it, and which units it affected.
- In Secret production, the drafts and reports that were in the training dataset before the change are on the Training installation.
- In Secret production, a reporter switches from the Operations installation to the Training installation and back, on a unit kept as both squadron types and on the test squad. Each switch takes effect, the switcher never offers the installation they are on, and no window is left open.
- In Secret production, a status change recorded and submitted on the test squad on the Operations installation reaches the published dataset once.
- The product team's manual regression card *Switching Modes* matches cases 42.8 to 42.12.
- The directory of the product's apps in Warp Core on NIPR lists both installations (see Epic 26, *Get the problems I report fixed after handoff*).

---

## Item 138 — Report an earlier time of incident without a popup, and see why my statuses are what they are

**Epic** Epic 10 — Record a status change · **Kind** Delivery · **For** unit reporter · **Covers** 10.5–10.6, 10.8–10.10 · **Blocked by** nothing

**As a** unit reporter, **I want** to report a status change without a popup, even when its time of incident is earlier than an existing report's, and to see on the form what commands receive, **so that** nothing stands between me and the command, and I understand why the unit page shows the statuses it does.

**Context**
This is a defect. A reporter may submit a report whose time of incident is earlier than another report's for the same reportable. The product then shows a popup before the report goes through. The product team has seen the popup show when it shouldn't, and couldn't repeat it. Neither spec.md nor this backlog describes the popup. So nobody knows its trigger, and no test covers it. What it warns about isn't a problem. The reported status already comes from the valid report with the latest time of incident, and the product keeps every earlier report (see *Reported status* in spec.md's glossary). So this slice removes the popup and puts one line of copy on each form instead. The copy explains what commands receive. It also helps the reporter understand why the unit page's *Status* and *Reported Status* differ. Today the form to submit a draft's report doesn't show the time of incident. The time shows only in the details below the form, after Submit. So this slice adds it to the form, read-only, beside the reportable and status. That form and the form to record and submit in one go both mark the reportable as required, though the reporter can't change it. This slice removes that mark. Items 103 and 128 put the same copy, with "among valid reports" added, where a reporter confirms an invalidation.

**We ship**
- No popup shows when a reporter records a status change, submits a draft's report, or records and submits in one go. This holds for one report or several, whatever the time of incident. Recording and submitting otherwise work as today.
- On all three forms, this copy shows under the time of incident: "Commands see the status with the latest time of incident. Earlier reports are kept as history." The first sentence uses the labels' weight. The second uses the form's muted helper text. The copy has no icon, box or colour. It lines up on the left with the field's label and input. It shows whatever time of incident the reporter chooses.
- The copy is the time of incident parameter's description on each form's Action. So the team changes it there and nowhere else.
- The form to submit a draft's report shows the time of incident read-only, after the reportable and status, with the copy under it. Reporters also use this form to submit several drafts at once.
- On the form to submit a draft's report, the reportable, status and time of incident aren't marked as required. On the form to record and submit in one go, the reportable isn't.
- The way the product works out the reported status and working status doesn't change.
- Only a user with unit permission for the unit may record or submit, as today (see Epic 6, *Change only the units I have permission for*).
- Built with Warp Core's low-code tools: the Actions' parameter descriptions and settings.

**Out of scope**
- The copy where a reporter confirms an invalidation: Items 103 and 128.
- Copy on the unit page, beside *Status* or *Reported Status*: nothing, because the copy stays on the forms, where the reporter chooses the time of incident.
- Telling reporters in What's new that the popup is gone: nothing, unless the product owner asks for it.

**Test cases**
Copied from Epic 10 in test-cases.csv. Make any change there first.

**10.5 · Success · An earlier time of incident is accepted without interruption when submitted on its own**
- **Given** All EHF C2 Node Systems of 4 SOPS has a published report at NMC with a time of incident of 10:00
- **When** The reporter records All EHF C2 Node Systems at PMC with a time of incident of 09:00, then submits its report on its own
- **Then** Recording and submitting go ahead without interruption. The PMC report is published, and All EHF C2 Node Systems' reported status stays NMC

**10.8 · Success · An earlier time of incident is accepted without interruption in one go**
- **Given** All EHF C2 Node Systems of 4 SOPS has a published report at NMC with a time of incident of 10:00
- **When** The reporter records All EHF C2 Node Systems at PMC with a time of incident of 09:00 and submits its report in one go
- **Then** Recording and submitting go ahead without interruption. The PMC report is published, and All EHF C2 Node Systems' reported status stays NMC

**10.6 · In progress · The form to record explains that the latest time of incident wins**
- **Given** The reporter has opened the form to record a status change
- **When** The form is shown
- **Then** "Commands see the status with the latest time of incident. Earlier reports are kept as history." shows under the time of incident

**10.9 · In progress · The form to submit a draft explains that the latest time of incident wins**
- **Given** The reporter has opened the form to submit a draft's report
- **When** The form is shown
- **Then** "Commands see the status with the latest time of incident. Earlier reports are kept as history." shows under the time of incident. The reportable, status and time of incident show read-only, and none of them is marked as required

**10.10 · In progress · The form to record and submit in one go explains that the latest time of incident wins**
- **Given** The reporter has opened the form to record and submit in one go
- **When** The form is shown
- **Then** "Commands see the status with the latest time of incident. Earlier reports are kept as history." shows under the time of incident

**Done when**
- Each case above has an automated test that cites its ID. Each test fails against a stub and passes against the product.
- In Secret production, on the test squad, a reporter submits a report with an earlier time of incident than an existing one, on each of the three forms. No popup shows. Each form shows the copy under the time of incident.

---

## Item 103 — Invalidate a report whose status change was wrong

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **For** unit reporter · **Covers** 11.1–11.11 and 11.21; Epic 5's case 5.6, *an invalidated report stays in the history, marked invalid*; and Epic 12's case 12.2, *the invalidation is listed as the latest version* · **Blocked by** Item 118, *Get the right working status back when I dismiss a draft with a revert*

**As a** unit reporter, **I want** to invalidate a published report whose reportable, status or time of incident is wrong, **so that** subscribers stop acting on a status that was never true.

**Context**
spec.md described invalidation as delivered, but the product has never had it. Today a reporter fixes a wrong status by recording the right one with the same time of incident. Since 29 October 2026, the reported status comes from that report (see Epic 8's cases 8.10, 8.12 and 8.13, *the status change recorded later gives the reported status*). But the wrong report still reads as valid in the published reports. A reporter can't fix a wrong reportable at all. Nor can they fix a time of incident that is later than the real one. Epics 5 and 12 in spec.md already say how an invalidated report shows in the unit's history and versions. So this slice builds those too. Epic 6, *Change only the units I have permission for*, doesn't cover invalidating, because it describes what is built. Instead, Epic 11's cases 11.9 and 11.10 say who may invalidate a report. The product controls what goes into the published dataset, so it leaves an invalidated report out there. The published dataset gains no field, and subscribers' products and the OPSCAP dashboard, which read it, leave the report out with no change of their own. So the dashboard needs only a regression test (case 11.8). This slice builds all of Epic 11 except invalidating with a replacement. Item 128, *Invalidate a wrong report and submit its replacement in one step*, builds the replacement. Epic 21, *Say why I invalidated a report*, covers giving a reason for invalidating.

**We ship**
- On the unit page, each published report offers an option to invalidate it. Only a user with unit permission for the unit gets this option. The product checks that permission with the shared identity service, as it does for every change (see Epic 6, *Change only the units I have permission for*). The product refuses an invalidation sent without that permission.
- The reporter confirms before the invalidation takes effect. If they cancel, the product saves and publishes nothing.
- The confirmation says why the reported status will change: "Commands see the status with the latest time of incident among valid reports. Earlier reports are kept as history."
- Invalidating saves a last version of the report, marked invalid, in the private dataset. Every earlier version stays unchanged there. The invalid version is a version like any other, so it keeps the report's classification (see Epic 9, *Show each reportable only to people cleared for it*).
- In the same step, the published dataset leaves out every version of the invalidated report (see Epic 1, *Report once, reach every subscriber*). The published dataset gains no field, so subscribers have nothing new to build on.
- An invalidated report no longer counts toward reported status, on the unit page or in the published reportables. The reportable's reported status comes from its remaining valid reports, using the rule in Epic 8's cases 8.10, 8.12 and 8.13. If none are left, its reported status is FMC.
- The invalidated report's status change no longer counts toward the reportable's working status. So the working status comes from the latest status change left. Item 118, *Get the right working status back when I dismiss a draft with a revert*, fixes the same rule for a dismissal.
- An invalidated report offers no correction and no second invalidation. It can't be restored.
- The unit's history keeps an invalidated report listed, marked invalid (see Epic 5, *Look back at what was reported*). Its versions list the invalidation first, as the latest version (see Epic 12, *See every version of a report*).
- Built with Warp Core's low-code tools: an Action saves the invalid version.

**Out of scope**
- A reason for invalidating: Epic 21.
- Invalidating a report and submitting its replacement in one step: Item 128.
- Changing the OPSCAP dashboard or subscribers' own products: nothing, because they read the published dataset, which leaves invalidated reports out. This slice regression-tests the dashboard.
- Notifying the product team when invalidating fails: nothing, because Epic 30, *Get a failed submission fixed without reporting it*, doesn't monitor it.
- An end-to-end test of invalidating: nothing, because Epic 34, *Get changes to the product without waiting on manual testing*, doesn't cover it.

**Test cases**
Copied from Epics 11, 5 and 12 in test-cases.csv. Make any change there first.

**11.1 · Success · Invalidate a report made against the wrong system**
- **Given** 4 SOPS published All EHF C2 Node Systems at NMC, but it was Endurance Mission that changed. All EHF C2 Node Systems' previous report was FMC
- **When** The reporter invalidates the All EHF C2 Node Systems report, then records and submits a status change of Endurance Mission to NMC
- **Then** All EHF C2 Node Systems' reported status is FMC again and Endurance Mission's is NMC. The invalidated report stays on the unit page, marked invalid, and is gone from the published reports

**11.2 · Success · Invalidate a report with the wrong time of incident**
- **Given** 4 SOPS published All EHF C2 Node Systems at NMC with a time of incident later than the real one
- **When** The reporter invalidates it, then records and submits a status change of All EHF C2 Node Systems to NMC with the right time of incident
- **Then** All EHF C2 Node Systems' reported status comes from the new report, although its time of incident is earlier than the invalidated one's

**11.3 · Success · Invalidate a report with the wrong status**
- **Given** 4 SOPS published All EHF C2 Node Systems at NMC, but it was really at PMC
- **When** The reporter invalidates it, then records and submits a status change of All EHF C2 Node Systems to PMC with the same time of incident
- **Then** All EHF C2 Node Systems' reported status is PMC. The NMC report stays on the unit page, marked invalid, and is gone from the published reports

**11.4 · Reverted · A cancelled invalidation on its own saves nothing**
- **Given** The reporter has chosen to invalidate a report on its own, but not confirmed
- **When** They cancel
- **Then** Nothing is saved or published, and the report still counts toward reported status

**11.5 · Failure · An invalidated report cannot be corrected**
- **Given** A report has been invalidated
- **When** The reporter tries to correct it
- **Then** Correcting is not offered, and the report is unchanged

**11.21 · Failure · An invalidated report cannot be invalidated again**
- **Given** A report has been invalidated
- **When** The reporter tries to invalidate it again
- **Then** Invalidating is not offered, and the report is unchanged

**11.6 · Empty · A reportable whose only report is invalidated returns to FMC**
- **Given** System 8 of Unit A has no valid report. The reporter publishes it at NMC, then invalidates that report
- **When** Its reported status is worked out
- **Then** System 8's reported status is FMC, and nothing shows the invalidated NMC as current

**11.7 · In progress · Subscribers never see an invalidated report's versions**
- **Given** The reporter has invalidated a report but not yet submitted the right status change
- **When** A subscriber reads the published dataset
- **Then** No version of the invalidated report is there, and the reportable's reported status comes from its remaining valid reports

**11.8 · Success · The OPSCAP dashboard drops an invalidated report**
- **Given** 4 SOPS published All EHF C2 Node Systems at FMC, then at NMC, and the NMC report has been invalidated
- **When** A reader opens the Delta 8 tab of the OPSCAP dashboard
- **Then** It shows All EHF C2 Node Systems at FMC, and does not show the NMC report

**5.6 · Success · An invalidated report stays in the history, marked invalid**
- **Given** A reporter has invalidated one of 4 SOPS's reports
- **When** The reporter opens 4 SOPS's history
- **Then** The report is still listed, marked invalid

**12.2 · Success · The invalidation is listed as the latest version**
- **Given** A report in 4 SOPS's history has been invalidated
- **When** The reporter selects it
- **Then** The invalidation is listed first, as the latest version, with every earlier version below it

**11.9 · Success · An invalidation is recorded with the user and when**
- **Given** The user has unit permission for 4 SOPS, and 4 SOPS has a published report
- **When** They invalidate it on 4 SOPS's page
- **Then** The invalidation is allowed, and recorded with the user who made it and when they made it

**11.10 · Failure · Invalidation refused without unit permission**
- **Given** The user has unit permission for 4 SOPS only, and Unit B has a published report
- **When** They open Unit B's page, then send an invalidation of that report anyway, without the page's UI
- **Then** Unit B's page offers no option to invalidate. The product checks unit permission when the invalidation is made and refuses it. The report is unchanged and still counts toward reported status

**11.11 · Success · Invalidating restores the working status**
- **Given** All EHF C2 Node Systems of 4 SOPS is at FMC. The reporter publishes it at NMC with a time of incident a few minutes ago, so its working status and reported status are both NMC
- **When** The reporter invalidates the NMC report
- **Then** Its working status and reported status are both FMC

**Done when**
- Each case above has an automated test that cites its ID. Each test fails against a stub and passes against the product.
- Before release, the product team counts the reports that a later report replaced for the same reportable and time of incident. The team counts over a period as long as the sample period. That count is 11.V1's baseline.
- In Secret production, on the test squad, a reporter invalidates a report. The report shows as marked invalid in the unit's history and in its versions, and is gone from the published reports. The reportable's reported status comes from its remaining valid reports.
- On Warp Core Secret and on Warp Core Top Secret, no tab or subtab of the OPSCAP dashboard shows the invalidated report, and each reportable shows its reported status. Epic 8's cases 8.11 and 8.16, *the OPSCAP dashboard lists a corrected report once, at its latest version*, still pass.

---

## Item 128 — Invalidate a wrong report and submit its replacement in one step

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **For** unit reporter · **Covers** 11.12–11.14, 11.16, 11.19, 11.20 and 11.22 · **Blocked by** Item 103, *Invalidate a report whose status change was wrong*

**As a** unit reporter, **I want** to invalidate a wrong report and submit the right one in one step, **so that** subscribers never see my reportable fall back to an earlier status in between.

**Context**
Item 103 builds invalidation on its own. After it, a reporter fixes a wrong report in two steps: they invalidate it, then record the right status change and submit its report. Between the two steps, the reportable's reported status falls back to its latest valid report. Every subscriber sees that earlier status. It may show a capability as available when it is not. Today, reporters fix a wrong status by submitting a report with the same time of incident. So the new report replaces the wrong status as soon as it arrives (see Epic 8's cases 8.10, 8.12 and 8.13, *the status change recorded later gives the reported status*). Invalidating first would add a gap that today's fix doesn't have. This slice closes that gap. Invalidating on its own stays for a status change that never happened, because then the earlier status is the right one. As in Item 103, the published dataset leaves out every report invalidated here. So the OPSCAP dashboard leaves it out too.

**We ship**
- Wherever the unit page offers to invalidate a published report, it also offers to invalidate it with a replacement. Only a user with unit permission for the unit gets this option. The product checks that permission on the change itself and refuses a change sent without it (see Epic 6, *Change only the units I have permission for*).
- The reporter records the replacement's status change and fills in its report fields, as when reporting in one go (see Epic 28, *Report an incident's status changes together*). The replacement's reportable, status and time of incident may differ from the wrong report's. The time of incident cannot be in the future, and every required report field must be filled in.
- The reporter confirms before the change takes effect. Cancelling saves and publishes nothing.
- The confirmation shows the same copy as Item 103's: "Commands see the status with the latest time of incident among valid reports. Earlier reports are kept as history."
- When the reporter confirms, the product saves the invalid version of the wrong report, as Item 103 does. It also saves the replacement's status change and first version, as reporting in one go does. It publishes both in the same step, so the published reportables go straight from the wrong report's status to the replacement's. If either can't be saved or published, neither is, and the wrong report stays valid.
- Working status and reported status come from the replacement, by the rules Item 103 follows for an invalidated report.
- Built with Warp Core's low-code tools: Item 103's Action, extended to record and submit the replacement.

**Out of scope**
- Invalidation on its own, and the field that marks it: Item 103.
- Starting the replacement's fields from the wrong report's: Item 137, *Start a replacement from the wrong report, changing only what was wrong*.
- Replacing several reports at once: nothing, because Epic 11 invalidates one report at a time.
- Notifying the product team when invalidating with a replacement fails: nothing, because Epic 30, *Get a failed submission fixed without reporting it*, doesn't monitor invalidating.
- An end-to-end test of invalidating with a replacement: nothing, because Epic 34, *Get changes to the product without waiting on manual testing*, doesn't cover invalidating.

**Test cases**
Copied from Epic 11 in test-cases.csv. Make any change there first.

**11.12 · Success · Invalidated with a replacement in one step**
- **Given** All EHF C2 Node Systems of 4 SOPS is at FMC. The reporter publishes it at NMC with a time of incident a few minutes ago, but it was really at PMC
- **When** The reporter invalidates the NMC report and, in the same step, records All EHF C2 Node Systems at PMC with the same time of incident and submits its report
- **Then** The invalid version and the PMC report are published together. The reported status of All EHF C2 Node Systems goes from NMC to PMC without ever being FMC, and its working status is PMC

**11.13 · Success · Invalidate and report the right system in one step**
- **Given** All EHF C2 Node Systems and Endurance Mission of 4 SOPS are at FMC. Endurance Mission changes to NMC, but the reporter publishes All EHF C2 Node Systems at NMC instead, with a time of incident a few minutes ago
- **When** The reporter invalidates the All EHF C2 Node Systems report and, in the same step, records Endurance Mission at NMC and submits its report
- **Then** Both are published together. The reported status of All EHF C2 Node Systems is FMC and of Endurance Mission is NMC

**11.14 · Failure · A replacement with an empty status reason leaves the report valid**
- **Given** 4 SOPS has a published report of All EHF C2 Node Systems at NMC
- **When** The reporter invalidates it with a replacement whose status reason is empty
- **Then** Nothing is saved or published. The NMC report is not invalidated and still counts toward reported status

**11.19 · Failure · A replacement with a future time of incident leaves the report valid**
- **Given** 4 SOPS has a published report of All EHF C2 Node Systems at NMC
- **When** The reporter invalidates it with a replacement whose time of incident is in the future
- **Then** Nothing is saved or published. The NMC report is not invalidated and still counts toward reported status

**11.20 · Failure · A replacement by a user without unit permission leaves the report valid**
- **Given** 4 SOPS has a published report of All EHF C2 Node Systems at NMC
- **When** A user without unit permission for 4 SOPS invalidates it with a replacement
- **Then** Nothing is saved or published. The NMC report is not invalidated and still counts toward reported status

**11.22 · Reverted · A cancelled invalidation with a replacement saves nothing**
- **Given** The reporter has chosen to invalidate a report with a replacement they have filled in, but not confirmed
- **When** They cancel
- **Then** Nothing is saved or published, and the report still counts toward reported status

**11.16 · In progress · Subscribers see the old report while a replacement is filled in**
- **Given** The reporter is filling in a replacement for a report of All EHF C2 Node Systems at NMC and has not confirmed
- **When** A subscriber reads the published dataset
- **Then** The NMC report is still valid and gives All EHF C2 Node Systems' reported status. Nothing about the replacement is published

**Done when**
- Each case above has an automated test that cites its ID. Each test fails against a stub and passes against the product.
- In Secret production, on the test squad, a reporter invalidates a report with a replacement. The published reportables go from the wrong report's status straight to the replacement's, with no row between them at the earlier status. The invalidated report shows as marked invalid in the unit's history and versions.
- Epic 11's Output says the reporter then records the right status change and submits its report. That stays true for invalidating on its own.

---

## Item 137 — Start a replacement from the wrong report, changing only what was wrong

**Epic** Epic 11 — Invalidate a report whose status change was wrong · **Kind** Delivery · **For** unit reporter · **Covers** 11.17–11.18 · **Blocked by** Item 128, *Invalidate a wrong report and submit its replacement in one step*

**As a** unit reporter, **I want** the replacement to start from the wrong report's values, **so that** I change only what was wrong instead of retyping the whole report during an incident.

**Context**
Item 128 lets a reporter invalidate a wrong report and submit its replacement in one step. Its form starts empty, so the reporter fills in the reportable, status, time of incident and every report field again. A replacement usually differs from the wrong report in one value: the status (see case 11.12), the reportable (see case 11.13) or the time of incident. This slice fills in the form from the wrong report, so the reporter changes only that value. Everything Item 128 checks and publishes stays the same.

**We ship**
- When the reporter chooses to invalidate a report with a replacement, the replacement's form starts with the wrong report's values. These are its reportable, status, time of incident and report fields: the status reason, mission impact, actions taken, ETRO, classification and any optional field it holds.
- The reporter may change any of them before confirming. Item 128's checks still apply when they confirm: the time of incident cannot be in the future, and every required report field must be filled in.
- If the reporter changes the status to FMC, the form hides the ETRO. The replacement is then published with no ETRO, as for any report at FMC (see *Report fields* in spec.md's glossary).
- Only a user with unit permission for the unit gets the form, as in Item 128.
- Built with Warp Core's low-code tools: default values on Item 128's Action.

**Out of scope**
- Invalidating with a replacement, and how the two are saved and published: Item 128.
- Changing the classification to match the new reportable when the reporter changes the reportable: nothing, because the classification starts from the wrong report's. Defaulting a report's classification to its reportable's is Epic 29, *Default my report's classification to its reportable's*.
- Starting a status change from the invalidated report when the reporter records it after invalidating on its own: nothing, because Epic 11 asks for this only on a replacement.

**Test cases**
Copied from Epic 11 in test-cases.csv. Make any change there first.

**11.17 · Success · A replacement starts with the wrong report's values**
- **Given** 4 SOPS published All EHF C2 Node Systems at NMC with a time of incident of 09:00, a status reason, a mission impact, actions taken, an ETRO and a classification
- **When** The reporter chooses to invalidate it with a replacement
- **Then** The replacement shows All EHF C2 Node Systems, NMC, 09:00 and each of the report's field values, ready to change

**11.18 · Success · A replacement at FMC drops the ETRO**
- **Given** 4 SOPS published All EHF C2 Node Systems at NMC with an ETRO, but All EHF C2 Node Systems was really at FMC
- **When** The reporter invalidates it with a replacement, changes only the status to FMC, and confirms
- **Then** The replacement is published at FMC with no ETRO, and every other report field keeps the wrong report's value

**Done when**
- Each case above has an automated test that cites its ID. Each test fails against a stub and passes against the product.
- Item 128's cases 11.12–11.16 still pass.
- On Secret staging, a reporter opens a replacement for a report on the test squad and sees every value from the wrong report. They change one value and confirm. The published replacement differs from the wrong report only in that value.

---

## Item 63 — See my stale drafts above the list

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Probe · **For** unit reporter · **Covers** 27.1–27.9 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** my unit's stale drafts shown above its list of drafts, oldest first, and counted while the list is collapsed, **so that** I submit or dismiss each one instead of losing it under newer drafts.

**Context**
When someone records a status change, the product drafts a report (see Epic 7, *Hold a status change until it's confirmed*). The unit page lists drafts newest first, in a list that can be collapsed. So a draft left waiting sinks under newer ones. The product already records who recorded each status change, who submitted or dismissed each draft, and when (Epic 6's cases 6.1 and 6.11 to 6.13, *each allowed change is recorded with the user and when*). So we can use the product's data to count how long each draft waited, before and after this slice. The product team checked that data for 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. At these units, most of the time a report takes to reach the commands is spent between the draft and its submission. 18 SDS and 15 SPSS Det 1 already submit fairly quickly in total, but most of their time is still spent in that step. So these six units see the view first. The two quick units show whether the view slows a unit that is already quick, or helps it too (see A74, *quick units gain from the stale-draft view*). This slice builds the whole of Epic 27 as a probe. We only believe that old drafts wait because they are buried. On 3 November 2026, 5 SWS Det 1's crew said it doesn't make sense that drafts aren't sent out. So some reporters may think recording the change sent it. Showing the drafts to reporters answers this more cheaply than asking about each one. We can also take the view down again. Once this probe has its list of late reports, Epic 27's 27.V3, *the late reports are the ones commands need*, asks whether commands needed them sooner. Item 44, *Why are reports submitted days to months after the incident?*, asks why status changes are recorded late. Late recording holds up most reports. Item 44 is for Epic 20, *Get a draft from a system's own status*.

**We ship**
- A draft is stale once it has waited more than 30 minutes without being submitted. The product owner set this time for the glossary's *Stale draft*, because some units' timing standards allow as long as 30 minutes. The same time applies to every unit.
- The unit page shows the unit's stale drafts above its list of drafts, oldest first. The list itself stays newest first. A draft that is not yet stale is shown only in the list.
- While the list is collapsed, it still shows how many stale drafts the unit has. If the unit has none, nothing is shown above the list, and the collapsed list shows no count.
- Once a stale draft is submitted or dismissed, it is no longer shown or counted as stale. Submitting and dismissing work as they do today.
- Only drafts the user may see are shown or counted (see Epic 9, *Show each reportable only to people cleared for it*).
- Only users in the feature flag's group see the stale drafts and the count. A feature flag shows a feature only to the users in its group. This flag's group is the [FS2] Squadron groups of 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. Every other user sees the unit page as today.
- If the product cannot check a user's group, it treats the user as outside the group. So they see the unit page as today, never an error. The product team agreed this rule for feature flags on 22 September 2026.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Showing stale drafts to other units' reporters: Item 106, *See my stale drafts above the list, whatever my unit*, does this once 27.V1, 27.V2 and 27.V4 have their counts.
- Showing the product team each unit's time from status change to submitted report, week by week: Item 113, *Get the stale-draft view judged by how soon my reports go in*.
- Listing who reported for each unit, so the product team can ask why a draft waited: Item 139, *Get asked why my unit's reports are slow*.
- Opening the list of drafts when a status change drafts a report: nothing. It was first asked for so the reporter would see the new draft. On 29 October 2026 the engineers found it would be hard to build, so it was taken out. A collapsed list still shows how many drafts are stale.
- Setting a different stale time for each unit: nothing for now. The product owner expects to need it one day, but not for this rollout.
- Notifying anyone of a stale draft: we build nothing for this, because flagging overdue status is for subscribers to build (see *What subscribers build* in spec.md).
- Recording status changes sooner after the incident: Item 44 asks why they are late. Its answer decides which epic, if any, changes that.

**Test cases**
Copied from Epic 27 in test-cases.csv. Make any change there first.

Unless a case says otherwise, the user is in the feature flag's group.

**27.1 · Success · A stale draft is shown above the list**
- **Given** 4 SOPS has a stale draft for All EHF C2 Node Systems and a newer draft for Endurance Mission
- **When** The reporter opens 4 SOPS's page
- **Then** The All EHF C2 Node Systems draft is shown above the list as stale, and the list still shows Endurance Mission first

**27.2 · Success · The collapsed list counts stale drafts**
- **Given** 4 SOPS has three stale drafts, and its list of drafts is collapsed
- **When** The reporter opens 4 SOPS's page
- **Then** The collapsed list says three drafts are stale

**27.3 · In progress · A draft not yet stale stays in the list**
- **Given** A draft for All EHF C2 Node Systems has not yet waited long enough to be stale
- **When** The reporter opens 4 SOPS's page
- **Then** It is shown only in the list, not as stale

**27.4 · Failure · A stale draft above the user's clearance is neither shown nor counted**
- **Given** Unit E has a stale draft for System 10. Unit E's reportables, System 10 among them, all have a classification more restricted than 4 SOPS's, and a user with unit permission for Unit E is not allowed to see it
- **When** They open Unit E's page
- **Then** The System 10 draft is neither shown nor counted

**27.5 · Success · A submitted stale draft stops showing as stale**
- **Given** 4 SOPS has a stale draft for All EHF C2 Node Systems
- **When** The reporter submits it
- **Then** The report is published, and the draft is no longer shown or counted as stale

**27.6 · Reverted · A dismissed stale draft stops showing as stale**
- **Given** 4 SOPS has a stale draft for All EHF C2 Node Systems
- **When** The reporter dismisses it
- **Then** Nothing is published, and the draft is no longer shown or counted as stale

**27.7 · Empty · No stale drafts shown when none are stale**
- **Given** 4 SOPS has drafts, none of them stale
- **When** The reporter opens 4 SOPS's page
- **Then** Nothing is shown above the list, and the collapsed list shows no stale count

**27.8 · Success · Units outside the feature flag see no stale drafts**
- **Given** Unit C has a stale draft for All EHF C2 Node Systems, and its reporter is not in the feature flag's group
- **When** The reporter opens Unit C's page
- **Then** Nothing is shown above the list, the collapsed list shows no stale count, and the list shows the draft as today

**27.9 · Failure · The page falls back quietly when the feature flag can't be checked**
- **Given** 4 SOPS has a stale draft for All EHF C2 Node Systems, and the product cannot check whether its reporter is in the feature flag's group
- **When** The reporter opens 4 SOPS's page
- **Then** The page shows as it does for a user outside the group, with no error

**We believe** reporters leave old drafts waiting because each new draft buries them under newer ones, in a list that can be collapsed, not because they mean to.

**To find out** before it goes live, we use the product's data to count, for each unit, the reports submitted over the sample period after their draft became stale. We also count the drafts that are stale on the day it goes live. For each of the six units, we also read from Item 113's dashboard the typical time from draft to submission in the weeks before it goes live. That dashboard reads the product's past records, so it can come after this probe. Once it is live, we count the same over the sample period. We count it for the six units and, as a comparison, for the units outside the group. That way we don't mistake a change at every unit for the view's effect. We also ask the reporter of each draft that stays stale, or is submitted stale, why it waited.

**We'll know** when reporters submit or dismiss the stale drafts once they see them, and fewer drafts wait. That confirms the problem. The counts from before it went live are the baselines for 27.V1 and 27.V2, Epic 27's *Outcome reached* cases. The six units' times are the baseline for 27.V5, *Outcome reached*, and those of 18 SDS and 15 SPSS Det 1 for 27.V4, *quick units gain from the stale-draft view*.

**If not** if few drafts were stale before it went live, take the view down and delete Epic 27. If reporters say stale drafts wait for another reason, such as report fields that aren't known until later, rewrite Epic 27 for that reason with the product owner. If they thought recording the change had sent the report, rewrite it to show that a draft isn't sent until it is submitted.

**Done when**
- Each case above has an automated test that cites its ID. Each test fails against a stub and passes against the product.
- In the running product, a reporter in the feature flag's group at each of the six units sees a stale draft above the list and the count on the collapsed list. A reporter outside the group sees the unit page as today.
- 27.V1's and 27.V2's baselines are counted from the product's data before it goes live. 27.V4's and 27.V5's baselines are read from Item 113's *Stale draft experiment* tab.

---

## Item 147 — Find the reporter list under a name that says what it shows

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **For** unit reporter · **Covers** 27.21 · **Blocked by** nothing

**As a** unit reporter at a unit whose reports reach the commands slowly, **I want** the product team's list of each unit's reporters and their reporting times under a tab named for what it shows, **so that** the team uses it to find and ask me, and doesn't mistake it for the stale-draft experiment's result.

**Context**
The product team's Quiver dashboard has a tab named *Stale draft experiment*. On 23 December 2026 the product team saw that this tab doesn't measure the experiment. Instead, it measures reporting time by unit and reporter. The team filters by unit, and the tab lists each reporter's times. Item 139, *Get asked why my unit's reports are slow*, needs this, so the team can find active reporters and survey them. But the tab's name says it is the experiment that Item 113, *Get the stale-draft view judged by how soon my reports go in*, builds. So a team member could read reporters' times as the experiment's result. This slice renames the tab. Item 113 then builds the experiment under the freed name, and Item 139 finishes the reporter list. Quiver is Foundry's tool for analysis and dashboards.

**We ship**
- The tab that lists each unit's reporters and their reporting times is renamed *Reporting time by reporter*. What it shows, its filter by unit and who can open it are unchanged.
- No tab is named *Stale draft experiment* until Item 113 builds it.
- The team makes the change with Warp Core's low-code tools.

**Out of scope**
- Changing what the tab lists, such as listing units slowest first or showing email addresses: Item 139.
- Measuring the stale-draft experiment: Item 113.

**Test cases**
Copied from Epic 27 in test-cases.csv. Make any change there first.

**27.21 · Success · The reporter list has a tab named for what it shows**
- **Given** The product team's Quiver dashboard has a tab that lists each unit's reporters and their reporting times
- **When** The product team opens the dashboard
- **Then** That tab is named "Reporting time by reporter", and no tab named "Stale draft experiment" lists reporters

**Done when**
- An automated test citing case 27.21 fails against a stub and passes against the product. Cases 27.1 to 27.16 still pass.
- In Secret production, the product team opens the dashboard and finds the reporter list under *Reporting time by reporter*, with the same contents as before.

---

## Item 113 — Get the stale-draft view judged by how soon my reports go in

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **For** unit reporter · **Covers** 27.11, 27.12, 27.17, 27.18, 27.19, 27.20 · **Blocked by** Item 147

**As a** unit reporter at one of the six units that see stale drafts first, **I want** the product team to see whether my reports have gone in sooner since the view went live, compared with units that don't have it, **so that** the view reaches every unit only if it really gets reports like mine submitted sooner.

**Context**
Since 1 December 2026, Item 63, *See my stale drafts above the list*, has shown stale drafts to a feature flag's group. The group is the reporters of 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. This is the experiment. Those six units are the test group, and every other unit is the comparison. Today, according to cfc-unit-reach-map.tsv, the units outside the group are 1 SOPS, 2 NWS, 2 SWS, 5 SWS Det 2, 5 SWS Det 4, 6 SWS, 7 SWS, 10 SOPS, 10 SWS, 12 SWS, 13 SWS and its Cobra Dane page, 15 SPSS, 15 SPSS Det 2, both of 19 SDS's sites, 20 SPSS, 22 SOPS, 53 SOPS and Fylingdales. Nothing yet measures whether the view gets the group's reports submitted sooner. The product team's Quiver dashboard has a tab named *Stale draft experiment*. But on 23 December 2026 the product team saw that this tab lists each unit's reporting time by reporter. That is Item 139's list. Item 147, *Find the reporter list under a name that says what it shows*, renames that tab, so this slice can build the experiment under that name. Four of the six units are slow in total and two are quick. But at all six, most of a report's time to reach the commands passes between the draft and its submission. The product already records when each status change was recorded and when each report was submitted (Epic 6's cases 6.1 and 6.11 to 6.13, *each allowed change is recorded with the user and when*). The March to July figures were monthly medians taken by hand. Times like these are skewed: most reports go in within minutes, and a few wait days. So the tab compares typical (median) times, not averages. Reports from one unit tend to move together, so the tab compares units, not single reports. 27.V5, *Outcome reached*, and 27.V4, A74, *quick units gain from the stale-draft view*, read the tab. Item 106, *See my stale drafts above the list, whatever my unit*, uses their results to decide whether every unit gets the view. Quiver is Foundry's tool for analysis and dashboards.

**We ship**
- The *Stale draft experiment* tab on the product team's Quiver dashboard. For each unit and each week, it shows how many reports were submitted. It also shows the typical (median) time from recording each one's status change to first submitting its report. It covers every week in the product's data, and marks the week the view went live.
- It shows the units in the feature flag's group separately from the units outside it. For each side, it shows the typical time across all of that side's reports each week. A unit is in the group when its [FS2] Squadron group is in the flag's group.
- A report counts once, at its first submission, so a correction doesn't count again. A draft not yet submitted, or dismissed, isn't counted.
- The product team picks a period before the view went live and a period after. For each unit, the tab shows its typical time in each period and the change between them. For each side, it shows the typical change across its units. It then shows the difference between the two sides' changes. This difference is the view's effect, with the change every unit saw taken out.
- It says whether the difference is significant. It picks sets of units the same size as the group, in every possible way, from the units compared. It works out how often such a set would differ from the rest by as much as the group does. It shows that share and whether it is below the significance level the product team sets.
- A unit with no submitted report in either period is left out of the comparison and the test. The tab lists it as left out.
- The product team can download the raw data behind the tab as a CSV file. It has one row per first-submitted report. Each row has the unit, whether it is in the feature flag's group, the period, when the status change was recorded, when the report was first submitted and the minutes between. So the product team can check the result or work it out another way.
- It shows no reportable, status, report text or user, only units, counts, dates and times.
- Only the product team can open it. Nothing is published, so subscribers see no change, and reporters see their unit page as Item 63 leaves it.
- Build it with Warp Core's low-code tools, so the product team can keep it working after handoff. If the low-code tools can't work out the significance, the engineer asks the product team before writing code for it.

**Out of scope**
- Counting the reports submitted after their draft became stale, and the drafts stale on a given day, for 27.V1 and 27.V2: nothing, because Item 63 and Item 106 count them from the product's data.
- The time from the incident to recording the status change: nothing, because the view doesn't change it. Item 44, *Why are reports submitted days to months after the incident?*, asks why it is long.
- Setting the periods or the significance level: nothing, because the product team sets them and recommends them to the product owner.
- Showing these times to reporters: nothing, because neither Epic 27 nor the glossary asks for it.
- Listing who reported for each unit: Item 139, *Get asked why my unit's reports are slow*.
- Reading the tab from one combined dataset of the product's records: Item 140, *Get questions about how I report answered without waiting on an engineer*.

**Test cases**
Copied from Epic 27 in test-cases.csv. Make any change there first.

**27.11 · Success · The stale draft experiment shows each unit's typical time to submit**
- **Given** In one week, 4 SOPS's reporters first submitted three reports 2, 4 and 30 minutes after recording their status changes. 4 SOPS is in the feature flag's group and 53 SOPS is not
- **When** The product team opens the "Stale draft experiment" tab
- **Then** It shows 4 SOPS that week with 3 reports and a typical time of 4 minutes, under the group, and 53 SOPS under the units outside the group

**27.12 · In progress · The stale draft experiment counts only first submissions**
- **Given** In one week, 4 SOPS has a report first submitted 3 minutes after its status change and corrected later, a draft not yet submitted, and a dismissed draft
- **When** The product team opens the "Stale draft experiment" tab
- **Then** It shows 4 SOPS that week with 1 report and a typical time of 3 minutes. The correction, the waiting draft and the dismissed draft aren't counted

**27.17 · Success · The stale draft experiment compares each side's change since the view went live**
- **Given** In the period before the view went live, 4 SOPS's typical time from recording a status change to first submitting its report was 20 minutes, and 53 SOPS's 10 minutes. In the period after, 4 SOPS's was 8 minutes and 53 SOPS's 9 minutes. 4 SOPS is in the feature flag's group and 53 SOPS is not
- **When** The product team opens the "Stale draft experiment" tab and picks those two periods
- **Then** It shows 4 SOPS 12 minutes quicker and 53 SOPS 1 minute quicker, and the group's units 11 minutes quicker than the units outside it

**27.18 · Success · The stale draft experiment says whether the difference is significant**
- **Given** Six units in the feature flag's group and six outside it each submitted reports in both periods, and the product team has set the significance level
- **When** The product team opens the "Stale draft experiment" tab for those periods
- **Then** It shows how often six of the twelve units, picked in every possible way, would differ by as much as the group does, and says whether that is below the significance level

**27.19 · Empty · A unit with no report in one period is left out of the experiment**
- **Given** Unit D is in the feature flag's group and submitted no report in the period before the view went live
- **When** The product team opens the "Stale draft experiment" tab for those periods
- **Then** It lists Unit D as left out, and works out the comparison and its significance from the other units

**27.20 · Success · The stale draft experiment's raw data lists each first submission**
- **Given** In the period after the view went live, 4 SOPS first submitted a report 3 minutes after recording its status change, and corrected it later
- **When** The product team downloads the raw data from the "Stale draft experiment" tab
- **Then** It has one row for the report, with 4 SOPS, that it is in the feature flag's group, the period, when the status change was recorded, when the report was first submitted and the 3 minutes between. It has no row for the correction, and no reportable, status or user

**Done when**
- Automated tests citing cases 27.11, 27.12 and 27.17 to 27.20 fail against a stub and pass against the product. Cases 27.1 to 27.9 still pass.
- In Secret production, the tab shows each of the six units' weeks before Item 63 went live, so 27.V4 and 27.V5 have their baselines.
- In Secret production, a product team member records a status change on the test squad and submits its report. The test squad's count for that week goes up by one, under the units outside the group, and the downloaded raw data has its row. The published dataset is unchanged.
- In Secret production, the product team works out the difference and its significance from the downloaded raw data by hand, and gets the tab's answer.
---

## Item 139 — Get asked why my unit's reports are slow

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **For** unit reporter · **Covers** 27.13, 27.14, 27.15, 27.16 · **Blocked by** nothing

**As a** unit reporter at a unit whose reports reach the commands slowly, **I want** the product team to find me from what I recorded and submitted, **so that** they ask me, not someone who has moved on, why my unit's reports wait, and fix what slows us.

**Context**
The product team needs to know who reports for each slow unit today. Then it can ask those people why their reports wait, not someone who has moved on. Two pieces of work need this list. Item 63, *See my stale drafts above the list*, went live for six units on 1 December 2026. Its 27.V1, *Outcome reached*, asks the reporter of each late report why it waited. The product team is also sending a survey to the units with the longest time from the time of incident to submission. The survey asks what holds reports up, such as access to the network, deciding whether a change is reportable, or gathering what the report needs. The survey answers Item 44, *Why are reports submitted days to months after the incident?*. The product already records who recorded each status change, who submitted each report, and when (Epic 6's cases 6.1 and 6.11 to 6.13, *each allowed change is recorded with the user and when*). But those records sit in separate tables. So today an engineer joins them by hand each time the team needs the list. A first version is already in production. It is a tab of the product team's Quiver dashboard, which the team filters by unit to list each reporter's times. It was named *Stale draft experiment*. Item 147, *Find the reporter list under a name that says what it shows*, renames it. Some users have entered an email address in Warp Core's directory. For the rest, the product team looks up the name in Outlook. This slice finishes the *Reporting time by reporter* tab in Quiver, Foundry's tool for analysis and dashboards. Item 113, *Get the stale-draft view judged by how soon my reports go in*, builds the *Stale draft experiment* tab beside it. Later, Item 140, *Get questions about how I report answered without waiting on an engineer*, moves both tabs onto one combined dataset.

**We ship**
- The *Reporting time by reporter* tab on the product team's Quiver dashboard. The product team picks a period. For that period, the tab lists each unit that recorded a status change, slowest first. Each unit shows the typical (median) time from the time of incident to first submitting each report.
- A report counts once, at its first submission, so a correction doesn't count again. A unit whose drafts are all still waiting has no typical time. It is listed after every unit that has one.
- Under each unit, the tab lists each user who recorded a status change or submitted a report for that unit in the period. It shows how many they recorded or submitted, and the date of the last. A user who last did either before the period isn't listed. So the list holds today's reporters, not everyone with unit permission.
- Each user shows their email address where Warp Core's directory holds one. Otherwise it shows only their name, for the product team to look up in Outlook.
- It shows no reportable, status or report text, only units, users, counts, dates and times.
- Only the product team can open it, because it names reporters. Nothing is published, so subscribers see no change, and reporters see their unit page as today. Real names and email addresses stay in production, never in the repo. The tests use placeholder users.
- It uses only Warp Core's low-code tools, so the product team can keep it working after handoff.

**Out of scope**
- Sending the survey, or asking the reporters why their reports waited: nothing, because the product team does this from the list, for Item 44 and 27.V1.
- Picking which units are slow enough to survey: nothing, because the product team decides from the tab's times.
- The time from recording a status change to submitting its report, week by week, for the units with the stale-draft view and the rest: Item 113.
- Joining the product's records into one dataset that the product team can analyse without an engineer: Item 140.
- Showing the list to anyone outside the product team, such as the team taking over: Item 67, *Give the team taking over the access it needs*.

**Test cases**
Copied from Epic 27 in test-cases.csv. Make any change there first.

**27.13 · Success · The reporter tab lists units by typical time, with their reporters**
- **Given** In the period, 4 SOPS's reports took a typical 3 hours from the time of incident to first submission, and Unit B's 10 minutes. User 1 and User 2 submitted 4 SOPS's reports. Warp Core's directory holds an email address for User 1 and none for User 2
- **When** The product team opens the "Reporting time by reporter" tab for that period
- **Then** It lists 4 SOPS above Unit B, each with its typical time. Under 4 SOPS it lists User 1 with their email address and User 2 with their name only, each with how many status changes and reports they recorded or submitted, and the date of their last

**27.14 · Failure · Reporters inactive in the period aren't listed**
- **Given** User 3 has unit permission for 4 SOPS, but last recorded a status change for it before the period
- **When** The product team opens the "Reporting time by reporter" tab for that period
- **Then** User 3 isn't listed under 4 SOPS

**27.15 · Empty · Units with no status change in the period aren't listed**
- **Given** Unit C recorded no status change in the period
- **When** The product team opens the "Reporting time by reporter" tab for that period
- **Then** Unit C isn't listed

**27.16 · In progress · A unit with only waiting drafts is listed last**
- **Given** In the period, User 5 recorded Unit D's only status change, and its draft is still waiting
- **When** The product team opens the "Reporting time by reporter" tab for that period
- **Then** It lists Unit D after every unit with a typical time, with no typical time of its own, and lists User 5 under it

**Done when**
- Automated tests citing cases 27.13 to 27.16 fail against a stub and pass against the product. Cases 27.1 to 27.12 still pass.
- In Secret production, a product team member records and submits a status change on the test squad. For a period that includes today, the tab lists the test squad with them under it, and their count and last date match. The published dataset is unchanged.
- In Secret production, the tab's list for the survey's units matches the list the product team joined by hand for the same period. Any difference is explained before the survey uses the tab's list.

---

## Item 106 — See my stale drafts above the list, whatever my unit

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Delivery · **For** unit reporter · **Covers** 27.10 · **Blocked by** Item 63, Item 113, *Get the stale-draft view judged by how soon my reports go in*

**As a** unit reporter at any unit, **I want** my unit's stale drafts shown above its list of drafts, as the first six units' reporters see them, **so that** I submit or dismiss each one instead of losing it under newer drafts.

**Context**
Item 63, *See my stale drafts above the list*, shows stale drafts only to a feature flag's group: the reporters of 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. Item 63 also takes the baselines from the product's data before it goes live. Item 113 builds the dashboard of each unit's time from status change to submitted report. This item measures what happened over the sample period after Item 63 went live. If the view worked, this item removes the flag so every reporter sees the view. If Item 63 found few stale drafts before it went live, Epic 27 is deleted and this item is withdrawn.

Success means all four of Epic 27's validation cases that measure the view succeed over the sample period, compared with Item 63's baselines:
- 27.V1, *Outcome reached*: the six units submit fewer reports after their draft became stale. None of their reporters says a draft waited because it was buried under newer drafts.
- 27.V2, *Outcome reached*: fewer of the six units' drafts are stale at the end of the sample period than on the day Item 63 went live.
- 27.V4, A74, *quick units gain from the stale-draft view*: at 18 SDS and 15 SPSS Det 1, the typical time from draft to submission is no longer than in the baseline. Fewer of their drafts wait until they are stale. Their reporters don't say the view gets in their way.
- 27.V5, *Outcome reached*: on Item 113's *Stale draft experiment* tab, the six units' typical time from recording a status change to submitting its report is shorter than in the baseline. It falls by more than at the units outside the group, and the difference is significant.

Each change is also compared with the units outside the group over the same period. That way, a change at every unit isn't mistaken for the view's effect. 27.V3, *the late reports are the ones commands need*, isn't part of success. It rescores Epic 27 and Epic 20, *Get a draft from a system's own status*, but doesn't change whether the view helps reporters.

**We ship**
- Over the sample period, the product team takes 27.V1 and 27.V2's counts from the product's data. It reads 27.V4 and 27.V5's times from Item 113's *Stale draft experiment* tab. It also asks the reporters each case names. It records each result where the case says, and closes A74.
- If all four succeed and the product owner agrees, the feature flag is removed. Every user with unit permission then sees the unit's stale drafts and their count, as the six units' reporters do. Only drafts the user may see are shown or counted (see Epic 9, *Show each reportable only to people cleared for it*).
- The flag's group and check are removed with the flag, so no flag is left behind. 27.8 and 27.9 only hold while the flag exists, so they are deleted from Epic 27 with their tests.
- If any of the four fails, the flag stays. Before the view reaches other units, the product team does what that case's *If not* says.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Changing the view based on the results: the epic changes first, with its own delivery item.
- Adding units to the group one at a time: nothing, because the six units already cover quick and slow units.

**Test cases**
Copied from Epic 27 in test-cases.csv. Make any change there first.

**27.10 · Success · Every unit sees stale drafts once the feature flag is removed**
- **Given** The feature flag has been removed, and Unit C has a stale draft for All EHF C2 Node Systems. Its reporter was never in the flag's group
- **When** The reporter opens Unit C's page
- **Then** The All EHF C2 Node Systems draft is shown above the list as stale, and counted while the list is collapsed

**Done when**
- An automated test for 27.10, citing its ID, fails against a stub and passes against the product. The tests for 27.8 and 27.9 are deleted with their cases.
- 27.V1, 27.V2, 27.V4 and 27.V5 are recorded as measured, and A74 is closed in archive/closed-assumptions.md.
- In the running product, a reporter at a unit outside the first six sees a stale draft above the list and the count on the collapsed list.
- Epic 27's Output and the intro to its test cases no longer mention the feature flag.

---

## Item 142 — Have my report's classification start at my unit's usual one, or else at its reportable's

**Epic** Epic 29 — Default my report's classification to its reportable's, and Epic 51 — Start my report's classification at the one my unit uses most · **Kind** Probe · **For** unit reporter · **Covers** 29.1–29.7, 51.1–51.6, 51.8 · **Blocked by** nothing · **Tests** Problem is real for Epic 29 and Epic 51, A77, A84

**As a** unit reporter, **I want** each report's classification to start at my unit's usual one where it has one, and at its reportable's otherwise, **so that** I don't set the same classification on every report, and don't hide a status change from subscribers by mistake.

**Context**
The reporter sets each report's classification, with its dissemination control, as one of the report fields. Today it starts empty, on every way of submitting: one draft, several drafts together, or several status changes recorded and submitted in one go. This slice builds two defaults together, because both set the starting value of the same field.

The first is Epic 29's. A status change has its reportable's classification. A report may be classified lower than its reportable. Then a subscriber allowed to see only the report's classification sees the report fields but not the status change (see the glossary's *Classification*). Nobody has named a reason to classify a report lower on purpose. A default the reporter can change shows whether they mean it. It costs less than asking about each report, and we can take it down again. This slice replaces Item 45, *Why would a report be classified lower than its reportable?*

The second is Epic 51's. Capt Lancaster of 10 SOPS told us their reporters set the classification every time they submit a report, and asked for a default. Some units submit hundreds of reports a month. Every reportable of 10 SOPS is SECRET with the NOFORN caveat. 10 SOPS is the only unit kept NOFORN (see Epic 33, *See 2 NWS's status now it is released to allies*). So if 10 SOPS's reports mostly use another classification, the reportable's default doesn't save its reporters the step. Yi Liu of the product team says 10 SOPS's reports are mostly released to Australia, Canada, the UK and the US, as SECRET with the REL TO ACGU caveat. Its reportables are NOFORN. As the proof, this slice gives 10 SOPS a default of its own. The unit's default comes first. A unit without one uses the reportable's default.

The published dataset holds the classification of each report and of its status change. So one count gives both epics their baselines. It shows how many reports each unit submitted, the share at each classification and dissemination control, and the reports classified lower than their reportable (case 29.2 asserts it). Once this probe shows it works, Item 143, *Have my report's classification start at the one my unit uses most, at the units that report most*, sets defaults for the units that report most.

**We ship**
- When a status change drafts a report, the report classification starts at its reportable's classification.
- When the reporter fills in the report fields once for several drafts (see Epic 28, *Report an incident's status changes together*), the report classification starts at their classification if they all share one. If they don't, it starts empty, and the reporter sets it as today.
- The reporter can record several status changes and submit their reports in one go, which makes no draft. Then the report classification starts at the selected reportables' classification if they all share one. If they don't, it starts empty.
- A unit may have a report classification default. It is kept as part of the unit's data, with the date it was set. Only the product team sets or removes it, using Warp Core's own tools. In this slice, only 10 SOPS has one.
- The product team sets 10 SOPS's default to the classification and dissemination control that its published reports used most over the sample period. It never sets one higher than 10 SOPS's reportables' classification.
- At a unit with a default, the report classification starts at the unit's default instead of the reportable's, on each of the three ways of submitting.
- The reporter can still change the report classification, including to one lower than its reportable's. A classification they have set is kept and never reset to a default. The report is published with its own classification, and its status change keeps its reportable's. The unit's default doesn't change.
- If the reportable's classification or the unit's default cannot be loaded, the report classification starts empty, and the form says which it could not load. It never starts at any other classification.
- When the product team removes a unit's default, new reports start at their reportable's classification again. Submitted reports keep the classification they were given.
- We build it with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Defaults for units other than 10 SOPS: Item 143.
- A correction, or a replacement for an invalidated report: nothing. A correction edits a published report, which already has a classification. A replacement starts at the wrong report's classification (see Item 137, *Start a replacement from the wrong report, changing only what was wrong*).
- Letting a unit's reporters or administrators set their own default: nothing, because the product team sets it from the count.
- Changing a unit's default as its reports change: nothing, unless 51.V1, *Outcome reached*, finds the default has gone stale.
- Warning the reporter who sets a report classification lower than its reportable's, or when a unit's default is released more widely than the reportable: only if 29.V1, *reports classified lower after launch*, finds reporters still do it by mistake, or the product owner asks for it when answering A84, *a unit's usual release is safe as a default*.
- Refusing a report classified lower than its reportable: only if 29.V1 finds reporters still do it by mistake, and the product owner asks for Epic 9, *Show each reportable only to people cleared for it*, to refuse it.

**Test cases**
Copied from Epic 29 and Epic 51 in test-cases.csv. Make any change there first.

**29.1 · Success · A draft's report classification starts at its reportable's**
- **Given** MILSTAR/AEHF C2 (SCN) of 4 SOPS is SECRET with the REL TO FVEY caveat
- **When** The reporter records a status change of MILSTAR/AEHF C2 (SCN), which drafts its report
- **Then** The draft's report classification is already set to SECRET with the REL TO FVEY caveat

**29.2 · Success · A report may be classified lower than its reportable**
- **Given** A draft for MILSTAR/AEHF C2 (SCN) with the report classification at SECRET with the REL TO FVEY caveat
- **When** The reporter changes the report classification to SECRET with the REL TO NATO caveat, which is lower, and submits
- **Then** The report is published with SECRET with the REL TO NATO caveat, and its status change keeps SECRET with the REL TO FVEY caveat

**29.3 · Failure · The report classification starts empty when it can't load**
- **Given** MILSTAR/AEHF C2 (SCN)'s classification cannot be loaded
- **When** The reporter opens the draft's report fields
- **Then** The report classification starts empty, and the draft says it could not load MILSTAR/AEHF C2 (SCN)'s classification. It never starts at any other classification

**29.4 · Empty · Drafts with different classifications start empty**
- **Given** The reporter has selected drafts for System 1 and System 3, and they have different classifications
- **When** They open the report fields to fill them in once
- **Then** The report classification starts empty

**29.5 · In progress · Drafts sharing a classification start at it**
- **Given** The reporter has selected drafts for All EHF C2 Node Systems and Endurance Mission, which are both SECRET with the REL TO FVEY caveat
- **When** They open the report fields to fill them in once
- **Then** The report classification is already set to SECRET with the REL TO FVEY caveat

**29.6 · Reverted · Changing the report classification back keeps the other fields**
- **Given** The reporter has changed the report classification of MILSTAR/AEHF C2 (SCN)'s draft to SECRET with the REL TO NATO caveat, which is lower than SECRET with the REL TO FVEY caveat
- **When** They change it back to SECRET with the REL TO FVEY caveat
- **Then** The report classification is SECRET with the REL TO FVEY caveat, and the draft keeps its other report fields

**29.7 · Success · A quick report starts at its reportables' shared classification**
- **Given** The reporter has selected All EHF C2 Node Systems and Endurance Mission, which are both SECRET with the REL TO FVEY caveat, to record their status changes and submit their reports in one go
- **When** They open the report fields
- **Then** The report classification is already set to SECRET with the REL TO FVEY caveat

**51.1 · Success · A draft's report classification starts at its unit's default**
- **Given** 10 SOPS's report classification default is SECRET with the REL TO ACGU caveat. HQ Mission Status of 10 SOPS is SECRET with the NOFORN caveat
- **When** The reporter records a status change of HQ Mission Status, which drafts its report
- **Then** The draft's report classification is already set to SECRET with the REL TO ACGU caveat

**51.2 · Success · A reporter may change their unit's default before submitting**
- **Given** A draft for HQ Mission Status with the report classification at 10 SOPS's default, SECRET with the REL TO ACGU caveat
- **When** The reporter changes the report classification to SECRET with the NOFORN caveat and submits
- **Then** The report is published with SECRET with the NOFORN caveat, and its status change keeps HQ Mission Status's classification. 10 SOPS's default is still SECRET with the REL TO ACGU caveat

**51.3 · Failure · The report classification starts empty when the unit's default can't load**
- **Given** 10 SOPS has a report classification default, but it cannot be loaded
- **When** The reporter records a status change of HQ Mission Status, which drafts its report
- **Then** The report classification starts empty, and the draft says it could not load 10 SOPS's default. It never starts at any other classification

**51.4 · Empty · A unit with no default starts at its reportable's**
- **Given** 4 SOPS has no report classification default. MILSTAR/AEHF C2 (SCN) of 4 SOPS is SECRET with the REL TO FVEY caveat
- **When** The reporter records a status change of MILSTAR/AEHF C2 (SCN), which drafts its report
- **Then** The draft's report classification is already set to SECRET with the REL TO FVEY caveat

**51.5 · In progress · Drafts filled in together start at their unit's default**
- **Given** The reporter has selected 10 SOPS's drafts for HQ Mission Status and Det D Mission Status. 10 SOPS's report classification default is SECRET with the REL TO ACGU caveat
- **When** They open the report fields to fill them in once
- **Then** The report classification is already set to SECRET with the REL TO ACGU caveat

**51.6 · Reverted · Removing a unit's default returns its drafts to their reportable's**
- **Given** 10 SOPS's report classification default is SECRET with the REL TO ACGU caveat, and 10 SOPS has a submitted report at that classification. HQ Mission Status of 10 SOPS is SECRET with the NOFORN caveat
- **When** The product team removes 10 SOPS's default, and a reporter records a status change of HQ Mission Status, which drafts its report
- **Then** The draft's report classification starts at SECRET with the NOFORN caveat. The submitted report keeps SECRET with the REL TO ACGU caveat

**51.8 · Success · A quick report starts at its unit's default**
- **Given** 10 SOPS's report classification default is SECRET with the REL TO ACGU caveat. HQ Mission Status and Det D Mission Status of 10 SOPS are SECRET with the NOFORN caveat
- **When** The reporter selects HQ Mission Status and Det D Mission Status to record their status changes and submit their reports in one go, and opens the report fields
- **Then** The report classification is already set to SECRET with the REL TO ACGU caveat

**We believe** no reporter means to classify a report lower than its reportable (Epic 29). So each report classified lower was a mistake. It left subscribers allowed to see only the report's classification with the report text but not the status change. We also believe 10 SOPS's reports mostly use one classification and dissemination control, and that it differs from its reportables' (Epic 51). Then its reporters would still change the reportable's default on most reports. A default at the classification the unit uses most saves them that, and doesn't lead them to release a report that should have stayed NOFORN (see A84). And we believe every reportable on a unit's page has the same classification and dissemination control (A77, *a unit's reportables share one classification*).

**To find out** before it goes live, we count each unit's published reports over the sample period in the product's data. For each unit, we count how many reports it submitted, the share at each classification and dissemination control, and the reports classified lower than their reportable. Then we rank the units by how many they submitted. The reports classified lower are the baseline for 29.V1. For 10 SOPS, the share classified differently from their reportable is the baseline for 51.V1. We ask the reporters who classified a report lower whether they meant it and why. Before it goes live, we also ask the product owner whether the governing reporting instruction ever calls for a report classified lower than its reportable. With 10 SOPS's security manager, we ask whether a report may start at a classification released more widely than its reportable's (A84). And we check in the product's data that every reportable on each unit's page has the same classification and dissemination control (A77). For units not yet in the product, we check cfc-unit-reach-map.tsv as each one joins. Once it is live, we count the same over the sample period. For each report whose classification was changed from its default, we ask its reporter whether they meant it. We ask Capt Lancaster and 10 SOPS's reporters whether the default saves them time, and whether any report went out at the default when it should have stayed NOFORN.

**We'll know** Epic 29's problem is real when some reports were classified lower before it went live, none was meant, and fewer are classified lower after. If 10 SOPS's reporters say they release reports more widely than their reportables on purpose, that answers Epic 29 for 10 SOPS too. Epic 51's problem is real when 10 SOPS's reports mostly use one classification other than their reportables', and after launch fewer of them differ from the default than differed from their reportable before. No report was released by mistake. The ranked count names the units Item 143 sets defaults for. A77 is confirmed if every unit's reportables share one classification and dissemination control. A84 is confirmed if the product owner allows the default and no report was released by mistake.

**If not** if no report was classified lower before it went live, or every one was meant, take the reportable's default down, delete Epic 29, and put the reason in Epic 9. Then a unit without a default of its own starts empty again, and 51.4 changes to match. If 10 SOPS's reports mostly use their reportables' classification, set no unit default, because the reportable's default already starts them there. Tell Capt Lancaster so. If no unit's reports mostly use another classification, delete Epic 51 and withdraw Item 143. If the product owner doesn't allow a default released more widely than the reportable, close A84 as disproved. Then rewrite Epic 51 so a default is never released more widely than the unit's reportables. If a report was released by mistake, take the unit's default down. If some unit's reportables differ, close A77 as disproved, and ask the product owner what the report classification should start at when they are reported together.

**Done when**
- Each case above has an automated test that cites its ID. The test fails against a stub and passes against the product.
- We take the ranked count and both baselines from the product's data before it goes live.
- In the running product, a new report starts at its reportable's classification, or at 10 SOPS at its default, whether it is submitted from one draft, from several drafts together or in one go. The reporter can still change it and submit.
- Epic 29's Output says a unit's default comes before its reportable's.

---

## Item 73 — Be told how to fix a locked draft field

**Epic** Epic 18 — Show me how to fix a wrong status change on a draft · **Kind** Probe · **For** unit reporter · **Covers** 18.1–18.7 · **Blocked by** nothing · **Tests** Problem is real

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Context**
Recording a status change drafts a report (see Epic 7, *Hold a status change until it's confirmed*). A draft's reportable, status and time of incident are locked. To fix a wrong one, the reporter dismisses the draft and records a new status change. Epics 7 and 10, *Hold a status change until it's confirmed* and *Record a status change*, already offer both. But nothing tells the reporter this. This slice builds the whole of Epic 18 as a probe. We only believe that reporters get stuck on a locked field. Guidance built with low-code tools can be taken down again, so it answers the question more cheaply than asking. It replaces Item 20, *Do reporters get stuck on a locked draft field?*

**We ship**
- When the reporter tries to change a draft's reportable, status or time of incident, the draft tells them to dismiss it and record a new status change, and offers both.
- Before the reporter dismisses from the guidance, the product warns them that report fields they already filled in won't carry over to the new status change.
- Closing the guidance leaves the draft unchanged. Editing only report fields shows no guidance.
- Each time the guidance is shown, the product records it with its unit and time. It also records whether the reporter then dismissed the draft.
- A user without unit permission for the unit sees no guidance or UI to change data (see Epic 6, *Change only the units I have permission for*).
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Carrying report fields over to the new status change: nothing asks for it.

**Test cases**
Copied from Epic 18 in test-cases.csv. Make any change there first.

**18.1 · Success · Changing a locked draft's reportable points to dismiss and re-record**
- **Given** A draft for a status change of All EHF C2 Node Systems to NMC
- **When** The reporter tries to change its reportable
- **Then** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with 4 SOPS and the time

**18.6 · Success · Changing a locked draft's status points to dismiss and re-record**
- **Given** A draft for a status change of All EHF C2 Node Systems to NMC
- **When** The reporter tries to change its status
- **Then** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with 4 SOPS and the time

**18.7 · Success · Changing a locked draft's time of incident points to dismiss and re-record**
- **Given** A draft for a status change of All EHF C2 Node Systems to NMC
- **When** The reporter tries to change its time of incident
- **Then** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with 4 SOPS and the time

**18.2 · In progress · Warned that report fields won't carry over**
- **Given** The reporter has filled in some report fields on the draft
- **When** They choose to dismiss it from the guidance
- **Then** They are warned that the report fields won't carry over before the draft is dismissed

**18.3 · Reverted · Closing the guidance leaves the draft unchanged**
- **Given** The guidance is showing
- **When** The reporter closes it
- **Then** The draft is unchanged

**18.4 · Failure · No guidance without unit permission**
- **Given** The user has no unit permission for 4 SOPS
- **When** They view one of 4 SOPS's drafts
- **Then** No guidance or UI to change data is offered (see Epic 6, "Change only the units I have permission for")

**18.5 · Empty · No guidance when editing report fields**
- **Given** The reporter changes only report fields on the draft
- **When** They edit them
- **Then** No guidance is shown

**We believe** a reporter who finds a draft's reportable, status or time of incident locked doesn't know that the fix is to dismiss the draft and record a new status change.

**To find out** before it goes live, we count the product team's requests for help with a locked field over the sample period. Once it is live, we count two things over the sample period. First, the times the guidance was shown and followed by a dismissal, which case 18.1 asserts the product records. Second, the requests for help again.

**We'll know** when reporters try to change locked fields, then dismiss and re-record after the guidance. That confirms the problem. The count of requests before it went live is the baseline for 18.V1, the epic's *Outcome reached* case.

**If not** if the guidance is rarely shown and nobody asked for help before it went live, take it down and delete Epic 18.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, trying to change a draft's status shows the guidance, and dismissing from it warns about the report fields.
- The baseline is counted from the product team's records before it goes live.

---

## Item 89 — Read every report on Maven Top Secret, beside each unit's status

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **For** watch officer · **Covers** 32.6–32.12, 32.14–32.20 · **Blocked by** nothing

**As a** watch officer at a component command that works on the TOP SECRET network, **I want** every published report, with its report fields and earlier versions, to reach Maven Top Secret beside each reportable's reported status, **so that** my command's products there can use the unit's own report to show why a unit's reportable is down, when it will be back and what is being done.

**Context**
Maven is the joint force's instance of the platform. The component commands that MD3's units are presented to build their products there. Maven has one instance on SIPR, Maven Secret, and one on the TOP SECRET network, Maven Top Secret. The published dataset, including both its published reportables and its published reports, already reaches Maven Secret with no work from developers. The latest reports of that sync put it at about 5 seconds. Nobody has checked whether it reaches Maven Top Secret. The published dataset already crosses the diode to Warp Core Top Secret. So Maven Top Secret could take it from there, as Maven Secret takes it from Warp Core Secret. Some of MD3's component commands may read unit status on Maven Top Secret, but none has said so yet (see A71, *MD3's component commands read on Maven Top Secret*, which Item 56, *Which operational units, and which of their statuses, does each command need?*, asks). Maven and Warp Core are both Palantir Foundry. So each report's classification controls who sees it on Maven, as it does on Warp Core Secret. This means the slice is mostly a check. On Maven Secret, the product team confirms what already arrives against the cases. On Maven Top Secret, the team checks whether the published dataset arrives, and connects it only if it doesn't. Item 90, *See each new unit's status on the OPSCAP dashboard*, adds the units. Item 83, *Where does the component command learn why a unit is down?*, takes up where the component command learns this today, before Epic 32 launches.

**We ship**
- Every version of every published report reaches Maven Top Secret, as it already does on Maven Secret. Each version arrives with its report fields, beside the published reportables, and the latest version is marked. The fields are the same as in Warp Core Secret. No field is added, renamed or removed.
- Each report reaches Maven Top Secret with its own classification and the classification of its status change. On either network, Maven shows a reportable, its status changes and each report only to users allowed to see them, as on Warp Core Secret (see Epic 9, *Show each reportable only to people cleared for it*).
- Only published reports reach Maven. A draft never does.
- If the published dataset already reaches Maven Top Secret, the team builds nothing and the slice is the check. If it doesn't, the team connects it with the platform's own tools.

**Out of scope**
- Getting the published dataset to Maven Secret: nothing to do, because it already arrives with no work from developers.
- Going from a reportable's status to its report and earlier versions in a component command's own products: theirs to build (see *What subscribers build* in spec.md).
- Adding the units the component commands need: Item 90.

**Test cases**
Copied from Epic 32 in test-cases.csv. Make any change there first.

**32.6 · Success · Maven Secret subscribers see the same report as Warp Core Secret**
- **Given** 4 SOPS has published a report for All EHF C2 Node Systems at NMC with every required report field
- **When** A subscriber on Maven Secret reads the published dataset
- **Then** They see All EHF C2 Node Systems at NMC, and the report with its status reason, mission impact, actions taken, ETRO and submission time, the same as on Warp Core Secret

**32.14 · Success · Maven Top Secret subscribers see the same report as Warp Core Secret**
- **Given** 4 SOPS has published a report for All EHF C2 Node Systems at NMC with every required report field
- **When** A subscriber on Maven Top Secret reads the published dataset
- **Then** They see All EHF C2 Node Systems at NMC, and the report with its status reason, mission impact, actions taken, ETRO and submission time, the same as on Warp Core Secret

**32.7 · Success · Maven Secret subscribers see every version of a corrected report**
- **Given** A report of 4 SOPS has been corrected twice
- **When** A subscriber on Maven Secret reads it
- **Then** All three versions are there in order, and the latest is marked as the one subscribers see

**32.16 · Success · Maven Top Secret subscribers see every version of a corrected report**
- **Given** A report of 4 SOPS has been corrected twice
- **When** A subscriber on Maven Top Secret reads it
- **Then** All three versions are there in order, and the latest is marked as the one subscribers see

**32.8 · Success · Maven Secret subscribers get the reported status from the later status change**
- **Given** 4 SOPS published two reports for All EHF C2 Node Systems with the same time of incident, and the second one's status change was recorded later
- **When** A subscriber on Maven Secret reads the published dataset
- **Then** Both reports are there, and All EHF C2 Node Systems' reported status comes from the one recorded later

**32.15 · Success · Maven Top Secret subscribers get the reported status from the later status change**
- **Given** 4 SOPS published two reports for All EHF C2 Node Systems with the same time of incident, and the second one's status change was recorded later
- **When** A subscriber on Maven Top Secret reads the published dataset
- **Then** Both reports are there, and All EHF C2 Node Systems' reported status comes from the one recorded later

**32.9 · Failure · Maven Secret hides a reportable above the user's clearance**
- **Given** A user on Maven Secret is not allowed to see MILSTAR/AEHF C2 (SCN)'s classification, and MILSTAR/AEHF C2 (SCN)'s reports have its classification
- **When** They read the published dataset there
- **Then** MILSTAR/AEHF C2 (SCN), its status changes and its reports are not shown

**32.18 · Failure · Maven Top Secret hides a reportable above the user's clearance**
- **Given** A user on Maven Top Secret is not allowed to see MILSTAR/AEHF C2 (SCN)'s classification, and MILSTAR/AEHF C2 (SCN)'s reports have its classification
- **When** They read the published dataset there
- **Then** MILSTAR/AEHF C2 (SCN), its status changes and its reports are not shown

**32.10 · Failure · Maven Secret shows a lower-classified report without its reportable**
- **Given** A report for MILSTAR/AEHF C2 (SCN) is classified lower than MILSTAR/AEHF C2 (SCN), and a user on Maven Secret is allowed to see only the report's classification
- **When** They read the published dataset there
- **Then** They see its report fields but not MILSTAR/AEHF C2 (SCN) or its status change

**32.17 · Failure · Maven Top Secret shows a lower-classified report without its reportable**
- **Given** A report for MILSTAR/AEHF C2 (SCN) is classified lower than MILSTAR/AEHF C2 (SCN), and a user on Maven Top Secret is allowed to see only the report's classification
- **When** They read the published dataset there
- **Then** They see its report fields but not MILSTAR/AEHF C2 (SCN) or its status change

**32.11 · In progress · Maven Secret shows nothing of a waiting draft**
- **Given** 4 SOPS has a draft for Endurance Mission waiting
- **When** A subscriber on Maven Secret reads the published dataset
- **Then** Nothing of the draft is there, and Endurance Mission's reported status comes from its last published report

**32.19 · In progress · Maven Top Secret shows nothing of a waiting draft**
- **Given** 4 SOPS has a draft for Endurance Mission waiting
- **When** A subscriber on Maven Top Secret reads the published dataset
- **Then** Nothing of the draft is there, and Endurance Mission's reported status comes from its last published report

**32.12 · Empty · Maven Secret shows no reports for a unit that never reported**
- **Given** Unit B has never reported
- **When** A subscriber on Maven Secret reads Unit B's reports
- **Then** They find none, and no error

**32.20 · Empty · Maven Top Secret shows no reports for a unit that never reported**
- **Given** Unit B has never reported
- **When** A subscriber on Maven Top Secret reads Unit B's reports
- **Then** They find none, and no error

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- On Maven Secret and on Maven Top Secret, the product team reads the test squad's reports and sees every version, with the latest marked. A user not allowed to see a reportable's classification sees neither the reportable nor its reports.
- The *Maven* entry in the spec.md glossary no longer says nobody has checked whether the published dataset reaches Maven Top Secret.

---

## Item 91 — Spike and guide: get my unit's page generated from the template

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Probe · **For** unit reporter · **Tests** A65, *a unit's page can be generated from its data* · **Covers** 23.3, 23.18, 23.4, 23.7, 23.8, 23.9 · **Blocked by** nothing

**As a** unit reporter in a unit joining the product, **I want** whoever on the product team adds my unit to produce my unit's page from the existing page pattern, **so that** I can report from the release that adds my unit, without waiting for someone to build a page for it.

**Context**
A unit reports from its unit page. Today the product team adds each unit in the product's code and builds its page. So every unit, and every change to one, needs an engineer. The product team already has a pattern for a unit page: the test squad's overview page. Its sections list the unit's reportables, with batch submission. They take them from groups of reportables in the data, called layout groups. That proves part of A65: a page can be produced from data. We don't know yet what else it needs, or whether another member of the product team can produce one without help.

The engineers have found the one thing in the way. The product's data is part way through moving units from a legacy squadron type, [FS] Squadron, to a new one, [FS2] Squadron. A joining unit is added only as an [FS2] Squadron. The Create Function action adds a reportable to a unit, but it still asks for an [FS] Squadron. Yet the createFunction function behind it already takes an [FS2] Squadron, stores its ID and links the new reportable to it. So a joining unit can't be given reportables without a legacy copy of it. The OPSCAP / SYSCAP INPUT TOOL is the page where a reporter picks their unit and reaches its unit page. It already finds a unit through layout group, then reportable, then [FS2] Squadron, so it needs no change. It opens a unit's page by name, so the page must be registered under the unit's [FS2] abbreviation.

The product's data keeps reportables as five types: missions, functions, systems, subsystems and components. To keep the spike small, this slice enters every reportable of a joining unit as a Function. The engineers chose that type by default. The slice puts all of a unit's Functions in one layout group, and one section of the unit's page lists that group. The test squad's page splits its Functions across three layout groups. This page doesn't. Item 133, *See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half*, then enters each reportable as its own type and lists the unit's OPSCAP above its SYSCAP.

This slice is a spike and a guide, in five steps. The spike uses a placeholder unit, Test Squad 2, on the copy of the product on NIPR. Test Squad 2 is a fixture, not the outcome. It may stay as one, as the test squad does. What counts is what the spike teaches about producing a page, and the guide that writes it down. With that guide, another member of the product team can produce a unit page without help. Step 1 comes first. Steps 2 and 3 can then run side by side. Step 4 needs both, and step 5 closes the slice. The units already in the product keep their built pages and the legacy squadron type. So nothing they report through is touched while it is tried.

Item 98, *See a demo of my unit's page and settle it in our first meeting*, waits for this slice. It builds the first joining unit's demo page from this slice's guide. Item 96, *Report my unit's real status through the product*, gets it usable in Secret production. Item 90, *See each new unit's status on the OPSCAP dashboard*, adds the next units the same way, to see whether it scales. Item 87, *Get a new reportable offered without waiting on an engineer*, starts once Item 90 has shown that joining units report from generated pages. It then moves the units already in the product into data and onto generated pages, fewest reportables first. It also adds to the guide each kind of change it makes possible. The product team builds whatever the pattern can't do as pages are built today. So Epic 32, *Get the status of every operational unit presented to or retained by my command*, goes ahead either way.

**We ship**
- **Step 1, give an [FS2]-only unit reportables.** The Create Function action's squadron parameter takes an [FS2] Squadron instead of an [FS] Squadron. Where Warp Core allows, the action and the parameter keep their identity. If the type can't be changed in place, a new [FS2] parameter is bound to the createFunction function's existing squadron input. The [FS] parameter is retired once the new one is checked. The createFunction function, at version 3.1.6, is not changed. The change is checked from every page that launches Create Function, and directly in Foundry. A Function created for Test Squad 2 stores its [FS2] ID and links to it. The units already in the product still create and edit their Functions the same way. The page may need an edit, status or reporting path that still asks for an [FS] Squadron. Any such path is recorded as a blocker for this slice or for the follow-on named under *Out of scope*.
- **Step 2, Test Squad 2's Functions in one layout group.** The product team uses the changed Create Function action to enter placeholder Functions for Test Squad 2. It enters enough to test several rows, their order, empty values and status. Each has placeholder status levels, a classification, a display name and a sort order, and a name that is plainly not operational. The team creates one layout group, TEST_SQUAD_2_FUNCTIONS, with the marking approved for the prototype. It uses the existing Add Function to Layout Group action to add every Test Squad 2 Function to it, and no Function of another unit. No mission, system, subsystem or component is created.
- **Step 3, the page.** On the NIPR copy, the product team creates a Test Squad 2 folder beside the test squad's content folder. It also creates a page clearly labelled as a prototype, reusing the test squad page's controls where that saves work. The page has one section, sourced from TEST_SQUAD_2_FUNCTIONS. That section lists every Function in the group in the order its data gives (sort order, then display name). It has no subgroups and no hand filtering, and shows an empty state when the group holds none. The page has no mission, system, subsystem or component section, and no other unit's Function appears on it.
- **Step 4, reach the page from the OPSCAP / SYSCAP INPUT TOOL.** The page is registered in the NIPR copy's OPSCAP / SYSCAP INPUT TOOL under a name that matches Test Squad 2's [FS2] abbreviation exactly. The tool offers Test Squad 2 through TEST_SQUAD_2_FUNCTIONS, with no change to how it picks units. Picking Test Squad 2 opens the page. The default unit, a refresh and permissions behave as they do for other units. The pages of the units already in the product still open.
- **Step 5, the checks and the guide.** On the NIPR copy, a placeholder status change is recorded, submitted and corrected from the page. It reaches the copy's published dataset once. Each test case below is checked. A Function left out of TEST_SQUAD_2_FUNCTIONS is left off the page, and appears once added. So the guide names layout group membership as a step in adding and keeping a unit. Then a second member of the product team follows the guide alone with a second placeholder unit. The guide is fixed wherever they got stuck.
- The page lists the unit's Functions with the status levels each allows. So its reporters can report from the release that adds the unit, with no page built for it. The real status levels are classified and are entered only in Secret production. The NIPR copy and the tests use placeholder levels.
- The product team enters and changes the unit's data with Warp Core's own data tools, with no code change. Each change still reaches reporters through a release. Only the product team holds edit rights on the data. A change by anyone else is refused.
- Saving a reportable without status levels or a classification is refused, and the missing value is named. If the data tools can't refuse it yet, the spike records that as a gap in Epic 23.
- Changing the order of a unit's reportables changes nothing else: drafts and reports are unchanged, and the order is not published.
- Like every unit page, the page asks the shared identity service for unit permission. It shows each reportable only to users allowed to see its classification (see Epic 6, *Change only the units I have permission for*, and Epic 9, *Show each reportable only to people cleared for it*). It keeps the permission, data scope and developer mode behaviour that the shared reporting controls need.
- The guide is written for a member of the product team who hasn't produced a unit page. It says what to gather about a unit, then gives each step in order: the Functions to create through Create Function, the one layout group and adding every Function to it, permissions and markings, producing the page, registering it in the OPSCAP / SYSCAP INPUT TOOL, the checks before release, and how to take it down again. It says that a unit's Functions go in exactly one layout group. It separates what a member of the product team can do, what needs a platform administrator, and what still needs an engineer. A team taking over would maintain the data from it.
- The slice's result lists everything the spike found, with no classified value: every input, legacy [FS] dependency, hand step, permission, marking and ordering rule, each fix for a problem met, and each missing capability.
- The units already in the product stay in code with their built pages, so the slice can be taken down again without touching them.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Building the first joining unit's demo page and showing it to the unit: Item 98.
- Adding a unit in Secret production, with its command and its reporters' permissions: Item 96 for the first unit, Item 90 for the rest.
- Moving the units already in the product into data and onto generated pages: Item 87.
- A form for people outside the product team: Epic 38, *Add my unit's reportables without the product team*.
- Entering a joining unit's reportables as missions, systems or subsystems, and listing its OPSCAP and its SYSCAP in two halves of the page: Item 133.
- Entering a joining unit's reportables as components, or showing only some of them: nothing.
- Changing how the OPSCAP / SYSCAP INPUT TOOL picks a unit or opens its page: nothing, unless the spike shows a page registered for each unit can't scale.
- Moving Create Mission, Create System and Create Subsystem to [FS2] Squadron: Item 133.
- Moving Create Component and the product team's resource management pages to [FS2] Squadron, and retiring [FS] Squadron: Item 100, *Get my joining unit's changes made from one squadron type*, using the list of [FS] dependencies this slice records. This slice removes nothing legacy.

**Test cases**
Copied from Epic 23 in test-cases.csv. Make any change there first.

**23.3 · Failure · A reportable without status levels is refused**
- **Given** A reportable for Unit C without status levels
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.18 · Failure · A reportable without a classification is refused**
- **Given** A reportable for Unit C without a classification
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.4 · Failure · Only the product team may change reportables**
- **Given** A user who is not on the product team
- **When** They try to change Unit C's reportables in the data
- **Then** The change is refused, and Unit C's page is unchanged

**23.7 · Empty · A unit with no reportables in the data**
- **Given** Unit B has no reportables
- **When** The product team opens Unit B in the data
- **Then** Unit B holds no reportables, and its page lists none

**23.9 · Success · The unit page lists reportables in their order**
- **Given** Unit C's page lists System 5 above System 6, and the reporter has a draft for System 5 waiting
- **When** The product team moves System 6 above System 5 in the data, and releases the change
- **Then** Unit C's page lists System 6 above System 5. The draft and every report are unchanged, and nothing in the published dataset changes

**23.8 · Success · A unit added as data gets a generated page**
- **Given** Unit C is added in the data with System 5, which allows FMC and NMC, and the change is released
- **When** A reporter with unit permission for Unit C opens the product
- **Then** Unit C has a unit page, generated from its data, listing System 5, and they can record a status change of it

**We believe** a member of the product team can produce a unit page for a unit added only as an [FS2] Squadron, with every control a unit page offers. They would produce it from the unit's Functions, one layout group holding them all, and the guide. They would use Warp Core's low-code tools, and no engineer would build a page or change the OPSCAP / SYSCAP INPUT TOOL (see A65). The test squad's page already lists a unit's reportables from layout groups, with batch submission. The open part is whether anything else needs an engineer.

**To find out** while building it, the product team enters Test Squad 2 as data on the copy of the product on NIPR. It produces Test Squad 2's page. It records, submits and corrects a status change from that page, as case 23.8 asserts. It records every input, legacy dependency and hand step the page needed. Then another member of the product team, who hasn't produced a unit page, follows the guide alone to produce a second placeholder unit's page. They note where they got stuck.

**We'll know** when three things are true. A reporter records, submits and corrects a status change from the produced page, as they do from a page built for their unit. The page lists every Function the unit has and no other. The second team member produces a page from the guide without help. Then close A65 as confirmed for units whose reportables are entered as Functions, and Item 90 creates each later unit's page from the guide.

**If not** the page can't do something a unit page must do, or can't be kept listing every Function the unit has, or needs an engineer. If so, record what, add the work to Epic 23, and build that part as pages are built today. If nothing usable can be produced, close A65 as disproved. Take the generated page out of Epic 23 and raise its complexity, and ask the product team what building a page takes. Items 98, 96 and 90 then build each joining unit's page as pages are built today. Item 87 moves the units already in the product into data behind their built pages. Epic 32 is rescored only if building a page is harder than it is today. If the second team member can't produce a page from the guide alone, fix the guide where they got stuck, and try again.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- On the NIPR copy, Create Function creates a Function for an [FS2]-only unit, and the Function stores its [FS2] ID and links to it. The units already in the product still create and edit their Functions the same way.
- On the NIPR copy, Test Squad 2 is offered in the OPSCAP / SYSCAP INPUT TOOL, and its page lists exactly the Functions it has. A status change recorded, submitted and corrected from the page reaches the copy's published dataset once.
- The item's result lists every input, legacy [FS] dependency and hand step the page needs, and what it can't do yet, with no classified value.
- Another member of the product team has produced a second placeholder unit's page from the guide alone, or the points where they needed help are recorded as gaps in Epic 23.
- Epic 23's *Problem* no longer says a unit added as data has nowhere to report from.

---

## Item 98 — See a demo of my unit's page and settle it in our first meeting

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Probe · **For** unit reporter · **Tests** A70, *one demonstration settles what a unit reports*, A68, *the remaining units can be added within quarters*, and A69, *a new unit can report with what the product does today* · **Covers** no new case. Epic 23's case 23.9, *the unit page lists reportables in their order*, asserts that the page lists reportables in the order the unit's data gives. Epic 1's case 1.1, *a submitted report appears in the published dataset once*, asserts that the example reports reach the NIPR copy's published dataset · **Blocked by** Item 91

**As a** unit reporter at an operational unit joining the product, **I want** to see my unit's own page, with its reportables in our order, and try reporting on it in our first meeting with the product team, **so that** we settle what my unit reports in one session, instead of a meeting, a wait and a second meeting to review.

**Context**
This is the demonstration, not real reporting. It runs on the NIPR copy with placeholder status levels and example reports. Its aim is to settle in one meeting what the unit's page must hold. Real reporting in Secret production is Item 96, *Report my unit's real status through the product*.

The first unit is 4 EWS, one of MD3's units. The product team first met it remotely on 30 October 2026. It meets the unit in person on 5 or 9 November 2026. If Item 91's guide isn't ready by then, the product team uses that meeting to gather what 4 EWS's page needs. The demonstration then follows in a second meeting.

About 20 of CFC's roughly 35 operational units publish through the product. The product owner wants every operational unit presented to or retained by a command to publish, starting with MD3's units. Today, joining takes several meetings. In a first meeting, the product team asks the unit what it reports. If the unit doesn't have the answer to hand, it tells the product team afterwards. The product team then builds the unit's page. A second meeting reviews the page and gathers feedback. Each step waits on the one before. So each unit sits through several meetings before its reporters can try the product. This slice gathers what the page needs before the first meeting, and makes that meeting the demonstration. The unit sees its own page on the NIPR copy of the product. The product team records and submits example status changes and reports on it while the unit watches. The product team fixes what is wrong there and then. In the same session, the team and the unit's reporters learn what takes the unit from a page it can see, to one it can report from, to one it values and chooses to use. This slice builds the first demo page by following the guide from Item 91, *Spike and guide: get my unit's page generated from the template*. It waits for Item 91 because a joining unit can't be given reportables until Item 91 changes the action that adds them. As the guide says, the product team enters what the unit tells it as Functions in one layout group, and produces the unit's page from them. What this slice learns about producing a page goes into the guide. Whatever the page can't do for the unit, the product team builds the way unit pages are built today. NIPR lacks Warp Core Secret's markings. So the NIPR copy records a reportable's dissemination control but can't fully enforce it. Item 96, *Report my unit's real status through the product*, then adds the unit in Secret production, where its reporters report real status. Item 90, *See each new unit's status on the OPSCAP dashboard*, brings each later unit through the same demonstration.

**We ship**
- Before the unit's first meeting, the product team asks it for its job aids and reporting requirements, and for what its page needs. The page needs each of the unit's reportables and the unit's reporters. For each reportable, it needs whether it is OPSCAP or SYSCAP, its type if the unit knows it, its classification and dissemination control, the status levels it allows and its place in the unit's list. The product team reads the job aids on SIPR, because their rules may be classified. It builds the demo page from them before the meeting.
- If the unit sends nothing beforehand, the first meeting becomes a working session. There, the product team gathers what the page needs, builds the page on the NIPR copy and then demonstrates it. In the meeting, we ask for anything else the unit can't tell us beforehand. The unit only tells us what its page holds. It reports no status to the product team, and the examples in the meeting are never real status data.
- Only what the unit confirms may go on NIPR goes on the NIPR copy. The product team replaces anything classified, such as the real status levels, with the placeholder it roughly matches: FMC, PMC, NMC or Standby. Item 96 enters the real value, and only in Secret production.
- The product team enters the unit and its reportables as data on the NIPR copy, from what the unit told it. It enters each reportable as the guide says at the time. That is either a Function in one layout group or, once Item 133, *See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half*, is done, the reportable's type, with the unit's OPSCAP above its SYSCAP. The product team follows Item 91's guide to produce the first demo page from that data. The page lists its reportables in the unit's order, each with the status levels it allows (see Epic 23, *Keep each unit's list of systems as data, not code*). The unit's data records each reportable's classification and dissemination control, though the NIPR copy can't fully enforce it.
- In the meeting, the product team shows the unit its page. It records and submits example status changes and reports on the page while the unit watches. Reporters who have a Warp Core account get unit permission for the unit on the NIPR copy during the meeting. They then try the page themselves. The examples are never real status data.
- The unit may say something is wrong, such as the order of its reportables, a reportable's status levels or a missing reportable. Where it can, the product team fixes this on the NIPR copy during the meeting. It records the rest for Item 96. Anything the unit needs that the product doesn't do goes into an epic first, with a delivery item.
- For the unit, the product team records the date of each step from first contact to the demonstration, and how many meetings it took.
- The product team builds nothing new in the product, and it can take the unit off the NIPR copy again.

**Out of scope**
- Adding the unit in Secret production with its real status levels, and its reporters' real reports: Item 96.
- Each unit after the first: Item 90, once this slice shows the demonstration works.
- Enforcing a reportable's dissemination control in full on the NIPR copy: nothing, because NIPR lacks Warp Core Secret's markings. Item 96 enforces it in Secret production.
- Finding everything needed to produce a unit page, and the guide to it: Item 91.

**Test cases**
None of its own. Epic 23's case 23.9 asserts that the unit page lists reportables in the order the unit's data gives. Epic 1's case 1.1 asserts that each example report appears in the published dataset once.

**We believe** a unit can tell us, before its first meeting, what its reportables are and who its reporters are. For each reportable, that means its classification and dissemination control, status levels and order. We believe the unit can then settle these in one demonstration of its page. So it reaches its reporters with fewer meetings and less waiting than today (see A70). We think this because the product already works this way for about 20 units and the two commands they report to. Each unit's page is built from its reportables, with their classification and dissemination control. We also believe its reportables are of kinds the product already offers (see A69). And we believe units joining this way can all be added within the product owner's plan of months to quarters (see A68). The product team estimates that building a unit's page from the template takes less than a day. Most of the time goes on gathering requirements, training reporters and meetings with the unit. So MD3's units take about two months from November 2026.

**To find out** the product team works with 4 EWS, the first unit to join. It records whether the unit sent its job aids and reporting requirements beforehand. 4 EWS's reporting requirements are the special instructions (SPINS) of the component commands its crews deploy under. Each command sets its own required report fields in its SPINS. So the product team gets the current SPINS from those commands. It compares their required fields with the product's report fields. It also records what the unit could and couldn't tell it before the meeting. It records the date of each step from first contact to the demonstration, and later to the unit's first report in Secret production. The published dataset records that report's submission time, as Epic 1's case 1.1 asserts. In the demonstration, the product team notes what the unit changed. It asks the unit's reporters what they could and couldn't do. It also asks what else must be settled before they report through the product. The product team then uses its own records to compare the number of meetings and days with those of the units it has met so far.

**We'll know** when the unit settles what it reports in the demonstration, with no further meeting to review its page. Its reporters must also name nothing the product can't do. Then close A70 as confirmed, and Item 90 brings every later unit through the same demonstration. If its reportables needed nothing new, close A69 as confirmed. If, at the pace this unit took, the roughly 15 units fit the product owner's plan, close A68 as confirmed.

**If not** if the unit can't tell us what its page needs before the meeting, ask it what stops it. Then decide with the product owner what we can actually collect from a unit and configure as the input that generates its page. Or decide whether generating a page from that input is viable at all. If the demonstration still leaves a second meeting, close A70 as disproved and record what the second meeting settled. Ask the product owner whether each unit should keep that meeting. If the unit needs something the product doesn't offer, close A69 as disproved for that need. Add the need to Epic 32 or a new epic, with a delivery item. If one unit's pace doesn't fit the plan, close A68 as disproved and rescore Epic 32's complexity. Then raise the work on the step that took longest, such as building the page from the template.

**Done when**
- The first unit has had its demonstration on the NIPR copy, on a demo page produced from Item 91's guide. The page lists its reportables in its order, with example status changes and reports recorded and submitted on it.
- The item's result records what the unit told us, what it changed in the demonstration, the date of each step, the count of meetings and its reporters' answers, with no classified value.

---

## Item 133 — See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Delivery · **For** unit reporter · **Covers** 23.12, 23.13, 23.15–23.17, 23.19, 23.20 · **Blocked by** Item 91, *Spike and guide: get my unit's page generated from the template*

**As a** unit reporter in a unit joining the product, **I want** each of my unit's reportables entered as the type it is, with its OPSCAP in the top half of my unit's page and its SYSCAP in the bottom half, **so that** I report my unit's OPSCAP and its SYSCAP each from its own part of the page.

**Context**
Item 91 produces a joining unit's page from the template. To keep the spike small, it enters every reportable as a Function and lists them all in one section. The product's data keeps reportables as five types: Missions, Functions, Systems, Subsystems and Components. On 10 November 2026 the product team decided that the template should describe each reportable as one of four of these types. An OPSCAP reportable is a Mission or a Function. A SYSCAP reportable is a System or a Subsystem (see *Reportable type* in spec.md's glossary). When the unit doesn't say which, an OPSCAP reportable is a Function and a SYSCAP reportable is a System. The product team chose these middle types because they map cleanly to what units report. They also leave room to roll Functions up into a Mission, or break a System into Subsystems, when someone needs it. Neither change means entering the reportable again. The unit page then lists the unit's OPSCAP in its top half and its SYSCAP in its bottom half.

A joining unit is added only as an [FS2] Squadron. But the engineers found that the Create Mission, Create System and Create Subsystem actions still ask for the legacy [FS] Squadron. So this slice moves those three actions to [FS2] Squadron, as Item 91 does for Create Function. Item 100, *Get my joining unit's changes made from one squadron type*, covers the rest: Create Component, the resource management pages and retiring the legacy type.

Item 96, *Report my unit's real status through the product*, waits for this slice. That way, the first joining unit enters Secret production with each reportable's type. Nothing has to be entered again once its reporters report. Item 98, *See a demo of my unit's page and settle it in our first meeting*, can go ahead before this slice, because the NIPR copy can be changed again. Item 87, *Get a new reportable offered without waiting on an engineer*, later moves the units already in the product onto generated pages, and so onto this layout.

**We ship**
- The template takes each reportable as OPSCAP or SYSCAP. For an OPSCAP reportable it offers Mission or Function, and it is a Function unless the product team picks Mission. For a SYSCAP reportable it offers System or Subsystem, and it is a System unless the product team picks Subsystem. Component is not offered.
- The Create Mission, Create System and Create Subsystem actions take an [FS2] Squadron instead of an [FS] Squadron, as Item 91 does for Create Function. Each is checked from every page that launches it, and directly in Foundry. A reportable created for a placeholder unit stores its [FS2] ID and links to it. The units already in the product still create and edit their reportables the same way.
- If a reportable doesn't say whether it is OPSCAP or SYSCAP, saving it is refused. The refusal names the missing value, as it does for a missing status level or classification.
- The generated unit page has two halves. The top half, labelled OPSCAP, lists all the unit's OPSCAP reportables, Missions and Functions together, in the order its data gives. The bottom half, labelled SYSCAP, lists all its SYSCAP reportables, Systems and Subsystems together, in the order its data gives. A half with no reportables says the unit has none. Each reportable appears in exactly one half, and no other unit's reportable appears. The engineers choose how each half reads its reportables, such as one layout group for each half. The guide says how.
- Changing a reportable from one type to the other within OPSCAP, or within SYSCAP, leaves it in its half at its place. Its drafts and reports are unchanged.
- Item 91's guide says how to choose each reportable's type, gives the defaults, and says which half lists each type.
- Like every unit page, the page asks the shared identity service for unit permission. It shows each reportable only to users allowed to see its classification (see Epic 6, *Change only the units I have permission for*, and Epic 9, *Show each reportable only to people cleared for it*). Only the product team holds edit rights on the data.
- It is built with Warp Core's low-code tools. The units already in the product keep their built pages, so the slice can be taken down again without touching them.

**Out of scope**
- Showing Functions under the Mission they serve, or Subsystems under their System: nothing yet. Each half lists its reportables without nesting. Starting from the middle types leaves room for it once a unit or reader needs it.
- Giving a joining unit Components: nothing.
- Moving Create Component and the resource management pages to [FS2] Squadron, and retiring the legacy type: Item 100.
- Moving the units already in the product onto generated pages: Item 87.
- Publishing a reportable's type: nothing. This slice adds no field to the published dataset.
- A weapon system ID on each reportable: Item 135, *Join my command's data to each EW squadron's systems by weapon system ID*.

**Test cases**
Copied from Epic 23 in test-cases.csv. Make any change there first.

**23.12 · Success · OPSCAP defaults to Function and SYSCAP to System**
- **Given** The product team enters Capability 1 for Unit C as OPSCAP and System 5 as SYSCAP, and gives neither a type
- **When** They save them in the data
- **Then** Capability 1 is a Function and System 5 is a System

**23.13 · Success · The unit page splits OPSCAP above SYSCAP**
- **Given** Unit C has Mission 1 and Function 1, which are OPSCAP, and System 5 and Subsystem 1, which are SYSCAP, and the change is released
- **When** A reporter with unit permission for Unit C opens its page
- **Then** The top half, labelled OPSCAP, lists Mission 1 and Function 1. The bottom half, labelled SYSCAP, lists System 5 and Subsystem 1. Each half lists its reportables in the order the data gives, and the reporter can record a status change of each

**23.19 · Failure · A reportable without a choice of OPSCAP or SYSCAP is refused**
- **Given** A reportable for Unit C without a choice of OPSCAP or SYSCAP
- **When** The product team saves it in the data
- **Then** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.15 · Empty · An empty OPSCAP half says the unit has none**
- **Given** Unit C has SYSCAP reportables but no OPSCAP reportable
- **When** A reporter with unit permission for Unit C opens its page
- **Then** The OPSCAP half says Unit C has none, and the SYSCAP half lists its reportables

**23.20 · Empty · An empty SYSCAP half says the unit has none**
- **Given** Unit C has OPSCAP reportables but no SYSCAP reportable
- **When** A reporter with unit permission for Unit C opens its page
- **Then** The SYSCAP half says Unit C has none, and the OPSCAP half lists its reportables

**23.16 · In progress · Changing a system's type keeps its place and drafts**
- **Given** The reporter has a draft for System 5 waiting
- **When** The product team changes System 5 from a System to a Subsystem, and releases the change
- **Then** System 5 is still listed in the bottom half, at its place. The draft and every report are unchanged

**23.17 · Reverted · A system's type changed back keeps its reports**
- **Given** The product team changed System 5 from a System to a Subsystem, and System 5 has published reports
- **When** They change it back to a System, and release the change
- **Then** System 5 is a System again, in the bottom half at its place. Its reports are unchanged

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- On the NIPR copy, Create Mission, Create System and Create Subsystem each create a reportable for an [FS2]-only unit. Each reportable stores its [FS2] ID and links to it. The units already in the product still create and edit their reportables the same way.
- On the NIPR copy, a placeholder unit's page lists its OPSCAP in its top half and its SYSCAP in its bottom half, with a reportable of each of the four types. A status change recorded and submitted from each half reaches the copy's published dataset once.
- A member of the product team who hasn't done it before enters a reportable of each type using only the guide.
- The glossary's *Reportable type* no longer says it is not yet delivered for joining units.

---

## Item 96 — Report my unit's real status through the product

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Probe · **For** unit reporter at the newly onboarded unit · **Tests** A69, *a new unit can report with what the product does today* · **Covers** no new case. Epic 23's case 23.8, *a unit added as data gets a generated page*, asserts the page generated from the unit's data. Epic 1's case 1.1, *a submitted report appears in the published dataset once*, asserts that the reports this slice counts reach the published dataset · **Blocked by** Item 98, Item 133, *See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half*

**As a** unit reporter at the first operational unit newly onboarded to the product, **I want** my unit and its reportables in the product on a page generated from its data, and I want to report a real status change through it, **so that** I find out whether it does what my commands need and can tell the product team what is missing.

**Context**
This is real reporting, not the demonstration. It runs in Secret production with the real status levels. The unit's own reporters submit real status to find out whether the product does what the unit's commands need. Its users are the reporters at the newly onboarded unit, who have never reported through the product. They are not the reporters at the roughly 20 units that already publish. Item 97, *How do reporters feel about reporting through the product?*, covers how reporters at those units feel about the product. Item 98, *See a demo of my unit's page and settle it in our first meeting*, is the demonstration on the NIPR copy that settles the unit's page first.

About 20 of CFC's roughly 35 operational units publish through the product. The product owner wants every operational unit presented to or retained by a command to publish. The plan is to make one unit demoable, then iterate until it is valuable to its commands. Then come the next units, starting with MD3's. Item 98, *See a demo of my unit's page and settle it in our first meeting*, shows the first unit its page on the NIPR copy of the product. There, the unit settles its reporters and its reportables, with their status levels, classification and order. Item 91, *Spike and guide: get my unit's page generated from the template*, finds what the template needs to generate a unit's page and writes the guide to it. This slice adds the first unit to Secret production as data, using what its demonstration settled. That data generates the unit's page. The slice then gives the product to the unit's reporters for real reporting. The aim is to make the generated page usable and learn what reporters can and can't do. Item 133, *See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half*, comes first. So the unit enters Secret production with each reportable's type, and its page lists its OPSCAP above its SYSCAP. Then nothing has to be entered again once its reporters report. Next, Item 90, *See each new unit's status on the OPSCAP dashboard*, adds the next units the same way to see whether it scales. Item 87, *Get a new reportable offered without waiting on an engineer*, moves the units already in the product into data, fewest reportables first.

**We ship**
- The product team adds the unit from Item 98's demonstration as data. Each reportable keeps the type, classification, status levels and order the demonstration settled. That data generates the unit's page, as Item 91 does on the NIPR copy. If Item 91 shows a page can't be generated, the product team builds the unit's page the way unit pages are built today. The demonstration used placeholders for the real status levels. The real levels are entered here, only in Secret production. It reaches reporters through a release.
- The unit's command with tactical control is recorded, as it is for units today. The activity dashboard then shows the unit's activity under that command (see Epic 31, *Keep reports reaching my command's network*).
- The unit's reporters get unit permission from the shared identity service, like every reporter (see Epic 6, *Change only the units I have permission for*). Each reportable is shown only to users allowed to see its classification (see Epic 9, *Show each reportable only to people cleared for it*).
- The reporters named in the demonstration record and submit real status changes through the product.
- Nothing new is built for the unit. If its reporters need something the product doesn't do, it goes into an epic first, with a delivery item.
- It is built with Warp Core's low-code tools. The unit can be taken out again, and its reports stay in the published dataset.

**Out of scope**
- Settling the unit's reportables and reporters, and its demonstration on the NIPR copy: Item 98.
- The units after the first, and recording each unit's command in the data: Item 90.
- Finding what the template needs, and the guide to creating a unit page from it: Item 91.
- Moving the units already in the product into data: Item 87.
- Getting the unit's reports to Maven Top Secret: Item 89. They reach Maven Secret with no work from developers.

**Test cases**
None of its own. Epic 1's case 1.1 asserts that each report the unit submits appears in the published dataset once.

**We believe** a unit joining the product can report its OPSCAP and SYSCAP to its commands with what the product does today (see A69).

**To find out** the product records each report the unit submits in the published dataset, with its reporter and submission time. Over the sample period after the unit is added in Secret production, we count the unit's reports there. We also ask its reporters, and only its reporters, what they could and couldn't do to report to their commands. We ask whether they still sent its status any other way.

**We'll know** when the unit's reporters submit its status changes through the product and name nothing they can't do. Close A69 as confirmed: the unit is usable on its generated page, and Item 90 adds the next units.

**If not** close A69 as disproved for what they name. Add each missing need to Epic 32 or a new epic with a delivery item. Iterate the first unit until it is valuable to its commands before adding the next.

**Done when**
- In Secret production, the unit's reporters have submitted reports through the product. Each report appears in the published dataset once. The unit's activity shows under its command on the activity dashboard.
- The item's result records the reporters' answers and the count of the unit's reports.

---

## Item 90 — See each new unit's status on the OPSCAP dashboard

**Epic** Epic 32 — Get the status of every operational unit presented to or retained by my command · **Kind** Delivery · **For** watch officer · **Covers** 32.1–32.5, 32.13, 32.21 · **Blocked by** Item 96

**As a** watch officer, **I want** each operational unit presented to or retained by my command to show at its reported status on the OPSCAP dashboard, from the published dataset, **so that** I read its status there instead of calling the unit.

**Context**
Today the OPSCAP dashboard shows only the units that already publish. So a watch officer gets every other unit's status second-hand. The product team runs the dashboard on Warp Core Secret and Warp Core Top Secret. It serves readers who need CFC's units' status and nothing more, and it reads the published dataset. This slice adds to the dashboard the operational units that don't publish yet, after the first. Each unit publishes, and its status shows on the dashboard beside the units already there. Commands such as CSpOC and NSDC need more than CFC's status to decide. So they build their own products on the published dataset. MD3's component commands build theirs on Maven, but the dashboard isn't on Maven. That is because each instance of the platform would need its own install, and every change would be made by hand in each (see *What subscribers build* in spec.md, and A72, *readers who need only CFC's status read it on the OPSCAP dashboard*). Their reports reach Maven Secret with no work from developers. Item 89, *Read every report on Maven Top Secret, beside each unit's status*, gets them to Maven Top Secret.

A unit must be in the product before it can publish. Item 91, *Spike and guide: get my unit's page generated from the template*, keeps a joining unit as data, with a page generated from that data. Item 91 also writes the guide that this slice follows to create each unit's page. Item 96, *Report my unit's real status through the product*, makes the first joining unit usable that way in Secret production. This slice adds the next units the same way, to see whether the approach scales. It adds a whole unit as data, with the command that has tactical control of it and its reporters' permissions. It also retires a unit that stops reporting. Before the product team adds a unit, the unit settles its reportables and reporters in a demonstration of its page on the NIPR copy of the product. Item 98, *See a demo of my unit's page and settle it in our first meeting*, does this for the first unit. The product team then adds the unit with what it settled there. Units join in the order that Item 56, *Which operational units, and which of their statuses, does each command need?*, gives. MD3's units come first: the electronic warfare units that CFC is presenting to component commands. 3 and 5 SOPS are out of scope for now, because of their classification. Item 87, *Get a new reportable offered without waiting on an engineer*, moves the units already in the product into data, starting with those that have the fewest reportables.

**We ship**
- Once the unit publishes, its reportables show at their reported status on the OPSCAP dashboard on Warp Core Secret and on Warp Core Top Secret, beside the units already there. Each reportable shows only to users allowed to see it (see Epic 9, *Show each reportable only to people cleared for it*). If the dashboard doesn't pick up a new unit from the published dataset on its own, the product team adds it there in the same release.
- The product team adds a unit and its reportables as data, with Warp Core's own data tools. This needs no code change. The unit still reaches reporters through a release. Only the product team can edit the data. A unit that anyone else adds is refused.
- The same data records the command with tactical control of the unit. The activity dashboard reads this to show the unit's activity under that command (see Epic 31, *Keep reports reaching my command's network*). This includes the first unit's command, which Item 96 recorded the way commands are recorded today. The tests use placeholder commands.
- The unit's reporters report from its unit page. If Item 91 shows that a page can be generated from the unit's data, the page is generated that way (see A65, *a unit's page can be generated from its data*). If it can't, the product team builds the page, as unit pages are built today.
- The unit's reporters get unit permission from the shared identity service, as every reporter does. A user without it sees the unit's page as read-only, and is told to ask its unit administrators for it (see Epic 6, *Change only the units I have permission for*).
- A unit added with no reportables lists none, and no status change can be recorded for it.
- A retired unit is no longer offered for new status changes. Its reports stay in its history and in the published dataset.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Getting the unit's reports to Maven Top Secret: Item 89. They reach Maven Secret with no work from developers.
- The OPSCAP dashboard on Maven: nothing. The component commands there read the published dataset in their own products (see *What subscribers build* in spec.md). Item 56 asks whether a command that needs only CFC's status reads only on Maven.
- Which units to add first: Item 56.
- 3 and 5 SOPS: nothing. They are out of scope for now, because their classification keeps their status out of the product.
- The first unit: Item 96.
- Moving the units already in the product into data: Item 87.
- How a unit's demonstration on the NIPR copy is run: Item 98.

**Test cases**
Copied from Epic 32 in test-cases.csv. Make any change there first.

**32.1 · Success · A new unit reports and shows on the activity dashboards**
- **Given** Unit C is not in the product. Command 1 has tactical control of it, and it has System 5, which allows FMC and NMC
- **When** The product team adds Unit C with System 5 and Command 1, and a reporter with unit permission for Unit C records and submits a status change of System 5
- **Then** The report appears in the published dataset, and each network's activity dashboard shows Unit C's activity under Command 1

**32.2 · Failure · Only the product team may add a unit**
- **Given** A user who is not on the product team
- **When** They try to add a unit in the data
- **Then** No change is offered, and a unit added anyway is refused

**32.3 · In progress · A new unit is view-only until permission is given**
- **Given** Unit C has been added, and a user has no unit permission for it yet
- **When** They open Unit C's page
- **Then** The page is read-only. Its title ends "(View Only)", and its banner says they may not change Unit C's data and that Unit C's unit administrators can give them unit permission

**32.4 · Empty · A new unit with no reportables**
- **Given** Unit C has been added with no reportables
- **When** A reporter with unit permission for Unit C opens its page
- **Then** No reportables are listed, and no status change can be recorded

**32.5 · Reverted · A retired unit keeps its reports**
- **Given** Unit C has published reports, and it stops reporting through the product
- **When** The product team retires Unit C
- **Then** Unit C is no longer offered for new status changes. Its reports stay in its history and in the published dataset

**32.13 · Success · A new unit appears on the OPSCAP dashboard on Warp Core Secret**
- **Given** Unit C has been added, and has published a report for System 5 at NMC
- **When** A user allowed to see System 5 opens the OPSCAP dashboard on Warp Core Secret
- **Then** They see Unit C with System 5 at NMC, beside the units already there

**32.21 · Success · A new unit appears on the OPSCAP dashboard on Warp Core Top Secret**
- **Given** Unit C has been added, and has published a report for System 5 at NMC
- **When** A user allowed to see System 5 opens the OPSCAP dashboard on Warp Core Top Secret
- **Then** They see Unit C with System 5 at NMC, beside the units already there

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- On the NIPR copy, the product team adds and retires a placeholder unit. In Secret production, it adds the next unit Item 56 names, and a reporter with unit permission submits a report. Once it is released, the report shows at its status on the OPSCAP dashboard on Warp Core Secret and Warp Core Top Secret, read from the published dataset. The report also shows on each network's activity dashboard under its command.
- Epic 32's *Problem* no longer says the product team adds each unit in code.

---

## Item 143 — Have my report's classification start at the one my unit uses most, at the units that report most

**Epic** Epic 51 — Start my report's classification at the one my unit uses most · **Kind** Delivery · **For** unit reporter · **Covers** 51.7 · **Blocked by** Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's*

**As a** unit reporter at a unit that submits many reports, **I want** each report's classification to start at the one my unit's reports use most, as 10 SOPS's reporters have it, **so that** I don't set the same classification and dissemination control on every report.

**Context**
Item 142 gives 10 SOPS a report classification default. Item 142 also counts each unit's published reports at each classification and dissemination control. It ranks the units by how many reports they submitted. This item measures 51.V1, *Outcome reached*, over the sample period after Item 142 went live. If 10 SOPS gained, this item uses Item 142's count to set a default for each of the units that submit the most reports. If Item 142 deleted Epic 51, this item is withdrawn.

**We ship**
- Over the sample period, the product team takes 51.V1's count from the product's data and asks the reporters it names. It records the result where the case says.
- If 51.V1 succeeds and the product owner agrees, the product team uses Item 142's ranked count to name the units that get a default. These units submit the most reports, and their reports mostly use one classification other than their reportables' classification. For each unit, the team sets the default to the classification and dissemination control that the unit's own reports used most. It never sets a default higher than the unit's reportables' classification.
- Each unit's drafts start at its own default. A unit with no default is unchanged.
- If 51.V1 fails, no other unit gets a default. The product team does what 51.V1's *If not* says first.
- We build it with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Units whose reports mostly use their reportables' classification: nothing, because Epic 29's default already starts them there.

**Test cases**
Copied from Epic 51 in test-cases.csv. Make any change there first.

**51.7 · Success · Each unit's drafts start at its own default**
- **Given** 10 SOPS's report classification default is SECRET with the REL TO ACGU caveat, and Unit C's is SECRET with the NOFORN caveat
- **When** A reporter at each unit records a status change, which drafts its report
- **Then** Each draft's report classification starts at its own unit's default

**Done when**
- An automated test for 51.7, citing its ID, fails against a stub and passes against the product.
- 51.V1 is recorded as measured.
- In the running product, a new draft at each named unit starts at its own default.

---

## Item 87 — Get a new reportable offered without waiting on an engineer

**Epic** Epic 23 — Keep each unit's list of systems as data, not code · **Kind** Delivery · **For** unit reporter · **Covers** 23.1, 23.2, 23.5, 23.6, 23.10, 23.11 · **Blocked by** Item 90

**As a** unit reporter, **I want** the product to offer me a reportable my unit gains, or a change to the status levels a reportable allows, once the product team adds and releases it, without waiting on an engineer, **so that** I report it through the product instead of by phone or email.

**Context**
What each unit already in the product reports is set partly in the product's code: its reportables, their status levels and classification. Its unit page is built for it too. So every change needs an engineer and a release, and has taken the product team a few days. Until the change is made, the reporter reports the reportable the old way, and subscribers don't find it in the published dataset. Item 91, *Spike and guide: get my unit's page generated from the template*, keeps a joining unit as data and generates its page from that data. Item 96, *Report my unit's real status through the product*, makes the first joining unit usable that way in Secret production. Item 90, *See each new unit's status on the OPSCAP dashboard*, adds the next units the same way. This slice moves each unit already in the product into the same data and onto a page generated from it. That way, the product team makes each change with Warp Core's own data tools. A page generated from the template already reads its unit's reportables from the data. So moving a unit onto one may be all this slice needs, and the rest of what it ships may come with it. Those units already publish, so moving them is worth doing only once it is proven on joining units. So this slice waits until Item 90 has shown that joining units report from pages generated from their data. The slice is then re-evaluated: what is left to build, and which units to move. The changes stay with the product team for now. Only its members hold edit rights on the data, so the product team uses the data tools and the guide itself first. Nobody outside the team makes the changes until the product owner names someone and that person's command agrees to make them. No command has agreed yet (see Epic 38, *Add my unit's reportables without the product team*). The product runs on the NIPR copy and in Warp Core Secret, so the move, the data tools and the guide work on both. Running the product on the TOP SECRET network is a separate epic, Epic 41, *Report my unit's status on the TOP SECRET network*. If the product is handed to another team, that team maintains the data from the guide Item 91 writes. So this slice adds to that guide each kind of change it makes possible, and keeps the guide correct as the units move. Moving a page can be very hard for some units. So units move one at a time, fewest reportables first, starting with 15 SPSS, which has one reportable. A unit whose page would cost more to move than to keep keeps its built page. So does every unit if Item 91 shows a page can't be generated. That built page reads its reportables from the data instead. This slice is the rest of Epic 23. Item 62, *What does a reportable missing from the product cost?*, takes the baseline for what a missing reportable costs before this slice launches.

**We ship**
- Each unit already in the product moves into the data Item 91 keeps, on the NIPR copy and in Secret production. That data holds the unit's reportables, each with its status levels, classification and place in the unit's list. The unit's page is then generated from that data, as a joining unit's is. Units move one at a time, fewest reportables first. Each is checked on the NIPR copy and released before the next. The real status levels are entered only in Secret production. The NIPR copy and the tests use placeholder levels.
- The move leaves each unit's page listing the same reportables, in the same order, with the same status levels. Its drafts, history and reports are unchanged, and nothing in the published dataset changes.
- Every part of the product that offers, records or hides a reportable reads it from the data (see Epic 9, *Show each reportable only to people cleared for it*, and Epic 10, *Record a status change*).
- The product team adds, changes and retires a unit's reportables with Warp Core's own data tools, with no code change. It follows the rules Item 91 sets on the data. Each change still reaches reporters through a release. Only members of the product team hold edit rights on the data.
- Changing a reportable's classification, with its dissemination control, also changes the classification of each of its earlier status changes. So who may see them changes too. Each report keeps the classification its reporter gave it.
- A retired reportable is no longer offered for new status changes. Its reports stay in the unit's history and in the published dataset.
- Adding a reportable leaves the drafts already waiting unchanged.
- A unit whose page is too hard to move keeps its built page, and so does every unit if Item 91 shows a page can't be generated. That built page reads its reportables from the data.
- The guide from Item 91 says how to move a unit already in the product into the data. It also says how to add a reportable, change its status levels, change its classification and retire it. So another member of the product team, or a team taking over, makes each change from the guide alone. Whatever this slice changes about adding a unit, it also changes in the guide.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Generating a page from a unit's data, the rules the data keeps, and the guide's first version: Item 91.
- Edit rights for anyone outside the product team: nothing until the product owner names them, then Epic 38.
- Adding a whole unit and the command with tactical control of it: Epic 32, in Item 90.
- A form for people outside the product team: Epic 38.
- Running the product, with its unit data and generated pages, on the TOP SECRET network: Epic 41.
- Measuring what a missing reportable costs: Item 62.

**Test cases**
Copied from Epic 23 in test-cases.csv. Make any change there first.

**23.1 · Success · A system added as data is offered without code**
- **Given** Unit A gains System 4, which allows FMC and NMC
- **When** The product team adds System 4 to Unit A, with its status levels and classification, in the data, releases the change, and the reporter then records a status change
- **Then** System 4 is offered, with only FMC and NMC, and no code was changed

**23.2 · Success · A status level removed in the data is no longer offered**
- **Given** System 1 no longer allows PMC
- **When** The product team removes PMC from System 1 in the data
- **Then** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**23.5 · In progress · Adding a system leaves waiting drafts unchanged**
- **Given** The reporter has a draft for System 1 waiting
- **When** The product team adds System 4 to Unit A
- **Then** The draft is unchanged, and System 4 is offered for the next status change

**23.6 · Reverted · A retired system keeps its reports**
- **Given** System 4 has published reports
- **When** The product team retires it
- **Then** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**23.10 · Success · A unit moved from code into data keeps its page and reports**
- **Given** Unit A is in the product's code, with a page built for it listing System 1 above System 2, a draft for System 1 waiting, and published reports
- **When** The product team moves Unit A into the data, and releases the change
- **Then** Unit A's page is generated from its data, and lists System 1 above System 2, with the status levels each allowed before. The draft, the history and every report are unchanged, and nothing in the published dataset changes

**23.11 · Success · A reclassified system reclassifies its status changes, not its reports**
- **Given** System 1 is classified SECRET with the NOFORN caveat, and has earlier status changes and published reports, one of them classified lower than System 1
- **When** The product team changes System 1's classification to SECRET with the REL TO FVEY caveat in the data, and releases the change
- **Then** System 1 and each of its earlier status changes show SECRET with the REL TO FVEY caveat. Each report keeps the classification its reporter gave it

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- No unit, reportable, status level or classification is left in the product's code.
- On the NIPR copy and in Secret production, each unit's page, generated or built, lists what it listed before the move. In Secret production, the product team uses Warp Core's own data tools to add a reportable to the test squad, remove a status level and retire a reportable. Each is offered or withdrawn once released, with no code change.
- A member of the product team who hasn't made these changes before makes each kind of change on the test squad from the guide alone. The guide is fixed wherever they got stuck.
- Epic 23's *Problem* no longer says what a unit reports is set partly in code.

---

## Item 130 — Read only the reports that still stand from one published output

**Epic** Epic 49 — Read only the reports that still stand, without my command building a filter · **Kind** Delivery · **For** watch officer · **Covers** 49.1–49.11 · **Blocked by** Item 103, *Invalidate a report whose status change was wrong*

**As a** watch officer, **I want** my command's product to read only the reports that still stand, **so that** I never read an invalidated report as current.

**Context**
Today the published dataset has two parts. The published reports hold every version of every report. The published reportables hold each reportable with its reported status. Each published report's latest version is marked. Item 103 adds a field that marks an invalidated report's last version invalid. That version becomes the report's latest. So a command's product that shows each report at its latest version would show an invalidated report as current, unless its development team filters on the new field. This slice adds a third part, the current reports, so a command only has to point its product at it. Subscribers will build on this new output, so it can't be changed or removed once released. Before launch, Item 129, *Which commands' products would show an invalidated report as current?*, asks the subscribers' development teams which products need it.

**We ship**
- A new published output, the current reports. It holds each report's latest version, and only when that version is not marked invalid. Drafts and dismissed drafts are never in it, because they are never published.
- It has exactly the published reports' fields, with the same names and types. The engineers choose whether it is its own dataset or another schema on the published dataset. Either way, a product must be able to read it in place of the published reports without remapping.
- It changes in the same step as the published reports. When a version is published, the current reports take it in the same step. When a submission fails to publish, they don't change.
- Each row keeps its report's classification and caveats. So the current reports show a report only to people allowed to see it in the published reports (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- It reaches Maven Secret and crosses the diode to Warp Core Top Secret, beside the published reports.
- The published reports and the published reportables don't change.
- Before it is released, the product team tells each subscriber's development team about it, along with Item 103's notice about the invalid field. The team gives its name, says it holds each report's latest version that is not invalid, and says it has the published reports' fields. The product owner names the subscribers.
- Built with Warp Core's low-code tools.

**Out of scope**
- The field that marks a report invalid: Item 103.
- Invalidating with a replacement: Item 128, *Invalidate a wrong report and submit its replacement in one step*.
- Pointing each command's product at the current reports: nothing, because their development teams do it themselves (see *What subscribers build* in spec.md).
- Moving the OPSCAP dashboard onto the current reports: nothing, because Item 105, *See only valid reports on the OPSCAP dashboard*, filters on the invalid field instead.

**Test cases**
Copied from Epic 49 in test-cases.csv. Make any change there first.

**49.1 · Success · Current reports hold each report's latest version only**
- **Given** 4 SOPS published report R1 of All EHF C2 Node Systems at FMC, then report R2 of All EHF C2 Node Systems at NMC, and corrected R2 once
- **When** A subscriber reads the current reports
- **Then** R1 is there once, at its only version, and R2 once, at its second version. No earlier version of either is there

**49.2 · Success · An invalidated report leaves the current reports**
- **Given** 4 SOPS published report R1 of All EHF C2 Node Systems at FMC and report R2 at NMC, then invalidated R2
- **When** A subscriber reads the current reports
- **Then** The current reports hold R1 and not R2

**49.10 · Success · An invalidated report stays in the published reports, marked invalid**
- **Given** 4 SOPS published report R1 of All EHF C2 Node Systems at FMC and report R2 at NMC, then invalidated R2
- **When** A subscriber reads the published reports
- **Then** The published reports still hold both versions of R2, with the last marked invalid

**49.3 · Success · A replacement swaps into the current reports in one step**
- **Given** 4 SOPS published report R1 of All EHF C2 Node Systems at FMC and report R2 at NMC, then invalidated R2 with a replacement, R3 at PMC (see Epic 11's case 11.12, "invalidated with a replacement in one step")
- **When** A subscriber reads the current reports
- **Then** R1 and R3 are there, and R2 is not. R2 left and R3 arrived in the same step

**49.4 · Success · Current and published reports have the same fields**
- **Given** The published reports and the current reports
- **When** Their fields are compared
- **Then** Both have the same fields, with the same names and types

**49.5 · Failure · A failed publish leaves the current reports unchanged**
- **Given** 4 SOPS has report R1 in the current reports, and submitting a new report of All EHF C2 Node Systems fails to publish (see Epic 30, "Get a failed submission fixed without reporting it", in spec.md)
- **When** A subscriber reads the current reports
- **Then** They hold R1 as before, and nothing of the failed report

**49.6 · Failure · Current reports hide what the user isn't cleared for**
- **Given** A user cleared for SECRET with the REL TO FVEY caveat only, and 4 SOPS has a current report whose classification carries the NOFORN caveat
- **When** They read the current reports
- **Then** The report is not shown to them, as in the published reports

**49.7 · Empty · No current reports for a unit whose only report is invalidated**
- **Given** Unit A's only report has been invalidated
- **When** A subscriber reads the current reports
- **Then** They hold nothing for Unit A

**49.11 · Empty · No current reports for a unit that never published**
- **Given** Unit A has never published a report
- **When** A subscriber reads the current reports
- **Then** They hold nothing for Unit A

**49.8 · In progress · Current reports hold nothing of a waiting draft**
- **Given** 4 SOPS has report R1 of All EHF C2 Node Systems published, and a draft for All EHF C2 Node Systems waiting
- **When** A subscriber reads the current reports
- **Then** They hold R1 and nothing of the draft

**49.9 · Reverted · A cancelled invalidation keeps the current report**
- **Given** 4 SOPS has report R2 in the current reports, and the reporter chose to invalidate it
- **When** The reporter cancels before confirming
- **Then** R2 is still in the current reports, at its latest version

**Done when**
- Each case above has an automated test that cites its ID. Each test fails against a stub and passes against the product.
- In Secret production, on the test squad, a reporter invalidates a report. The current reports leave it out, and the published reports keep every version of it.
- The current reports arrive in Maven Secret and in Warp Core Top Secret, with the same fields. The item's result records this beside A55, *a field added on SECRET reaches TOP SECRET*.
- Before release, each subscriber the product owner named confirms that its development team has been told about the current reports. The item's result records who was told and when.
- The glossary's *Published dataset* entry says the current reports are not yet delivered. That is no longer true, so the words are removed.

---

## Item 124 — Find every copy of the product's apps from one directory

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.10 · **Blocked by** nothing

**As a** unit reporter, **I want** the team that runs the product to find every copy of each of its apps from one directory, **so that** a team that doesn't know where each copy lives can still fix the problems I report after handoff.

**Context**
The product is several apps. Today they include the OPSCAP / SYSCAP INPUT TOOL and the OPSCAP dashboard. They also include two apps for managing who has permission to what. FS2 Self Service is the legacy one. In it, unit operators manage their own users and who has permission to their units. FS2 Management is newer and serves admins. It has more controls for managing users and groups, and moves away from units. Behind the scenes, groups in FS2 Management map to FS2 Self Service's units, so the legacy app still works. Each app runs on one or more networks: NIPR, SIPR and JWICS. On each network it has copies in environments such as Dev, Staging and Prod. Rise8 knows where each copy lives, but nothing written down says so. A team taking over would have to ask Rise8, or search each network, before it could even open the copy that has the problem. This slice starts the directory now, so it grows with each app instead of being written at handoff. On 29 October 2026 the product team created the directory's Notepad page in Warp Core on NIPR, as a template. It has a section for each app and a row for each network and environment, but nothing is filled in yet. This slice fills it in with where each copy is today. Item 65, *Find the Warp Core resource behind anything on a unit page*, maps what lies behind a unit page once the team has opened it. Item 66, *Find the fix for a reported problem from its notification*, writes the triage guide. Item 67, *Give the team taking over the access it needs*, gives the team access to each copy.

**We ship**
- The directory is the Notepad page *Product app directory* in Warp Core on NIPR. The product team can keep it up to date after handoff without code.
- A section for each app the product team runs today: the OPSCAP / SYSCAP INPUT TOOL, the OPSCAP dashboard, FS2 Self Service and FS2 Management. Each section says in one line who uses the app and what job they do with it.
- In each section, a row for each network and environment: NIPR, SIPR and JWICS, each with Dev, Staging and Prod. Each row links to the copy as it is today. Where there is no copy, the row says "None", so a reader knows it wasn't missed.
- Each row's notes say what a maintainer needs to use that copy. For a copy that checks permissions, the notes include the FS environment it checks against today. On NIPR, that is FS Dev for Dev, FS Integration for Staging and FS Prod for Prod, until Item 123, *Keep my permissions working on each copy of the product while changes are tried*, moves them.
- The page names its owner, the date it was last updated, and who updated it.
- The product team adds an entry when it builds an app or a copy, changes it when a copy moves, and removes it when a copy is retired.
- The directory holds addresses only. It holds no status data, and no classified value.

**Out of scope**
- What lies behind each part of a unit page: Item 65.
- Access to each copy for the team taking over: Item 67.
- Checking the directory automatically each time a copy changes: nothing in Epic 26 asks for it.
- Changing which FS environment a copy checks: Item 123. When it makes that change, it updates the directory's notes.

**Test cases**
Copied from Epic 26 in test-cases.csv. Make any change there first.

**26.10 · Success · The app directory links to every copy of an app**
- **Given** The directory lists App 1, with copies in Dev, Staging and Prod on NIPR and on SIPR
- **When** A member of the product team who didn't build App 1 looks in the directory for its copy in SIPR Staging
- **Then** The directory links to that copy, and to each of App 1's other copies

**Done when**
- Every app the product team runs today has a section, and every row has a link or "None".
- 26.10 is checked by hand, because the suite can't read a Notepad page. In Warp Core on NIPR, a product team member who didn't build an app uses only the directory to open each of the app's copies.

---

## Item 66 — Find the fix for a reported problem from its notification

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.2, 26.3, 26.6, 26.9 · **Blocked by** nothing

**As a** unit reporter, **I want** each problem I report to reach the team that runs the product with a guide to fixing it, **so that** it is fixed after handoff without Rise8.

**Context**
The feedback tool records each problem a reporter sends and notifies the product team in the product (see Epic 24, *Tell the team that runs the product when something is wrong*). Nothing tells the product team how to fix a problem, or who fixes what they can't. Today Rise8 knows. This slice writes the triage guide and its escalation list. It also links the guide from each problem notification. Work starts now, from the bug reports and incidents that have come in so far. The entries point at the map from Item 65, *Find the Warp Core resource behind anything on a unit page*, as that map is written. Most triage needs coding experience. So the guide is written for a reader who knows Palantir Foundry, the platform Warp Core runs on. Item 88, *Does the team taking over know Palantir Foundry?*, checks this before launch. Item 43, *Does every part built with code have an owner after handoff?*, checks before launch whether each owner on the escalation list agrees to fix their part. Item 68, *Get each problem fixed with Rise8 during the handover period*, records each fix during the handover period.

**We ship**
- A triage guide in Warp Core Secret, next to the product. It is written with Warp Core's own tools, so the product team can keep it up to date after handoff without code.
- An entry for each kind of problem in the bug reports and incidents that have come in so far. Also an entry for each kind that reporters later send through the feedback tool. Each entry gives the likely cause, where to look, the name of the resource in the map, and the fix. Each entry is kept as a record with those parts, so a test can check that none is missing.
- Entries are written for a reader who knows Palantir Foundry, so they name Foundry's tools without teaching them. If a fix needs code, the entry says so and names the owner of that part from the escalation list. The problem stays open until that owner fixes it.
- Entries for what must never be changed, each with its safe fix. Never change a submitted version. Fix it with a correction or an invalidation instead (see Epic 8, *Correct a report I got wrong*, and Epic 11, *Invalidate a report whose status change was wrong*). Never change a field of the published dataset. Add a new field instead (see *Published dataset* in the spec.md glossary, and A55, *a field added on SECRET reaches TOP SECRET*). Change a reportable's classification only on an order (see Epic 33, *See 2 NWS's status now it is released to allies*, in spec.md).
- An escalation list in the guide. It names who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, and the owner of each part built with code. For the identity service, it also names who creates the groups and permissions that an update to the service expects. A problem that goes to them stays open until they fix it.
- An entry for a kind of problem the guide has no entry for. It names who to pass the problem to. It also says to add an entry once the problem is fixed.
- Each problem notification from the feedback tool links to the guide.

**Out of scope**
- The map: Item 65.
- Whether the team taking over knows Foundry: Item 88, before launch.
- Agreement from each owner the escalation list names: Item 43, before launch.
- An entry for a missing reportable that uses the form from Epic 23, *Keep each unit's list of systems as data, not code*: Item 69.

**Test cases**
Copied from Epic 26 in test-cases.csv. Make any change there first.

**26.2 · Failure · The triage guide passes identity problems to their owners**
- **Given** A reported problem is a permission the shared identity service refuses
- **When** The product team looks it up in the triage guide
- **Then** The guide names the identity service's owners to pass it to, and the problem stays open until they fix it

**26.3 · Failure · The triage guide gives a safe fix instead of editing published data**
- **Given** The quickest fix for a problem would change a submitted version or a field of the published dataset
- **When** The product team checks the triage guide
- **Then** The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field

**26.6 · Empty · The triage guide names who takes unknown problems**
- **Given** A problem of a kind the triage guide has no entry for
- **When** The product team looks it up
- **Then** The guide names who to pass unknown problems to, and the team adds an entry once it is fixed

**26.9 · Failure · The triage guide names who fixes problems that need code**
- **Given** A reported problem whose fix needs code
- **When** The product team looks it up in the triage guide
- **Then** The guide says the fix needs code and names the owner of that part from the escalation list, and the problem stays open until they fix it

**Done when**
- Each case above has an automated test that cites its ID. The test fails against a stub guide that is missing the entry, and passes against the guide.
- Every resource an entry names has an entry in the map from Item 65.
- In the running product, a problem notification opens the guide. A member of the product team who didn't fix an earlier problem finds its fix, or who to pass it to, from the guide alone.
- Item 43 is done before the guide is handed over, and the escalation list names only owners who agreed.

---

## Item 65 — Find the Warp Core resource behind anything on a unit page

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.7 · **Blocked by** nothing

**As a** unit reporter, **I want** the team that runs the product to have a map from everything on a unit page to the Warp Core resource behind it, **so that** the problems I report get fixed after handoff by a team that didn't build the product.

**Context**
Rise8 built the product and knows which Warp Core resource lies behind each part of a unit page. The team taking over did not build it. It changes the product only with Warp Core's low-code tools (see A29, *the team taking over uses only low-code tools*). So it has to find the cause of each problem without asking Rise8. This slice writes the map. Item 66 covers the triage guide and escalation list: *Find the fix for a reported problem from its notification*. Item 67 covers the team's access: *Give the team taking over the access it needs*. Items 68 and 69 cover the handover period: *Get each problem fixed with Rise8 during the handover period* and *Get a missing reportable added from the triage guide after handoff*. Item 124 covers the directory of every copy of each app: *Find every copy of the product's apps from one directory*.

**We ship**
- A map of the product, written with Warp Core's own tools and kept in Warp Core Secret next to the product. This lets the product team keep it up to date after handoff without code.
- An entry for everything a reporter sees on a unit page, such as its reportables and their reported status, its drafts, its history and the feedback tool. Each entry names the Warp Core resource behind it, such as a dataset, pipeline, form or page. It also says what that resource does.
- Each entry is kept as a record, so a test can check that everything on a unit page has one.
- The map describes resources, not status data, so it holds no reportable's status.

**Out of scope**
- The triage guide and escalation list: Item 66.
- Checking the map automatically each time the product changes: nothing in Epic 26 asks for it.

**Test cases**
Copied from Epic 26 in test-cases.csv. Make any change there first.

**26.7 · Success · The map names the Warp Core resource behind each part of the page**
- **Given** 4 SOPS's page shows its reportables, its drafts and the feedback tool
- **When** The product team looks each of them up in the map
- **Then** Each has an entry naming the Warp Core resource behind it and what that resource does

**Done when**
- An automated test for 26.7 cites its ID and runs on Unit A's page on the copy of the product on NIPR. It fails against a stub map missing an entry and passes against the map.
- In Secret production, the map sits next to the product. A member of the product team who didn't build a part finds the resource behind it from the map alone.

---

## Item 67 — Give the team taking over the access it needs

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.8 · **Blocked by** Item 41, *Is the team taking over cleared for every reportable?*

**As a** unit reporter, **I want** the team taking over the product to hold every permission, marking and notification it needs before handoff, **so that** my problems don't wait on access once Rise8 has left.

**Context**
Rise8 is the product team. Leadership is exploring handing the product to another team, but the product owner has not yet named that team. Warp Core markings hide a reportable from anyone who lacks the marking for its classification (see Epic 9, *Show each reportable only to people cleared for it*). This slice gives each member of the team taking over three things: edit rights on the product, the markings for its reportables, and the product's notifications. Item 41 blocks it because a marking given to someone not cleared for it would expose a restricted reportable.

**We ship**
- The product owner names each member of the team taking over. Each named member gets edit rights on the product in Warp Core Secret and the markings for every reportable's classification they are cleared for. Each also gets the problem notifications from the feedback tool and the failed-submission notifications from Epic 30, *Get a failed submission fixed without reporting it*.
- Nobody gets a marking they are not cleared for. If nobody on the team is cleared for a reportable's classification, that reportable is named to the product owner. Its owner is also added to the escalation list from Item 66, *Find the fix for a reported problem from its notification*.
- We grant access with Warp Core's own tools and the shared identity service's own tools. This lets the team taking over grant access to people who join it later.

**Out of scope**
- Running the end-to-end tests: Epic 34, *Get changes to the product without waiting on manual testing*, and A46, *the team taking over can run the end-to-end tests*.

**Test cases**
Copied from Epic 26 in test-cases.csv. Make any change there first.

**26.8 · Success · The new team can edit, see and get notified before handoff**
- **Given** The product owner has named Team B to take over the product, and Team B is cleared for every classification of 4 SOPS's reportables
- **When** Before handoff, each member of Team B opens 4 SOPS's page, and a reporter sends a problem and a submission fails
- **Then** Each member can edit the product, sees every reportable of 4 SOPS, and receives the problem notification and the failed-submission notification

**Done when**
- An automated test for 26.8 cites its ID and runs for a placeholder team on the copy of the product on NIPR. It fails against a stub that withholds one permission, marking or notification, and passes against the product.
- In Secret production, each named member of the team taking over opens a unit page, sees every reportable they are cleared for, and receives a test problem notification.

---

## Item 135 — Join my command's data to each EW squadron's systems by weapon system ID

**Epic** Epic 50 — Join my command's data to each published system by its weapon system ID · **Kind** Delivery · **For** watch officer at a component field command · **Covers** 50.1–50.6 · **Blocked by** Item 134, *Would component field commands join the published reportables to their data by weapon system ID?*, Item 96, *Report my unit's real status through the product*

**As a** watch officer at a component field command, **I want** each published reportable of the electronic warfare squadrons (EWS) presented to my command to carry its weapon system ID, **so that** my command's products show its status beside our own data on that weapon system, without our developers matching each reportable by hand.

**Context**
The published reportables give each system's name, its unit and its reported status. A subscriber that holds its own data on the same weapon systems matches each reportable to that data by hand. CSpOC and NSDC have already done so. The component field commands that MD3's EWS are presented to haven't. They start reading the published dataset on Maven as those units join. This slice adds a weapon system ID to the published reportables and tries it first on the EWS. Once subscribers build on the field, it can't be taken back. So Item 134 first asks those commands whether they would join on it, and which list the IDs come from. Item 96 adds the first EWS, 4 EWS, in Secret production. Item 90, *See each new unit's status on the OPSCAP dashboard*, adds the next ones. Each EWS gets its IDs as it joins. Item 133, *See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half*, gives each reportable its type. A reportable's weapon system ID doesn't depend on its type.

**We ship**
- The product team uses Warp Core's own data tools to enter each EWS reportable's weapon system ID as data. The IDs come from the list Item 134 names. The team enters real IDs only in Secret production, because they may be sensitive. The NIPR copy and the tests use placeholder IDs, such as WS-1. Each EWS that joins later gets its IDs in the release that adds it.
- Several reportables, at one unit or at several, may share one ID.
- The ID is published as a new field of the published reportables. If a reportable has no ID, the field is empty. The field reaches Maven Secret with no work from developers. It must also cross the diode to Warp Core Top Secret, where NSDC reads the published reportables (see A55, *a field added on SECRET reaches TOP SECRET*).
- Before the field is released, the product team describes it to the development team of each subscriber that reads the published reportables. The team starts with the component field commands Item 134 asked, then CSpOC and NSDC.
- A user sees the ID only if they are allowed to see the reportable's classification (see Epic 9, *Show each reportable only to people cleared for it*).
- Only the product team holds edit rights on the data. Each change reaches subscribers through a release.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Weapon system IDs for units other than the EWS: nothing yet, until a subscriber asks for them.
- Each system's site and location: Epic 46, *See where each system is, by the name my command gives it*. What each system is: Epic 47, *Know what each system is and why it matters*.
- A reportable's type: Item 133.
- The join in each command's products: nothing, because subscribers build it themselves (see *What subscribers build* in spec.md).

**Test cases**
Copied from Epic 50 in test-cases.csv. Make any change there first.

**50.1 · Success · Reportables publish their weapon system ID**
- **Given** System 5 of Unit C has the weapon system ID WS-1
- **When** A subscriber reads the published reportables
- **Then** System 5 carries WS-1, beside its reported status

**50.2 · Success · Systems of different units may share a weapon system ID**
- **Given** System 5 of Unit C and System 6 of Unit D both have the weapon system ID WS-1
- **When** A subscriber reads the published reportables
- **Then** Both carry WS-1, each beside its own unit and reported status

**50.3 · Failure · A weapon system ID above the user's clearance is hidden**
- **Given** A user is not allowed to see MILSTAR/AEHF C2 (SCN)'s classification
- **When** They read the published reportables
- **Then** MILSTAR/AEHF C2 (SCN)'s weapon system ID is not shown

**50.4 · Empty · A reportable with no weapon system ID**
- **Given** System 7 has no weapon system ID
- **When** A subscriber reads the published reportables
- **Then** System 7's weapon system ID field is empty, and nothing is filled in for it

**50.5 · In progress · An unreleased weapon system ID change isn't published**
- **Given** The product team has changed System 5's weapon system ID in Secret staging, and not yet released it
- **When** A subscriber reads the published reportables in Secret production
- **Then** System 5 carries its earlier weapon system ID

**50.6 · Reverted · A cleared weapon system ID leaves the rest unchanged**
- **Given** System 5 carries a weapon system ID
- **When** The product team clears it and releases the change
- **Then** System 5's weapon system ID field is empty, and its name and reported status are unchanged

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In Secret production, every reportable of each EWS in the product carries its weapon system ID in the published reportables. The field reaches Maven Secret and Warp Core Top Secret. NSDC's published reportables keep arriving there with their reported status. The item's result records this for A55.
- Each subscriber development team that reads the published reportables was told about the field before it was released.
- The glossary's *Weapon system ID* no longer says it is not yet delivered.

---

## Item 51 — Report a problem with the unit and page it's about

**Epic** Epic 24 — Tell the team that runs the product when something is wrong · **Kind** Probe · **For** unit reporter · **Covers** 24.1, 24.3, 24.8, 24.9 · **Blocked by** nothing · **Tests** A40, *the product team needs the unit and page of each problem*

**As a** unit reporter, **I want** each problem I send through the feedback tool to say which unit and page I sent it from, **so that** the product team can find the cause without asking me.

**Context**
The feedback tool on every unit page is live (Item 50, *Report a problem from any unit page*, shipped it as a probe). Its "Report Issue" records the details the reporter types, with the reporter and the time. It also notifies the product team in the product. It doesn't record the unit or page, so the product team has to ask the reporter where the problem was. This slice adds them. It is also a probe of A40. We only believe that the product team needs the unit and page. Recording them costs about as little as asking, and the two fields can be taken off again. It replaces Item 54, *Does the product team need the unit and page of each problem?* Showing the reporter what became of a problem is Epic 39, *Know my problem is being worked on*. Item 52, *See what became of each problem I reported*, builds it.

**We ship**
- When a reporter sends a problem from a unit page, the product records the unit and page it was sent from. It records them alongside the description, the reporter and the time, which it already records today. The reporter doesn't type the unit or page. The product takes them from where the form was opened.
- The product team is notified of each problem as it is today, and sees the problem's unit and page with it.
- The product refuses a problem with an empty description and asks for the description. It records nothing. It also records nothing when the reporter closes the form without sending it. "Report Issue" already does both, so they only need their tests, unless a test finds something recorded.
- Sending a problem never changes the unit's data and needs no unit permission (see Epic 6, *Change only the units I have permission for*). A reporter without permission for the unit can still send one.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- The reporter's list of their problems, marking a problem fixed and withdrawing one: Item 52, for Epic 39.
- Notifying the product team outside the product: only if Epic 24's 24.V4, *the product team sees in-app notifications in time*, finds the in-app notification too slow.

**Test cases**
Copied from Epic 24 in test-cases.csv. Make any change there first.

**24.1 · Success · A problem recorded with its unit and page**
- **Given** The reporter is on 4 SOPS's page, and System 4 is missing
- **When** They report the problem "System 4 is missing"
- **Then** The problem is recorded with 4 SOPS, the page, the reporter and the time, and the product team is notified

**24.3 · Failure · A problem without a description is refused**
- **Given** The reporter has left the description empty
- **When** They send the problem
- **Then** Sending is refused and the description is asked for. Nothing is recorded

**24.8 · In progress · A problem closed unsent records nothing**
- **Given** The reporter has typed "System 4 is missing" into "Report Issue" on 4 SOPS's page, and not sent it
- **When** They close the form
- **Then** Nothing is recorded, and the product team is not notified

**24.9 · Empty · No problems waiting**
- **Given** No reporter has sent a problem
- **When** The product team opens its notifications
- **Then** No problem is waiting

**We believe** the product team cannot find the cause of many problems sent through the feedback tool unless it knows which unit and page they came from. So it has to ask the reporter.

**To find out** before it goes live, the product team reads back the problems reported so far. It counts those where it had to ask the reporter for the unit or page. Once it is live, over the sample period, it counts two things. First, the problems where it used the unit and page to find the cause. Case 24.1 asserts that the product records these. Second, the problems it still had to ask about.

**We'll know** when the product team uses the unit and page, and asks reporters less. Close A40 as confirmed.

**If not** close A40 as disproved. Cut the unit and page from Epic 24's output, and take them off the problem's record. This changes nothing in the published dataset.

**Done when**
- An automated test for each case above, citing its ID, fails against a stub and passes against the product.
- In the running product, a problem sent from a unit page shows its unit and page to the product team, and an empty one is refused.
- The problems the product team had to ask about are counted before it goes live.
- The feedback tool's glossary entry in spec.md no longer says it doesn't record the unit or page.

---

## Item 52 — See what became of each problem I reported

**Epic** Epic 39 — Know my problem is being worked on · **Kind** Probe · **For** unit reporter · **Covers** 39.1–39.5 · **Blocked by** nothing · **Tests** A41, *reporters need to see what became of a problem*

**As a** unit reporter, **I want** to see whether each problem I reported is open, fixed or withdrawn, and to withdraw one that was my own mistake, **so that** I know when I can rely on that part of the product again without asking the product team.

**Context**
The feedback tool on every unit page records each problem sent through its "Report Issue", with the reporter and the time. It also notifies the product team in the product (see Epic 24, *Tell the team that runs the product when something is wrong*). Once a reporter sends a problem, they can't see it again. What's new tells every user what was released and fixed. This slice gives each problem a state, which the product team and the reporter change. It also gives the reporter a list where they see their own problems. Item 51, *Report a problem with the unit and page it's about*, records the unit and page. This slice is also a probe of A41. That reporters need to see what became of a problem is only our belief. Shipping the list and counting how often reporters open it answers that more cheaply than asking each reporter. The list can also be taken down again. It replaces Item 55, *Do reporters ask what became of a problem they reported?*

**We ship**
- Each problem has a state: open when it is sent, then fixed or withdrawn.
- The product team marks an open problem fixed.
- The reporter opens a list of the problems they reported. For each one, the list shows when they reported it and its state. They see only their own problems, never another reporter's. Each time a reporter opens the list, the product records it with the reporter and the time.
- The reporter withdraws an open problem. It shows as withdrawn to them, and the product team no longer sees it as open.
- When the reporter has reported no problem, the list says they have reported none.
- None of this changes a unit's data or needs unit permission (see Epic 6, *Change only the units I have permission for*).
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Recording the unit and page of a problem: Item 51.
- Reopening a problem whose fix is undone: Item 68, *Get each problem fixed with Rise8 during the handover period*, for Epic 26, *Get the problems I report fixed after handoff*.
- Reopening a withdrawn problem, or a reply from the product team to the reporter: nothing asks for them.

**Test cases**
Copied from Epic 39 in test-cases.csv. Make any change there first.

**39.1 · Success · A reporter sees their problem fixed**
- **Given** The reporter's problem is open
- **When** The product team marks it fixed
- **Then** The reporter sees it as fixed

**39.2 · In progress · A reporter sees their open problems**
- **Given** The reporter's problem is open
- **When** They open their problems
- **Then** It shows as open, with when they reported it, and the product records that they opened the list, and when

**39.3 · Reverted · A reporter withdraws their own problem**
- **Given** The reporter's problem is open, and they find it was their own mistake
- **When** They withdraw it
- **Then** It shows as withdrawn, and the product team no longer sees it as open

**39.4 · Empty · A reporter who never reported a problem**
- **Given** The reporter has never reported a problem
- **When** They open their problems
- **Then** The page says they have reported none

**39.5 · Failure · A reporter sees only their own problems**
- **Given** Reporter B has reported a problem, and Reporter A has reported none
- **When** Reporter A opens their problems
- **Then** Reporter B's problem isn't shown, and the page says Reporter A has reported none

**We believe** a reporter who reported a problem through the feedback tool can't tell from What's new whether it was fixed. This is because What's new is written for every user, not for them, and says nothing of a problem still open. So they ask the product team, or stop using the product for the part that broke.

**To find out** before it is built, we count the follow-up questions about problems already reported, using the product team's records. For each question, we note whether What's new had already listed its fix. Once it is live, over the sample period, we count how many of the reporters who reported a problem open their list. Case 39.2 asserts that the product records this. We also count the follow-up questions again. The count before it is built is the baseline for 39.V1, Epic 39's *Outcome reached* case.

**We'll know** when reporters open their list after reporting a problem, and follow-up questions fall. Close A41 as confirmed.

**If not** close A41 as disproved, and ask the product owner whether Epic 39 should stay. Before it is built, maybe no reporter asked a follow-up, or reporters asked only about fixes What's new had listed. In that case What's new is enough: withdraw this item. Also rewrite Item 68, *Get each problem fixed with Rise8 during the handover period*, which builds on the problem's state. If the list is live, take it down.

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
Item 52 gives each problem a state: open, fixed or withdrawn. The product team changes the state, and the reporter sees it (see Epic 39, *Know my problem is being worked on*). But a fixed problem can't be reopened. Item 66 writes the triage guide. For each fix, this slice records when it was made and whether the product team could have made it without Rise8. Epic 26's validation cases, 26.V1 to 26.V3, count these records. This slice also reopens a problem whose fix is undone. It also adds a guide entry for each kind of problem the guide lacked. The handover period ends when the team taking over has fixed each kind on its own (26.V3). How long the period lasts depends on A35, *the product team can learn to fix problems without Rise8*.

**We ship**
- When the product team marks a problem fixed, the product records when, and whether the product team could have made the fix without Rise8. The reporter still sees it as fixed, as Item 52 shows it.
- If the triage guide had no entry for a fix's kind of problem, the fix adds an entry to the guide.
- When the product team undoes a fix from Warp Core's change history, they reopen its problem, and the reporter sees it as open again.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- Deciding when the handover period ends: 26.V3 measures it.
- A reply from the product team to the reporter, or reopening a withdrawn problem: nothing in Epic 26 asks for them.

**Test cases**
Copied from Epic 26 in test-cases.csv. Make any change there first.

**26.4 · In progress · Fixes during the handover are recorded**
- **Given** During the handover period, a reporter reports a problem
- **When** Rise8 and the product team fix it together
- **Then** The fix is recorded with when it was fixed and whether the product team could have made it alone, and the triage guide gains an entry if it had none

**26.5 · Reverted · A broken fix is undone from Warp Core's change history**
- **Given** The product team's fix breaks 4 SOPS's page
- **When** They undo it from the change history in Warp Core
- **Then** 4 SOPS's page is as it was before the fix, and the problem shows as open again

**Done when**
- An automated test for each case above cites the case's ID. Each test fails against a stub and passes against the product.
- In the running product, a problem marked fixed shows when it was fixed and whether the product team could have fixed it alone. A problem whose fix is undone shows as open again to its reporter.

---

## Item 69 — Get a missing reportable added from the triage guide after handoff

**Epic** Epic 26 — Get the problems I report fixed after handoff · **Kind** Delivery · **For** unit reporter · **Covers** 26.1 · **Blocked by** Item 52, *See what became of each problem I reported*, Item 66, *Find the fix for a reported problem from its notification*

**As a** unit reporter, **I want** the team that runs the product to add a reportable missing from my unit's page, using the triage guide, **so that** I report it through the product after handoff without waiting for Rise8.

**Context**
A missing reportable is the example the feedback tool's problems use (see case 24.1, *a problem recorded with its unit and page*). Today, adding one takes code. Epic 23, *Keep each unit's list of systems as data, not code*, keeps reportables as data. Then the product team adds one with Warp Core's own data tools and no code change. Epic 23's delivery hasn't started. Once it starts, its delivery items go into this item's *Blocked by*. This slice adds the triage guide's entry for a missing reportable. The entry says how to add one in the data. The slice also checks that the product team can follow the entry from the problem to the fix.

**We ship**
- The triage guide has an entry for a missing reportable, or a missing status level of one. It says to add it in the data with Warp Core's own data tools (see Epic 23). It also says who holds edit rights on it.
- The product team adds the reportable in the data and marks the problem fixed. The reporter sees the problem fixed and can record a status change of the new reportable.
- The entry is written with Warp Core's own tools, like the rest of the guide.

**Out of scope**
- Keeping units and reportables as data: Epic 23. A form for people outside the product team: Epic 38, *Add my unit's reportables without the product team*.
- A reportable whose classification nobody on the product team is cleared for: Item 67, *Give the team taking over the access it needs*, names its owner instead.

**Test cases**
Copied from Epic 26 in test-cases.csv. Make any change there first.

**26.1 · Success · The product team fixes a missing system from the triage guide**
- **Given** After handoff, a reporter reports "System 4 is missing"
- **When** The product team follows the triage guide from the notification
- **Then** They add System 4 as data, with Warp Core's own data tools (see Epic 23, "Keep each unit's list of systems as data, not code"), and mark the problem fixed, without Rise8. The reporter sees it fixed

**Done when**
- An automated test for 26.1 cites its ID. It fails against a stub guide with no entry for a missing reportable, and passes against the product.
- In the running product, a member of the team taking over adds a missing reportable from the guide's entry, without Rise8. Its reporter sees the problem fixed.

---

## Item 131 — Get every release checked all the way to the OPSCAP dashboard, in Secret staging before production

**Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **For** watch officer · **Covers** no new case: every test case of Epic 1 and Epic 31 still passes, unchanged · **Blocked by** nothing

**As a** watch officer, **I want** each release checked in Secret staging all the way to a status on the OPSCAP dashboard, before it reaches Secret production, **so that** a release that stops my command's statuses updating never reaches my command's products.

**Context**
When a reporter submits a report, the product publishes it to the published dataset and carries it across the diode to the TOP SECRET network (see Epic 1, *Report once, reach every subscriber*). By 10 November 2026, publishing had broken. Reporters kept submitting, and every report was saved. Subscribers on SIPR and JWICS, such as OPS 360, kept getting the reports. But the status of each reportable stopped updating. So a command could still see a system at FMC after its unit had reported NMC. The OPSCAP dashboard showed no data at all. No data was lost. The break showed in Secret staging first, but nobody noticed. The product team's release checks there stopped short of publishing, and nobody looked at the OPSCAP dashboard on Secret staging. If they had, they would have seen the break. Rolling back recent changes didn't restore publishing. The engineers restored Secret production with a temporary override. Secret staging still doesn't publish statuses. The activity dashboard counts reports as they arrive (see Epic 31, *Keep reports reaching my command's network*). So it may not show a stop when reports still arrive but statuses don't update. The product team checks each release by hand against its release checklists, one for NIPR and one for SIPR. This item fixes Secret staging the way Secret production was fixed. It also adds a check to both checklists. The check follows a status change all the way to the OPSCAP dashboard. So staging catches any break in publishing, whatever its cause. The product team asked for this on 18 November 2026, with the emphasis on SIPR. The incident isn't closed until the checklists hold the check. Item 136, *Keep my command's statuses publishing safely in every environment until the pipeline is removed*, keeps that override in every environment until the pipeline is removed. The override is a set of views of the product's data made by hand. Item 136 also finishes the release that broke publishing and adds a step that prevents the cause.

**We ship**
- Secret staging publishes statuses again, set up exactly as Secret production is. The pipeline is at its latest installation. The ontology objects and the Workshop app are at their previous installation. The pipeline reads the views the engineers made by hand. The item's result records each view, so Item 136 can keep them the same in every environment.
- A check in the SIPR release checklist. The team runs it in Secret staging before a release is promoted, and again in Secret production after it is released. On the test squad, someone records and submits a status change. Then they confirm that the reportable's new status shows in the published reportables on Warp Core Secret and on Warp Core Top Secret, and on the OPSCAP dashboard on each.
- The same check in the NIPR release checklist. The team runs it on the NIPR copy in staging before a release is promoted, and in production after it is released. There, the new status must show in the published reportables and on the OPSCAP dashboard on NIPR.
- Each checklist says what to do if the check fails. In staging, the team doesn't promote the release until the check passes. In production, the team stops the release and rolls it back.
- No behaviour is added or removed. No field is added to, removed from or renamed in the published dataset.

**Out of scope**
- Finding which installation broke publishing, a checklist step that prevents it, republishing the reports and finishing the release: Item 136.
- An automated check of the OPSCAP dashboard's list on the NIPR copy: Item 109, *Get a change that breaks the OPSCAP dashboard's list stopped before it reaches me*.
- Regenerating the published views without the SIPR-to-SIPR pipeline: Item 132, *Get my command's statuses back quickly after an outage, without waiting on the SIPR-to-SIPR pipeline*.
- Telling NSDC, CSpOC and other subscribers about the outage: the product owner and S9ALA's leadership, outside the backlog.
- An alert when statuses stop updating: nothing yet. If one is needed, a delivery item on Epic 31 adds it, and the epic gets its case written first.

**Test cases**
None of its own. Every test case of Epic 1 and Epic 31 still passes, unchanged.

**Done when**
- In Secret staging, a test squad status change shows its new status in the published reportables on both networks and on the OPSCAP dashboard.
- The SIPR and NIPR release checklists hold the check, with what to do if it fails. The item's result says where in each checklist it is.
- The next release to Warp Core Secret runs the check in Secret staging before it is promoted, and in Secret production after it is released. Both pass.
- The next release on NIPR runs the check in staging and in production. Both pass.

---

## Item 109 — Get a change that breaks the OPSCAP dashboard's list stopped before it reaches me

**Epic** Epic 34 — Get changes to the product without waiting on manual testing • Epic 1 — Report once, reach every subscriber · **Kind** Delivery · **For** unit reporter · **Covers** 1.8–1.11, 34.6–34.9 · **Blocked by** nothing

**As a** unit reporter, **I want** each change to the product checked against the OPSCAP dashboard and the published report state before it reaches me, **so that** my reports keep reaching their readers as I submitted them.

**Context**
Epic 34's end-to-end tests check the main reporting workflows on the NIPR copy of the product. They stop at the product and never open the OPSCAP dashboard. That is the product team's own dashboard on the published dataset (see *OPSCAP dashboard* in the spec.md glossary). On 15 October 2026, Item 77, *Get changes to reporting sooner, from one path through each workflow*, was in progress. That day, the product team created and corrected reports by hand on the NIPR copy. Then it checked the dashboard and found two faults. First, a corrected report dropped off the dashboard's list of reports. Second, the refactor gave the published reports' report state a new value, submitted update. The published report state already had three values: initial, submitted and submitted quick report. Subscribers' apps are built on these three values, so a new one could break them. No automated test would have caught either fault. Epic 8's cases 8.11 and 8.16, *the OPSCAP dashboard lists a corrected report once, at its latest version*, now guard the list in the suite. This slice adds end-to-end checks of the dashboard, starting with the empty state. It also adds a test that the report state holds only its three values. Epic 34's *Output* now says the tests check the dashboard. Cases 1.8 and 34.6 to 34.8 are new. The product team released Item 77 on 29 October 2026 without waiting for this slice. It judged these checks nice to have rather than needed first.

**We ship**
- After the covered workflows, the end-to-end tests open the OPSCAP dashboard on the NIPR copy and read its list of reports, the way a reader would.
- Empty state: if a unit has a status change recorded and its draft is not yet submitted, the dashboard lists no report from that unit.
- Once a draft is submitted, the dashboard lists it once. Once it is corrected twice, the dashboard lists it once, at its third version.
- Every published report's report state is initial, submitted or submitted quick report. An automated test in the suite checks this for each way of submitting and for a correction. The end-to-end tests check it on the NIPR copy.
- If any check fails, the run fails and names what broke. The change does not reach reporters until it is fixed.
- The tests use placeholder data and run on a government-furnished Windows machine, as the other end-to-end tests do (see A46, *the team taking over can run the end-to-end tests*).
- No change to what any user sees, records, is refused or is notified of. No change to the dashboard or the published dataset.

**Out of scope**
- Checking the dashboard on Warp Core Secret or Warp Core Top Secret: nothing, because the end-to-end tests run only on the NIPR copy. Item 59, *Can the end-to-end tests run in Warp Core Secret?*, in discovery.md, asks whether they can run there.
- The dashboard's other tabs and subtabs, and its links (see Epic 40, *Open the OPSCAP dashboard at the tab I need*): nothing.
- Leaving invalidated reports off the dashboard: Item 103, *Invalidate a report whose status change was wrong*. That item leaves them out of the published dataset and regression-tests the dashboard.
- Publishing submitted update: nothing for now (see Item 77).

**Test cases**
Copied from Epics 1 and 34 in test-cases.csv. Make any change there first.

**1.8 · Success · A submitted draft carries one of three report states**
- **Given** 4 SOPS has submitted one draft
- **When** A subscriber reads the published reports
- **Then** Each version's report state is initial, submitted or submitted quick report, and no other value

**1.9 · Success · Drafts submitted at once carry one of three report states**
- **Given** 4 SOPS has submitted several drafts at once
- **When** A subscriber reads the published reports
- **Then** Each version's report state is initial, submitted or submitted quick report, and no other value

**1.10 · Success · Status changes submitted in one go carry one of three report states**
- **Given** 4 SOPS has recorded and submitted several status changes in one go
- **When** A subscriber reads the published reports
- **Then** Each version's report state is initial, submitted or submitted quick report, and no other value

**1.11 · Success · A corrected report carries one of three report states**
- **Given** 4 SOPS has corrected a published report
- **When** A subscriber reads the published reports
- **Then** Each version's report state is initial, submitted or submitted quick report, and no other value

**34.6 · Empty · The end-to-end tests pass with no reports on the dashboard**
- **Given** Unit A on NIPR has a status change recorded and its draft not yet submitted, and no published reports
- **When** The product team runs the end-to-end tests
- **Then** They open the OPSCAP dashboard on the NIPR copy, find no report from Unit A in its list, and pass

**34.7 · Success · The end-to-end tests check the OPSCAP dashboard's list of reports**
- **Given** A change on the copy of the product on NIPR that leaves the OPSCAP dashboard's list of reports working
- **When** The product team runs the end-to-end tests
- **Then** A draft they submit is listed once on the dashboard. After they correct it twice, it is listed once, at its third version (case 8.11). Every report state they publish is one of the three

**34.8 · Failure · The end-to-end tests catch a corrected report dropped from the dashboard list**
- **Given** A change that drops a corrected report from the OPSCAP dashboard's list
- **When** The product team runs the end-to-end tests
- **Then** They fail and name what broke, and the change does not reach reporters until it is fixed

**34.9 · Failure · The end-to-end tests catch a report state other than the three**
- **Given** A change that publishes a report state other than the three
- **When** The product team runs the end-to-end tests
- **Then** They fail and name what broke, and the change does not reach reporters until it is fixed

**Done when**
- Automated tests cite cases 1.8 to 1.11. The end-to-end tests cite cases 34.6 to 34.9. Each fails against a stub that returns a wrong answer and passes against the product. Cases 34.1 to 34.5 still pass.
- The end-to-end tests fail when run against the refactor as it stood on 15 October 2026. They name both faults: the dropped corrected report and the new report state.
- They run and pass on a government-furnished Windows machine.

---

## Item 146 — Get my unit's fixes released on SIPR by anyone on the product team, from one release guide

**Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **For** watch officer · **Covers** no new case: every test case of Epic 1 and Epic 31 still passes, unchanged · **Blocked by** nothing

**As a** watch officer, **I want** anyone on the product team to release a change to Warp Core Secret from one guide, without missing a step, **so that** fixes reach my command sooner and no release stops my command's statuses updating.

**Context**
Engineers build and test each change on the copy of the product on NIPR, then promote it to Warp Core Secret. The product team checks each release by hand against its release checklists, one for NIPR and one for SIPR. But a release takes more than the checklist. To finish it, the person jumps between several pages and places. Only people who have done it know the way through them. The product team raised this on 12 December 2026. So a release on SIPR waits for one of the few people who know how. A missed step can also break what subscribers read. In the November publishing outage, a release re-marked the views that the SIPR-to-SIPR pipeline reads. Every reportable's status stopped updating (see Item 136, *Keep my command's statuses publishing safely in every environment until the pipeline is removed*). On the same day, the product team asked that the guide also cover logging each release for DORA metrics, and watching the product once a release reaches production. This item writes one release guide that a person follows from start to end. It holds both release checklists and links each step it doesn't hold. It changes how the product is released, not what it does. Item 131, *Get every release checked all the way to the OPSCAP dashboard, in Secret staging before production*, and Item 136 add their steps to the SIPR release checklist. If this item is done first, they add them to the guide. A team taking over the product will need the guide too (see Epic 26, *Get the problems I report fixed after handoff*, in this file).

**We ship**
- One release guide, kept in Warp Core on NIPR next to the directory of the product's apps (see Item 124, *Find every copy of the product's apps from one directory*). It holds no status data and no classified value. If a setting can't be written on NIPR, the guide names it, and the setting is kept on SIPR. The guide says where.
- The guide takes a release from the NIPR copy to Secret production in the order it is done. First, it covers checking the change on NIPR, including the end-to-end tests (see Epic 34, *Get changes to the product without waiting on manual testing*). Then it covers promoting to Secret staging and checking there, then releasing to Secret production and checking again. For each step, it says what to do, where to do it, and what the person should see when it worked.
- For each installation a release may install, such as the ontology objects, the pipeline and each Workshop app, the guide says how to install it. It names each setting the installer offers, and what to set or leave empty. The guide covers both copies of the product's apps on SIPR: the Operations installation and the Training installation. It covers them once Item 144, *Switch between the Training and Operations installations, offered only the one I'm not on*, has made them.
- The SIPR and NIPR release checklists move into the guide. The person ticks them off as they go, not on another page. Each check says what to do if it fails: in staging, don't promote; in production, stop and roll back.
- How to roll a release back, step by step.
- A release log, kept with the guide. For each release to production on each network, the person adds a row: when the change was ready, when it reached production, whether it failed there, and if it did, when it was rolled back or fixed. From the log, the product team reads the four DORA metrics. These are the DevOps Research and Assessment measures of how a team delivers: how often it releases, how long a change takes to reach users, how many releases fail, and how fast it recovers. The log is also the record of each change that Epic 34's 34.V1 measures.
- Watching the product after each release to production, for the period the product team sets. The person checks that the activity dashboard on each network shows each command's activity as nominal (see Epic 31). They check that no failure notification arrives (see Epic 30, *Get a failed submission fixed without reporting it*). They check that no new problem is reported about the release (see Epic 24, *Tell the team that runs the product when something is wrong*). They also check that statuses still update. If any check fails, the guide says what to do: roll the release back, then record it in the release log as a failed release.
- The steps that follow a release: writing its release notes in shared services (see Epic 52, *Read what's new in the app I'm using*), and updating the directory of the product's apps when a copy is added, moved or retired.
- What a person needs before they start, such as their access on each network and environment. Also, who to ask when a step fails and the guide doesn't cover it.
- The guide names its owner, the date it was last updated, and who updated it. Whenever a step has changed, the person who releases fixes the guide in the same release.
- No behaviour is added or removed. No field is added to, removed from or renamed in the published dataset.

**Out of scope**
- The check that follows a status change to the OPSCAP dashboard: Item 131. It goes into the guide's SIPR and NIPR checklists.
- The step for marking settings, and how to set up the views made by hand: Item 136. They go into the guide's SIPR checklist.
- Automating any step of a release, including collecting the DORA metrics or charting them: nothing yet.
- An alert when statuses stop updating, so nobody has to watch for it: nothing yet. If one is needed, a delivery item on Epic 31 adds it, and the epic gets its case written first.
- The access each person needs: the guide lists it, but getting it for the team taking over is Item 67, *Give the team taking over the access it needs*.

**Test cases**
None of its own. Every test case of Epic 1 and Epic 31 still passes, unchanged.

**Done when**
- The guide is in Warp Core on NIPR, and the directory of the product's apps links to it.
- Every page and place the product team used for a release is either in the guide or linked from the step that needs it. The item's result lists them.
- Someone on the product team who has never released on SIPR runs the next release to Secret staging and Secret production using only the guide. They don't need to ask anyone how. Every place they got stuck is fixed in the guide, and the item's result says what changed.
- Every check in the guide passes in Secret staging and in Secret production for that release.
- The release log has a row for that release on each network, and the person watched the product after it for the period the guide sets.

---

## Item 136 — Keep my command's statuses publishing safely in every environment until the pipeline is removed

**Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **For** watch officer · **Covers** no new case: every test case of Epic 1 and Epic 31 still passes, unchanged · **Blocked by** nothing

**As a** watch officer, **I want** the SIPR-to-SIPR pipeline to read views that no release can re-mark, in every environment, and the release that broke publishing to be finished safely, **so that** my command's statuses keep updating until the pipeline is removed.

**Context**
The SIPR-to-SIPR pipeline generates the published reports and the published reportables (see *Published dataset* in the spec.md glossary). Its inputs are materialized views. A materialized view is a stored copy of the product's ontology objects, which hold its reports and reportables. By 10 November 2026, publishing had broken. Reports were still saved and reached subscribers. But each reportable's status stopped updating, and the OPSCAP dashboard showed no data. The engineers have since found how it broke. One release installed a new version of the pipeline and a new version of the ontology objects together. The ontology installation offered three new optional settings. Each set the marking of one of the views the pipeline reads: the function, mission and system export views. The installer said a view keeps its marking if the setting is left empty. Even so, the three views appear to have been re-marked from NOFORN to REL TO FVEY. They then stopped holding data and reached the pipeline empty. So the pipeline removed every published reportable. Nobody could change the markings back. So the engineers created new views by hand, marked NOFORN, and pointed the pipeline at them. This is the temporary override. Reverting the pipeline installation also broke a view the old installation read, the Force Structure 1 Squadron view. Reinstalling the new pipeline fixed that, because it reads the Force Structure 2 view instead. Later the engineers found that a broken view fixes itself when the ontology data changes. They saw it in Secret production and confirmed it in Secret staging. Secret production now runs the latest pipeline installation on the views made by hand. Its ontology objects and Workshop app are back at the previous installation, so the release is only half done. Item 131, *Get every release checked all the way to the OPSCAP dashboard, in Secret staging before production*, sets Secret staging up the same way. On 18 November 2026, the engineers recommended keeping the views made by hand in every environment, rather than going back to the original views. A view made by hand keeps the marking set when it was created, so an installation can't re-mark it. Item 132, *Get my command's statuses back quickly after an outage, without waiting on the SIPR-to-SIPR pipeline*, removes the pipeline. That is OSIT-567 in the product team's tracker. When the pipeline goes, the views made by hand and the manual step to set them up go too. Every environment is then again set up wholly by its installations.

**We ship**
- In every environment the pipeline runs in, including Secret staging and Secret production, the pipeline reads views made by hand. Each is marked for the data it holds. The item's result lists each view, its environment and its marking.
- To find which installation re-marked the views, the team installs the latest ontology and pipeline installations in Secret staging, set up to match Secret production. For each installation it records every setting about markings or classification. It records whether each was left empty, filled in by default or already set when the installer opened. The result says which installation re-marked the views, or that the test didn't reproduce it.
- The team then finishes the release. It installs the latest ontology and Workshop installations in Secret staging, then in Secret production, with the pipeline still reading the views made by hand. The engineers plan this for the next safe deployment day, 1 December 2026.
- A step in the SIPR release checklist for every release that installs the ontology objects or the pipeline. Before the release is promoted, the team records each setting about markings or classification, as above. It leaves the marking settings for the pipeline's views empty unless the step says otherwise. After the installation, the team confirms that the pipeline still reads the views made by hand, that each keeps its marking, and that each still holds data.
- The SIPR release checklist also says how to set up the views made by hand. So a new or reset environment is set up the same way.
- Every report saved since the outage began is in the published reports at its latest version. Each reportable's reported status in the published reportables comes from its reports, as before the outage.
- Saving a version and publishing it stay one step on SIPR. If publishing fails, the submission still fails (see Epic 30, *Get a failed submission fixed without reporting it*).
- The views still cross the diode to the TOP SECRET network as they do today.
- The team adds no field to the published dataset, and removes or renames none. It adds no value to any field. It adds or removes no behaviour.

**Out of scope**
- Setting Secret staging up like Secret production, and checking each release all the way to the OPSCAP dashboard: Item 131.
- Pointing the pipeline back at the original views: nothing, because the engineers recommend keeping the views made by hand until the pipeline is removed.
- Removing the pipeline, and with it the views made by hand and the manual step to set them up: Item 132.
- Telling NSDC, CSpOC and other subscribers about the outage: the product owner and S9ALA's leadership, outside the backlog.
- An alert when statuses stop updating: nothing yet. If one is needed, a delivery item on Epic 31 adds it, and the epic gets its case written first.

**Test cases**
None of its own. Every test case of Epic 1 and Epic 31 still passes, unchanged.

**Done when**
- The item's result lists the views made by hand in each environment. It records the settings about markings or classification for each installation tested. If the test found which installation re-marked the views, the result says which one.
- The full suite passes unchanged on the NIPR copy and in Secret production.
- The latest ontology and Workshop installations are in Secret staging, then in Secret production. In each, the pipeline still reads the views made by hand, and each view keeps its marking. Item 131's check also passes: a test squad status change shows its new status in the published reportables on both networks and on the OPSCAP dashboard.
- The activity dashboard on each network shows each command's activity as nominal.
- Every report saved since the outage began is in the published reports at its latest version.
- The SIPR release checklist holds the step for the marking settings and the guide to setting up the views made by hand. The next release to Warp Core Secret runs the step.

---

## Item 116 — Report an allied unit at a classification every ally cleared as I am can read

**Epic** Epic 9 — Show each reportable only to people cleared for it · **Kind** Delivery · **For** unit reporter · **Covers** 9.8 · **Blocked by** nothing

**As a** unit reporter from an allied stakeholder, **I want** my report classified no higher than I am allowed to see, **so that** every other ally cleared as I am can read it.

**Context**
A reporter cleared for REL TO FVEY only never sees a NOFORN reportable. So they can only report a reportable that is REL TO FVEY. They also can't set the report's classification above what they are allowed to see. So every report field and status field of their report is REL TO FVEY. Other allies cleared as they are can read the whole report. A tester proposed a case for this, and the product passed it. The case first said the report is published "with FVEY session metadata", which was unclear. It is now Epic 9's case 9.8. Epic 9's Output says the report's classification can be no higher than the reporter is allowed to see. This slice adds the automated test, so a later change can't break this without anyone noticing.

**We ship**
- An automated test citing case 9.8. A reporter cleared for REL TO FVEY only submits a report on a REL TO FVEY reportable. The test checks that the classifications offered go no higher than SECRET with the REL TO FVEY caveat. It also checks that another user cleared for REL TO FVEY only reads the report fields, the reportable and its status change in the published dataset.
- No change to what the product does.

**Out of scope**
- Running the case by hand as an allied reporter on Secret staging. Item 77, *Get changes to reporting sooner, from one path through each workflow*, ran it there with its Role 4 checks before its release on 29 October 2026, so nothing more is needed.

**Test cases**
Copied from Epic 9 in test-cases.csv. Make any change there first.

**9.8 · Success · An allied reporter publishes a REL TO FVEY report**
- **Given** A reporter from an allied stakeholder is cleared for REL TO FVEY only and has unit permission for 4 SOPS. 4 SOPS's All EHF C2 Node Systems is SECRET with the REL TO FVEY caveat
- **When** They record a status change of All EHF C2 Node Systems, fill in every required report field and submit
- **Then** The report's classification can be set no higher than SECRET with the REL TO FVEY caveat. The report is published, and another user cleared for REL TO FVEY only sees its report fields, All EHF C2 Node Systems and its status change

**Done when**
- An automated test cites case 9.8. It fails against a stub that offers a classification with the NOFORN caveat, and passes against the product. Cases 9.1 to 9.7 still pass.
- In Secret production, nothing changes for reporters.

---

## Item 123 — Keep my permissions working on each copy of the product while changes are tried

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Upkeep · **For** unit reporter · **Covers** no new case: every test case of Epic 6 still passes, unchanged · **Blocked by** nothing

**As a** unit reporter, **I want** each copy of the product to check permissions against an FS environment close to its own, **so that** a change that breaks unit permission is caught before it reaches me.

**Context**
The product checks unit permission against the shared identity service on each unit page and before each change (see Epic 6, *Change only the units I have permission for*). Shared services runs this service and calls it FS. FS has four environments: FS Dev, FS Integration, FS Staging and FS Prod. On each network, the product has three environments: Dev, Staging and Prod. This item is about those on NIPR, where engineers build and test every change before they promote it to Warp Core Secret. Today NIPR Dev uses FS Dev, NIPR Staging uses FS Integration and NIPR Prod uses FS Prod. FS Dev is unstable. It sometimes breaks the permissions that NIPR Dev checks. The product team can fix them, but each fix stops work on NIPR Dev. Also, NIPR Staging checks against FS Integration, which is two steps from FS Prod. So a change that passes on NIPR Staging may still fail in NIPR Prod. In the meantime, this item moves each copy one step closer to production. It comes before Item 122, *Keep my unit permission when the shared identity service moves to version 2.1*. Item 122 then tries version 2.1 on NIPR Staging against FS Staging.

**We ship**
- NIPR Dev checks permissions against FS Integration instead of FS Dev.
- NIPR Staging checks permissions against FS Staging instead of FS Integration.
- NIPR Prod keeps checking against FS Prod. Nothing changes there.
- In FS Integration and FS Staging, the product team sets up the groups and permissions that the testers on NIPR Dev and NIPR Staging use today. Each tester keeps unit permission for the same units as before the move. This includes the groups each test role holds for the test squad (see *Test squad* in the spec.md glossary).
- Built with Warp Core's and FS's own settings. No code changes. No behaviour is added or removed.

**Out of scope**
- Moving to FS version 2.1: Item 122.
- Changing anything in NIPR Prod or FS Prod: nothing, because NIPR Prod already uses FS Prod.
- Changing the product's environments on SIPR: nothing.

**Test cases**
None of its own. Every test case of Epic 6 still passes, unchanged.

**Done when**
- The full suite passes unchanged on NIPR Dev against FS Integration and on NIPR Staging against FS Staging.
- The directory of the product's apps in Warp Core on NIPR (see Item 124, *Find every copy of the product's apps from one directory*) notes the new FS environment for NIPR Dev and NIPR Staging.
- On NIPR Staging, a tester with unit permission for the test squad records a status change, dismisses a draft and submits a report. The product refuses each of these changes from a tester without that permission. The test squad's data stays unchanged.

---

## Item 101 — Get asked about the status emails I draft

**Epic** Epic 43 — Send my report by email without retyping it · **Kind** Delivery · **For** unit reporter · **Covers** 43.6, 43.7 · **Blocked by** nothing

**As a** unit reporter, **I want** the product to record each status email I draft, with who drafted it, from which report and when, and to count them by unit where the product team looks, **so that** the product team can ask me who still wants my status by email. Then they can fit the email to what I send.

**Context**
A reporter can draft an email from a submitted report in its unit's history. The product builds a status email from the report's latest version and opens it in Notepad. The reporter copies it into their own email (see Epic 43). The product doesn't record who drafts one. So the product team can't find the reporters who use it and ask them who they send it to and why. This slice adds that record and a dashboard of it by unit, which 43.V1 needs. The product team already keeps a product portfolio dashboard in Quiver, Foundry's tool for analysis and dashboards. The new dashboard sits beside it. This item is the only open item on Epic 43.

**We ship**
- Each time a reporter drafts a status email, the product records the user, the report and the time.
- The product team can read the record. It is never published, so no field is added to the published dataset and subscribers see no change.
- A Quiver dashboard beside the product team's product portfolio dashboard shows the record by unit. For each unit whose reporters have drafted a status email, it shows the unit, how many they drafted in the last 30 days and how many in total. Only the product team can open it.
- The status email and the way it opens are unchanged.
- Built with Warp Core's low-code tools.

**Out of scope**
- Asking the reporters who they send it to: nothing, because 43.V1 does that once this ships.
- Changing the status email's text: nothing, until 43.V1 shows a change is needed.

**Test cases**
Copied from Epic 43 in test-cases.csv. Make any change there first.

**43.6 · Success · Each drafted status email is recorded**
- **Given** User 1 drafts an email from a report of All EHF C2 Node Systems of 4 SOPS
- **When** The product team reads the product's record of status emails
- **Then** It holds User 1, the report and the time they drafted it. Nothing about it is in the published dataset

**43.7 · Success · The status email dashboard counts emails by unit**
- **Given** Reporters of 4 SOPS drafted 2 status emails 10 days ago and 1 status email 40 days ago, and nobody in Unit B has drafted one
- **When** The product team opens the status email dashboard
- **Then** It shows 4 SOPS with 2 in the last 30 days and 3 in total, and doesn't list Unit B

**Done when**
- Automated tests citing cases 43.6 and 43.7 fail against today's product and pass once the record and the dashboard ship. Cases 43.1 to 43.5 still pass.
- In Secret production, a product team member drafts a status email from a test squad report. They find it in the record with their name, the report and the time. The test squad's counts in the dashboard each go up by one. The published dataset is unchanged.

---

## Item 132 — Get my command's statuses back quickly after an outage, without waiting on the SIPR-to-SIPR pipeline

**Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **For** watch officer · **Covers** no new case: every test case of Epic 1 and Epic 31 still passes, unchanged · **Blocked by** nothing

**As a** watch officer, **I want** the product team to regenerate the published dataset straight from the saved reports, **so that** my command's products get every current status back soon after publishing breaks.

**Context**
Each version of a report is saved in the private dataset and published to the published dataset. The published dataset has two views: the published reports and the published reportables (see *Published dataset* in the spec.md glossary). Today these views are generated only through a pipeline that runs from SIPR to SIPR. So the published dataset can be rebuilt only by running that pipeline. By 10 November 2026, publishing had broken. Reports were still saved and reached subscribers, but statuses stopped updating. The product team found recovery hard because every fix had to go through the pipeline. A rollback of recent changes didn't restore publishing. No data was lost, because every report is still in the private dataset. The engineers restored service by pointing the pipeline at views of the product's data they made by hand. Item 136, *Keep my command's statuses publishing safely in every environment until the pipeline is removed*, keeps those views in every environment until the pipeline is gone. This item removes the pipeline. It is OSIT-567 in the product team's tracker. The product team can then regenerate the views from the private dataset whenever it needs to. Subscribers build on the current fields and values, so they must read the same ones as today. Item 136 finds which installation broke publishing and guards against it. Item 131, *Get every release checked all the way to the OPSCAP dashboard, in Secret staging before production*, checks each release all the way to the OPSCAP dashboard. This item makes recovery faster, whatever the cause. Item 130, *Read only the reports that still stand from one published output*, builds the current reports as a view of the published reports. That view should be built the same way, so it can be regenerated too.

**We ship**
- The published reports and the published reportables are generated straight from the private dataset, without the SIPR-to-SIPR pipeline. The engineers choose how, using Warp Core's low-code tools wherever they allow it.
- The product team can regenerate both views from the private dataset at any time. The regenerated views hold every version of every report saved on the Operations installation, with the latest version of each marked. They also hold each reportable's reported status.
- A short guide says how to regenerate the views and how to check them afterwards. It is kept with the product team's other release guides.
- Saving a version and publishing it stay one step on SIPR. If publishing fails, the submission still fails (see Epic 30, *Get a failed submission fixed without reporting it*).
- The views still cross the diode to the TOP SECRET network as they do today.
- Once the pipeline is retired, the views made by hand that Item 136 keeps are removed. So is the step in the SIPR release checklist that sets them up.
- The pipeline is retired only after the new views have matched the old ones field by field. They must match on the NIPR copy, on Secret staging and in production on both networks.
- Before the change reaches production, the product team tells subscribers' development teams when it happens. It also tells them that their fields and values stay the same.
- No field is added to, removed from or renamed in the published dataset, and no value is added to any field. No behaviour is added or removed.

**Out of scope**
- Keeping the views made by hand in every environment until the pipeline is gone, and preventing the outage's cause: Item 136, *Keep my command's statuses publishing safely in every environment until the pipeline is removed*.
- An alert when statuses stop updating: nothing yet. If one is needed, a delivery item on Epic 31 adds it, and the epic gets its case written first.

**Test cases**
None of its own. Every test case of Epic 1 and Epic 31 still passes, unchanged.

**Done when**
- The full suite passes unchanged on the NIPR copy and in Secret production.
- On Secret staging, the product team deletes the published views and regenerates them from the private dataset with the guide. Every field and value matches what was there before.
- In Secret production, a test squad status change shows its new status in the published reportables on both networks and on the OPSCAP dashboard. The activity dashboard on each network shows each command's activity as nominal.
- The SIPR-to-SIPR pipeline is retired, the views made by hand and their setup step are gone, and the item's result says where the guide is.
- Subscribers' development teams were told before the change, and none reports a difference in what it reads.

---

## Item 121 — Keep my reports crossing to the TOP SECRET network, whatever characters they hold

**Epic** Epic 1 — Report once, reach every subscriber; Epic 31 — Keep reports reaching my command's network · **Kind** Upkeep · **For** watch officer · **Covers** no new case: every test case of Epic 1 and Epic 31 still passes, unchanged · **Blocked by** nothing

**As a** watch officer, **I want** reports to cross the diode whatever characters a reporter types into them, **so that** my command's products never lose reports to a character the diode can't carry.

**Context**
When a report is submitted, it is published to the published dataset on Warp Core Secret and carried across the diode to the TOP SECRET network (see Epic 1, *Report once, reach every subscriber*). Some characters can't cross the diode. A hidden character in a report's fields stopped the published reports reaching Warp Core Top Secret for 2 months (see Epic 31, *Keep reports reaching my command's network*, under 31.V1). The product team fixed it by filtering that character out. Copying and pasting can add more hidden characters, so the release card *Release includes migration* checks for them by hand. But a filter stops only the characters we already know about. A new one would stop the reports again. They would stay stopped until the activity dashboard shows it and someone finds the cause.

This item tries another way. The product encodes each report's text fields in Base64 in the copy carried across the diode. It decodes them on the TOP SECRET network. Base64 writes any text with only plain letters, digits and a few symbols, so every character a reporter types can cross. Subscribers on both networks read the same fields and values as today. We don't yet know whether the diode's guard lets encoded fields through. Guards that inspect content sometimes block what they can't read. The diode isn't the product's, so the platform owners decide (see A78, *the diode passes encoded fields*). So the item asks them first. It then tries the change on the test squad's reports only (see *Test squad* in the spec.md glossary). It moves every unit's reports to the change only once a test squad report has crossed and decoded to the same text. If the guard blocks encoded fields, the item stops there, and the filter and the hand check stay.

**We ship**
- Before anything is built, the product team asks the platform owners whether the diode's guard passes text fields encoded in Base64. The team records the answer. If they say no, the item stops, and its result says why.
- On Warp Core Secret, each text field of a test squad report is encoded in Base64 in the copy carried across the diode. The published dataset on Warp Core Secret is unchanged.
- On Warp Core Top Secret, the fields are decoded before the reports reach the published dataset there. Subscribers there read the same fields and values as before.
- A test squad report whose text holds a hidden character must first cross and decode to the same text. Once it has, every unit's reports are encoded and decoded the same way.
- Only then is the filter retired. The hand check is also dropped from the release card *Release includes migration* at that point.
- Built with Warp Core's low-code tools wherever they allow it.
- No field is added to, removed from or renamed in the published dataset on either network. No behaviour is added or removed.

**Out of scope**
- Encoding the published dataset that subscribers read on Warp Core Secret: nothing, because subscribers build on its fields.
- Changing the diode or its guard: nothing, because the diode isn't the product's.
- A new alert when reports stop arriving on the TOP SECRET network: nothing, because the activity dashboard there already shows it (see Epic 31).

**Test cases**
None of its own. Every test case of Epic 1 and Epic 31 still passes, unchanged.

**Done when**
- The platform owners' answer is in the item's result, and A78 is closed with it.
- The full suite passes unchanged on the NIPR copy and in Secret production.
- In Secret production, someone submits a test squad report whose text fields hold a hidden character. It arrives in the published dataset on Warp Core Top Secret with the same text, and the activity dashboard there shows it.
- Once every unit's reports are encoded, the activity dashboard on Warp Core Top Secret shows each command's activity as nominal.
- The release card *Release includes migration* no longer asks for the hand check.

---

## Item 117 — Get failure notifications checked in every full regression test, before a change reaches me

**Epic** Epic 30 — Get a failed submission fixed without reporting it · **Kind** Delivery · **For** unit reporter · **Covers** 30.8–30.11, 30.14, 30.15 · **Blocked by** nothing

**As a** unit reporter, **I want** the product team to check that a failed submission still notifies them each time they test a change in full, **so that** a change that silences the notifications is caught before a real fault in my reporting goes unnoticed.

**Context**
When submitting a report fails, the product team is notified of the failure and when it happened (cases 30.1 and 30.12, *the product team notified of a failed submission, on its own or with other drafts*). Today the product team has no way to make saving fail on purpose in the running product. So a change could stop the notification in Secret production without anyone seeing it. No one would know until a real fault went unreported and a reporter had to report it. On 29 October 2026, Item 77, *Get changes to reporting sooner, from one path through each workflow*, changed the workflows that include the notification. This item adds a feature flag on the test squad (see *Test squad* in the spec.md glossary). While the flag is on, the test squad's reports fail to save on purpose. This lets the product team check the notification during full regression testing. The flag goes all the way to Secret production, so it applies only to the test squad, and only while it is on. Every other unit keeps recording status changes and submitting reports as usual. Item 76, *How often would a feature flag have kept a bad change from every reporter?*, is in archive/done-items.md. It led the product team to recommend against using feature flags to release a change to a few users. This flag releases no change to any user. It only makes the test squad fail. Epic 30's *Output* now says so, and cases 30.8 to 30.11 are new.

**We ship**
- A feature flag on the test squad. Only the product team can turn it on or off.
- While the flag is on, each report submitted on the test squad fails to save, whether it is submitted on its own or with other drafts at once. Nothing from it reaches the published dataset.
- The failure takes the same path as a real one, so the product team is notified that a submission failed, and when, as case 30.1 says.
- The flag applies only to the test squad. While it is on, every other unit's reportables can still have status changes recorded. Their reports can still be submitted, saved and published as usual. No notification is sent for them.
- If the product cannot check whether the flag is on, the test squad's reports save as usual. This follows the rule the product team agreed for feature flags on 22 September 2026: a check that fails gives the behaviour from before, never an error.
- During full regression testing in Secret production, the product team turns the flag on and submits test squad drafts. It checks for a notification for each, then turns the flag off. The flag is off at every other time.
- Built with Warp Core's low-code tools wherever they allow it.
- No field is added to, removed from or renamed in the published dataset.

**Out of scope**
- Making a correction fail on purpose, to check case 30.2, *the product team notified of a failed correction*: nothing for now.
- Making recording and submitting in one go fail on purpose: nothing, because a failure in one go notifies no one (case 30.7, and Item 107, *Get real submission faults noticed, without false alarms from reporting in one go*).
- Releasing a change to a few users behind a feature flag: nothing, because the product team recommends against it for now (see Item 76).
- Running the check in the end-to-end tests: nothing, because those tests run only on the copy of the product on NIPR (see Epic 34, *Get changes to the product without waiting on manual testing*).

**Test cases**
Copied from Epic 30 in test-cases.csv. Make any change there first.

**30.8 · Success · The test squad's flag makes a submission on its own fail and notify**
- **Given** The test squad's feature flag is on, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits its draft on its own
- **Then** Saving the report fails, nothing reaches the published dataset, and the product team is notified that a submission failed, and when

**30.14 · Success · The test squad's flag makes submissions at once fail and notify**
- **Given** The test squad's feature flag is on, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits it with System 2's draft at once
- **Then** Saving the report fails, nothing reaches the published dataset, and the product team is notified that a submission failed, and when

**30.9 · Failure · The test squad's flag doesn't affect a real unit's submission on its own**
- **Given** The test squad's feature flag is on
- **When** A reporter at 4 SOPS records a status change of All EHF C2 Node Systems, then submits its draft on its own
- **Then** The status change is recorded, each report is saved and published as usual, and the product team is not notified

**30.15 · Failure · The test squad's flag doesn't affect a real unit's submissions at once**
- **Given** The test squad's feature flag is on
- **When** A reporter at 4 SOPS records a status change of All EHF C2 Node Systems, then submits its draft with Endurance Mission's draft at once
- **Then** The status change is recorded, each report is saved and published as usual, and the product team is not notified

**30.10 · Failure · No forced failure when the test squad's flag can't be checked**
- **Given** Every required report field is filled in for System 1 of the test squad, and the product cannot check whether the test squad's feature flag is on
- **When** A member of the product team submits its draft
- **Then** The report is saved and published as usual, and the product team is not notified

**30.11 · Reverted · No forced failure once the test squad's flag is off**
- **Given** The test squad's feature flag was on and has been turned off, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits its draft
- **Then** The report is saved and published as usual, and the product team is not notified

**Done when**
- An automated test for each case of 30.8 to 30.11, 30.14 and 30.15, citing its ID, fails against a stub and passes against the product. Cases 30.1 to 30.7, 30.12, 30.13 and 30.16 still pass.
- In Secret production, with the flag on, a member of the product team submits a test squad draft on its own, then two at once. Each fails to save, and the product team gets a notification for each, with its time. While the flag is on, the activity dashboard shows every other unit's reports arriving as usual.
- With the flag turned off, a test squad draft is submitted and published, and no notification is sent.
- The item's result says where the flag is and how the product team turns it on and off.

---

## Item 100 — Get my joining unit's changes made from one squadron type

**Epic** Epic 23 — Keep each unit's list of systems as data, not code, and each delivered epic whose parts the inventory finds still reading [FS] Squadron · **Kind** Upkeep · **For** unit reporter · **Covers** no new case: every test case of Epic 23 and of each delivered epic still passes, unchanged · **Blocked by** nothing

**As a** unit reporter in a unit joining the product, **I want** the product team to make changes to my unit the same way as to any other, **so that** a change to my unit's reportables doesn't wait on hand steps only some of the team know.

**Context**
The product's data is part way through moving units from a legacy squadron type, [FS] Squadron, to a new one, [FS2] Squadron. The units already in the product have both. A joining unit is added only as an [FS2] Squadron. Item 91, *Spike and guide: get my unit's page generated from the template*, changes Create Function to take an [FS2] Squadron. Item 133, *See my unit's OPSCAP in the top half of its page and its SYSCAP in the bottom half*, moves Create Mission, Create System and Create Subsystem the same way. This is because a joining unit's reportables are entered as those types too. The engineers found other parts that still read the legacy type: the Create Component action and the resource management pages. On those pages, the product team picks a unit and manages its reportables. The pages pick, sort and link a unit's reportables through [FS] Squadron, so a joining unit doesn't appear in them. The product team can still change a joining unit's reportables by running the actions directly in Foundry, as Item 91's guide says. But each change takes hand steps that the other units don't need. The gap grows with every unit that joins. A team taking over would inherit both types.

Reporters aren't meant to see either type. But changing between training and operations opens a window about [FS2] Squadron that a reporter can't close. Item 144, *Switch between the Training and Operations installations, offered only the one I'm not on*, fixes that. A joining unit reaches its reporters without this slice, so this slice moves no unit into the product. It is worth doing only if it adds no risk to reaching more units or to the units already reporting. So it works in two halves. The first half adds. It moves each part that reads [FS] Squadron to [FS2] Squadron, beside what is already there. So nothing that a reporter or a joining unit uses changes. The second half removes. It retires the legacy links and the legacy type. This touches the data that the units already in the product report through. Work stops at any part whose change could touch what reporters report through, or how a unit joins. Before that part goes ahead, the product owner decides its order against Epic 32, *Get the status of every operational unit presented to or retained by my command*. Whoever on the team has room for it does this work alongside the work to reach more units.

**We ship**
- An inventory of every part that reads [FS] Squadron, starting from the list of legacy dependencies that Item 91 records. For each action, page, function and pipeline, it shows whether the part is migrated, kept for now or retired. It also shows whether changing the part touches anything a reporter uses or how a unit joins. The product owner sees the inventory before anything in it changes.
- The Create Component action takes an [FS2] Squadron, as Item 91 does for Create Function and Item 133 does for Create Mission, Create System and Create Subsystem. This lets the legacy type be retired. It offers joining units no new type of reportable: no joining unit is given Components.
- The resource management pages pick, sort and link a unit's reportables through [FS2] Squadron. So a joining unit can be managed there like any other. The units already in the product still show and change as before.
- The legacy and new identifiers of each unit already in the product are reconciled before any link between them is removed.
- The legacy links are retired first, then the [FS] Squadron type. This happens only once every part that read them has moved and passed on the NIPR copy and in Secret production. It also happens only if the inventory shows that retiring them touches nothing reporters report through. Otherwise the removal waits until the product owner sets its order.
- Item 91's guide drops the hand steps this makes unnecessary.
- No behaviour is added or removed: every reporter reports and every subscriber reads as before.
- It is built with Warp Core's low-code tools.

**Out of scope**
- Changing Create Function, and the hand steps that cover the gap meanwhile: Item 91.
- Moving Create Mission, Create System and Create Subsystem to [FS2] Squadron: Item 133.
- Removing the five reportable types, or giving a joining unit Components: nothing.
- Moving the units already in the product into data and onto generated pages: Item 87, *Get a new reportable offered without waiting on an engineer*.

**Test cases**
None of its own. Every test case of Epic 23 and of each delivered epic still passes, unchanged.

**Done when**
- The inventory lists every part that read [FS] Squadron, and what became of each, and the product owner has seen it.
- The full suite passes unchanged on the NIPR copy before and after each part moves, and again in Secret production.
- On the NIPR copy, a member of the product team opens a unit kept only as [FS2] Squadron in the resource management pages. They add, reorder and retire a Function there. A unit already in the product shows and changes as before.
- In Secret production, after the legacy type is retired, a status change is recorded, submitted and corrected on the test squad. It reaches the published dataset once.
- Item 91's guide no longer lists the hand steps for a unit kept only as [FS2] Squadron.

---

## Item 140 — Get questions about how I report answered without waiting on an engineer

**Epic** Epic 27 — See the drafts I left waiting · **Kind** Upkeep · **For** unit reporter · **Covers** no new case: Epic 27's cases 27.11 to 27.21 still pass, unchanged · **Blocked by** Item 113, *Get the stale-draft view judged by how soon my reports go in*, Item 139, *Get asked why my unit's reports are slow*

**As a** unit reporter, **I want** the product team to answer its own questions about how units report, **so that** what it learns about my reporting doesn't wait on an engineer.

**Context**
The product team wants to answer its own questions about how units report, without waiting on an engineer. The product keeps a record of each status change, draft and report. It records who recorded, submitted, corrected or dismissed each one, and when (Epic 6's cases 6.1 and 6.11 to 6.13, *each allowed change is recorded with the user and when*). The unit and the command with tactical control of it are in other tables. Users' names and email addresses are in Warp Core's directory. So every question about how units report starts with an engineer joining these by hand. The survey's reporter list does that now. The March to July 2026 figures were also taken by hand. Item 113 builds the *Stale draft experiment* tab and Item 139 builds the *Reporting time by reporter* tab. Each one joins the same tables again. This slice joins them once, into one dataset. The product team reads it in Quiver or Contour, Foundry's tools for analysis. Anyone on the product team, engineer or not, can then build their own analysis on it. This slice also moves both tabs onto the dataset, so the same joins answer every question. The dataset is part of what the team taking over inherits, so they can keep measuring the product after handoff.

**We ship**
- One dataset in Warp Core Secret production, with one row per draft. Each row holds its unit, the command with tactical control of the unit, and its reportable. It also holds the time of incident and when the status change was recorded. It holds who recorded it, whether and when its report was first submitted, corrected or dismissed, and by whom. Each user shows their name, and their email address where Warp Core's directory holds one.
- Each column has a short description in Foundry, so someone who isn't an engineer can tell what it means and build their own analysis.
- Each row keeps the classification of its reportable. So a person sees only the rows they are cleared for (see Epic 9, *Show each reportable only to people cleared for it*).
- Only the product team can open it, because it names reporters. It is never published, so no field is added to the published dataset and subscribers see no change.
- The *Stale draft experiment* and *Reporting time by reporter* tabs read from it instead of joining the tables themselves. They show what they showed before.
- It updates when the product's records do, so it is never older than the dashboards that read it.
- No behaviour is added or removed: every reporter reports and every subscriber reads as before.
- It is built with Warp Core's low-code tools only, so the product team can keep it working after handoff.

**Out of scope**
- The status email record and its dashboard: Item 101, *Get asked about the status emails I draft*, builds them separately. They move onto this dataset only once Item 101 is done, through an upkeep item of their own.
- Giving the team taking over access to it: Item 67, *Give the team taking over the access it needs*.
- Showing it to S9ALA's leadership or to subscribers: nothing, because it names reporters and only the product team needs it.
- New dashboards on it: nothing. Each one comes with the epic and item whose validation case needs it.

**Test cases**
None of its own. Epic 27's cases 27.11 to 27.21 still pass, unchanged.

**Done when**
- The full suite passes unchanged on the NIPR copy before and after both tabs move onto the dataset, and again in Secret production.
- In Secret production, each tab shows the same counts and times for the same period before and after the move.
- In Secret production, a product team member who isn't an engineer answers a question the tabs don't answer, such as how many reports each command's units submitted last month. They answer it from the dataset in Quiver or Contour, with no help from an engineer.

---

## Item 145 — Read each app's release notes in shared services from What's new

**Epic** Epic 52 — Read what's new in the app I'm using · **Kind** Delivery · **For** unit reporter and watch officer · **Covers** 52.1–52.10 · **Blocked by** nothing

**As a** user of OSIT or the OPSCAP dashboard, **I want** What's new to open that app's release notes in shared services, **so that** I can read what has been released and fixed instead of landing in the legacy release note editor.

**Context**
Today, What's new in the OSIT and OPSCAP dashboard menus opens the legacy release note editor. This is a WYSIWYG editor, a page for writing formatted text. Each app keeps its own editor. Shared services now keeps the release notes of the apps it serves in one place. It already holds both apps' notes, including those written in the legacy editor. Epic 52 is new. It makes What's new open shared services' notes. It also removes the internal release notes link from both apps. That link was only for people within S9ALA, and nobody has kept its notes up to date. So every case of Epic 52 except 52.5 fails today. Each app runs in several copies. OSIT runs on NIPR and in both of its installations on SIPR. The OPSCAP dashboard runs on NIPR, SIPR and JWICS. We believe shared services' release notes run on each of these networks. But we haven't confirmed this for JWICS (see A85, *shared services' release notes run on every network the apps do*). So before repointing, the product team asks shared services where its release notes run. If a network has none, the product team asks the product owner what What's new opens there. It does this before it repoints that copy. This item builds all of Epic 52.

**We ship**
- In OSIT's menu, What's new opens shared services' release notes for OSIT.
- In the OPSCAP dashboard's menu, What's new opens shared services' release notes for the OPSCAP dashboard.
- This holds in every copy of OSIT and the OPSCAP dashboard. That means NIPR and SIPR, including both of OSIT's installations there. It also means JWICS, where the OPSCAP dashboard also runs.
- No item in either app's menu opens the legacy release note editor.
- Neither app offers the internal release notes link any more.
- The rest of each menu works as before. Opening What's new changes nothing a user has recorded, such as a waiting draft.
- We build it with Warp Core's low-code tools, because a team taking over would change it only with those tools (see A29, *the team taking over uses only low-code tools*).

**Out of scope**
- Changes to shared services' release notes, or to what they say: nothing, because shared services runs them.
- Repointing What's new in any app other than OSIT and the OPSCAP dashboard: nothing, because Epic 52 covers only these two.
- Moving the notes written in the legacy release note editor: nothing, because shared services already holds them.
- Retiring the legacy release note editor and its notes: nothing, because Epic 52 doesn't ask for it.

**Test cases**
Copied from Epic 52 in test-cases.csv. Make any change there first.

**52.1 · Success · OSIT's What's new opens its shared services release notes on Operations**
- **Given** The user is on 4 SOPS's page in OSIT, on the Operations installation
- **When** They choose What's new in the menu
- **Then** Shared services' release notes for OSIT open, and the legacy release note editor does not

**52.2 · Success · The OPSCAP dashboard's What's new opens its shared services release notes on SIPR**
- **Given** The user has the OPSCAP dashboard open at its main page on SIPR
- **When** They choose What's new in the menu
- **Then** Shared services' release notes for the OPSCAP dashboard open, and the legacy release note editor does not

**52.3 · Failure · OSIT's menu doesn't open the legacy release note editor**
- **Given** The legacy release note editor still holds OSIT's old notes
- **When** The user looks through OSIT's menu
- **Then** No item in the menu opens the legacy release note editor

**52.4 · Empty · Notes written before the move still show**
- **Given** The last note the product team wrote in OSIT's legacy release note editor
- **When** The user chooses What's new in OSIT's menu
- **Then** Shared services' release notes for OSIT list that note

**52.5 · In progress · A waiting draft is untouched by What's new**
- **Given** The reporter is on 4 SOPS's page in OSIT, with a draft waiting for MILSTAR/AEHF C2 (SCN)
- **When** They choose What's new in the menu, then go back to 4 SOPS's page
- **Then** The draft is still waiting, unchanged

**52.6 · Success · OSIT doesn't offer the internal release notes link**
- **Given** The user is on 4 SOPS's page in OSIT
- **When** They look through OSIT's menu and page for the internal release notes link
- **Then** OSIT doesn't offer the internal release notes link

**52.7 · Success · OSIT's What's new opens its shared services release notes on Training**
- **Given** The user is on 4 SOPS's page in OSIT, on the Training installation
- **When** They choose What's new in the menu
- **Then** Shared services' release notes for OSIT open, and the legacy release note editor does not

**52.8 · Success · The OPSCAP dashboard's What's new opens its shared services release notes on JWICS**
- **Given** The user has the OPSCAP dashboard open at its main page on JWICS
- **When** They choose What's new in the menu
- **Then** Shared services' release notes for the OPSCAP dashboard open, and the legacy release note editor does not

**52.9 · Failure · The OPSCAP dashboard's menu doesn't open the legacy release note editor**
- **Given** The legacy release note editor still holds the OPSCAP dashboard's old notes
- **When** The user looks through the OPSCAP dashboard's menu
- **Then** No item in the menu opens the legacy release note editor

**52.10 · Success · The OPSCAP dashboard doesn't offer the internal release notes link**
- **Given** The user has the OPSCAP dashboard open at its main page
- **When** They look through the OPSCAP dashboard's menu and page for the internal release notes link
- **Then** The OPSCAP dashboard doesn't offer the internal release notes link

**Done when**
- Each case of 52.1 to 52.10 has an automated test that cites its ID. The test fails against a stub and passes against the product.
- In each copy of each app, a user chooses What's new and it opens that app's release notes in shared services. The app offers no internal release notes link. This covers NIPR, SIPR, JWICS and both of OSIT's installations.
- The item's result records where shared services' release notes run. A85 is closed with that answer.

---

## Item 122 — Keep my unit permission when the shared identity service moves to version 2.1

**Epic** Epic 6 — Change only the units I have permission for · **Kind** Upkeep · **For** unit reporter · **Covers** no new case: every test case of Epic 6 still passes, unchanged · **Blocked by** Item 123, *Keep my permissions working on each copy of the product while changes are tried*

**As a** unit reporter, **I want** the product on NIPR to move to version 2.1 of the shared identity service without testers losing unit permission, **so that** engineers keep building and testing changes before they reach me.

**Context**
On each unit page and before each change, the product asks the shared identity service whether a user has unit permission (see Epic 6, *Change only the units I have permission for*). Shared services runs the service and calls it FS. Shared services plans to release FS version 2.1, but it isn't available yet. The product team meets shared services on 3 November 2026 to discuss it. In summer 2026 an earlier update to FS changed the shape of its permissions and groups. Several units could not report for a day or two, until Rise8 created the groups and permissions the new version expected. We don't yet know whether version 2.1 changes them too (see A79, *FS version 2.1 keeps the product's permissions*). This item moves the product on NIPR. Engineers build and test every change on NIPR before they promote it to Warp Core Secret. So this item asks shared services first. It then tries the move on NIPR Dev and NIPR Staging before NIPR Prod. Item 123 blocks this item, so that NIPR Staging tries version 2.1 against FS Staging, one step from FS Prod.

**We ship**
- At the meeting on 3 November 2026, the product team asks shared services three things: what version 2.1 changes in the permissions and groups the product checks, when it reaches each FS environment, and when FS Prod moves to it. The team records the answer.
- Nothing else starts until version 2.1 is available in FS Integration. Once Item 123 is done, NIPR Dev checks permissions there.
- Before each environment moves, the product team creates in FS any groups and permissions that version 2.1 expects. Each user keeps unit permission for the same units as before.
- The product moves to version 2.1 on NIPR Dev, then NIPR Staging, then NIPR Prod. Each environment moves only after the one before it passes every check under *Done when*.
- As today, the product keeps no permissions of its own. It refuses every change while it can't reach FS (see Epic 6).
- The team uses Warp Core's and FS's own settings wherever they allow it. No behaviour is added or removed.

**Out of scope**
- Pointing each environment at a different FS environment: Item 123.
- Moving the product on SIPR to version 2.1: no item yet.
- Changing who holds the product's permissions in FS: nothing, because unit administrators manage their groups' membership.

**Test cases**
None of its own. Every test case of Epic 6 still passes, unchanged.

**Done when**
- The item's result includes shared services' answer, and A79 is closed with that answer.
- The full suite passes unchanged on NIPR Dev and NIPR Staging against version 2.1.
- On NIPR Staging, a tester with unit permission for the test squad records a status change, dismisses a draft and submits a report. The product refuses each of these changes from a tester without that permission.
- On NIPR Prod, on the day it moves, the full suite passes unchanged. A tester with unit permission for the test squad is offered the UI to change data.

---

# Roadmap epics

This section lists every epic not yet delivered, in rank order. Each epic shows the reasons behind its score and its validation cases. Its test cases are in test-cases.csv. An epic keeps its number for life, so the numbers below are not in sequence. Once an epic is delivered, it moves to spec.md.

## Epic priority

Score = (Value × Confidence) ÷ Complexity. Epics are listed highest first. Value (1–4) is how far the epic moves the vision in spec.md, and for how many users. The product owner has put the vision's parts in order. The highest part an epic moves caps its Value: *up to date and accurate* at 4, *mission relevant* at 3 and *adaptable* at 2. An epic that moves none of them directly scores 1, however useful it is to someone. Confidence (50%, 80% or 100%) is how sure we are of the other two numbers. It stays at 50% while the problem is only our belief. Complexity (1–5) is how hard or risky the epic is to build.

Leadership is exploring handing the product to another team. That team would change it only with Warp Core's low-code tools (see A29, *the team taking over uses only low-code tools*). The handoff is likely but not decided, and the product owner expects it to be quarters away. So Complexity also counts anything an epic needs beyond those tools, because nobody could maintain it after a handoff. Who maintains the product in the long run is an open question for leadership: Rise8, another team or the commands themselves. The options brief sets out this question. The scores below are not yet judged against each option.

**Epic 11 — Invalidate a report whose status change was wrong** · Score 1.60
- **Value 4.** The vision's *up to date and accurate*. A report may name the wrong reportable, or give a time of incident later than the real one. Either way, every subscriber is left on a status that was never true, and nothing in the product removes it. A reporter can replace a wrong status by recording the right one with the same time of incident (see Epic 8's cases 8.10, 8.12 and 8.13, *the status change recorded later gives the reported status*). But the wrong report still reads as valid in the published reports. It serves every reporter who makes a mistake. The product's data shows mistakes are common.
- **Confidence 80%.** In October 2026 the product's data held about 600 reports that shared their reportable and time of incident with another report. The product team reads these as reporters fixing a mistake. This is usage data, and it shows wrong statuses. On 3 November 2026 5 SWS Det 1's crew told us they submit duplicate reports to replace a stale one. They also asked to cancel a report. Nobody knows how often the reportable or time of incident is wrong. spec.md described this epic as delivered, but the product has never had it.
- **Complexity 2.** The product saves a last version of the report, marked invalid, in the private dataset. The published dataset leaves the report out. Reported status skips it. Both use parts the product already has. The published dataset gains no field, so subscribers and the OPSCAP dashboard need no change. Invalidating a report and submitting its replacement in one step publishes both together, in one Action (Item 128). Starting the replacement from the wrong report's values only fills in that Action's form (Item 137).

**Epic 27 — See the drafts I left waiting** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, but only for the drafts that wait. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change. Nearly all the wait came before the change was recorded. This epic doesn't touch that wait (see A50, *the call comes first*, tested for Epic 20, *Get a draft from a system's own status*). But for some units, most of the time before a report reaches the commands passes between the draft and its submission. These units are 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. So these units see the view first. The drafts that wait hours or days may still be reports a command needed sooner (see A53, *the late reports are the ones commands need*). Each one leaves stakeholders with an old status and a reason to ask the unit for their own copy (see A37, *stakeholders stop asking for their own copy*). Addresses A53 and A74, *quick units gain from the stale-draft view*.
- **Confidence 50%.** The product owner confirms that old drafts sink under newer ones in a list that can be collapsed. The product's data shows most drafts don't wait. How many do wait, and whether they wait because they are buried, is only our belief. On 3 November 2026 5 SWS Det 1's crew, one of the six units, said it doesn't make sense that drafts aren't sent out. So some reporters may leave a draft because they think recording the change sent it. It stays our belief until Item 63, *See my stale drafts above the list*, a probe, shows them to reporters and counts what happens. Once the probe has its list of late reports, 27.V3 covers whether commands needed them sooner.
- **Complexity 1.** An oldest-first view of stale drafts and a count on the unit page, with no notifications. Only a feature flag's group sees it. Warp Core's low-code tools give this without code, and it can be taken down again. That makes it a cheap test of the problem.

**Epic 29 — Default my report's classification to its reportable's** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, a little. A subscriber allowed to see only a report's classification gets its text but not its status change. It affects only reports classified lower than their reportable. We believe these are rare mistakes. Addresses A77, *a unit's reportables share one classification*.
- **Confidence 50%.** Nobody knows why a report would be classified lower on purpose. Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's*, a probe, ships the default. It counts reports classified lower than their reportable, before and after the default.
- **Complexity 1.** The draft's report classification defaults to its reportable's. A check tests whether the selected reportables share one classification. Both fit within Warp Core's low-code tools and can be taken down again.

**Epic 21 — Say why I invalidated a report** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, a little. A subscriber who sees a report marked invalid can't tell why, or which status is right. It serves only reporters who invalidate a report, which should be rare. It saves them calls from subscribers. Addresses A25, *invalidating needs no reason*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** Problem unconfirmed. Item 26, *Do subscribers call about invalidated reports?*, can count only once Epic 11, *Invalidate a report whose status change was wrong*, is live. We won't learn whether watch officers can already tell why (see A25) until its delivery starts. It can't start with a probe, because the reason is a new field in the published dataset, and subscribers may build on it.
- **Complexity 1.** One required field on the invalid version that Epic 11 saves and publishes.

**Epic 18 — Show me how to fix a wrong status change on a draft** · Score 1.00
- **Value 2.** The vision's *up to date and accurate*, a little. A reporter who can't fix a wrong status change on a draft may submit it wrong. Or they may wait for help while it stays unpublished. It serves only reporters who get a status change wrong before submitting. Without it, mistakes still get fixed, only more slowly.
- **Confidence 50%.** Problem unconfirmed. Epic 7 is live, so Item 73, *Be told how to fix a locked draft field*, a probe, ships the guidance and counts requests for help before and after it.
- **Complexity 1.** Guidance and a warning on top of the dismiss and record actions that Epics 7 and 10, *Hold a status change until it's confirmed* and *Record a status change*, already give.

**Epic 32 — Get the status of every operational unit presented to or retained by my command** · Score 0.80
- **Value 4.** The vision's *up to date and accurate*, then *mission relevant*. A unit is worth adding when a command needs its status for its mission. About 20 of CFC's roughly 35 operational units publish today. On 6 October 2026 the product owner said that every operational unit presented to or retained by a command must publish. Each unit that joins reports once, instead of to every command that asks. Its commands read its status, and why each reportable is down, from its own report. They no longer rely on second-hand status that may be late or wrong. MD3's units join first. They are the electronic warfare units CFC is presenting to component commands. The component commands read the reports on Maven. The published dataset already reaches Maven on SIPR. On 30 September 2026 a component command told us two things. Its products show only that a unit's system is down, and it learns why second-hand. Its new operations cell updates its status page on Maven by hand from each status email. Addresses A42, *units can be onboarded without Rise8*, A58, *presented units report once their component command can read them*, A59, *a component command builds its own view of the reports*, A60, *readers know what each status level means*, A67, *reporters keep using the product they report through*, A68, *the remaining units can be added within quarters*, A69, *a new unit can report with what the product does today*, A70, *one demonstration settles what a unit reports*, A71, *MD3's component commands read on Maven Top Secret*, A80, *publishing doesn't bypass a command's escalation*, and A81, *each unit has one command with tactical control*.
- **Confidence 80%.** On 6 October 2026 the product owner confirmed that every operational unit presented to or retained by a command must publish. MD3's units are presented to component commands, and those commands get the units' status second-hand today. Two staffs at one of those commands confirmed this. How fast units can be added is still only our belief (see A68). So is whether each unit can report with what the product does today (see A69). Item 56, *Which operational units, and which of their statuses, does each command need?*, is still gathering that answer. Item 83, *Where does the component command learn why a unit is down?*, is still finding out where the component commands learn this today.
- **Complexity 4.** About 15 units, each with its own reportables, command, reporters' permissions and page. Once Epic 23, *Keep each unit's list of systems as data, not code*, keeps units as data, adding each unit is a data change. Its page is generated from its data if Epic 23's probe shows that works (see A65, *a unit's page can be generated from its data*). If not, the product team builds the page, as it builds every unit's page today. Most of the epic rests on Epic 23, so Epic 23 comes first. Meanwhile, each unit's reportables and reporters are gathered before its first meeting. They are settled in a demonstration of its page on the copy of the product on NIPR (see Item 98, *See a demo of my unit's page and settle it in our first meeting*, and A70, *one demonstration settles what a unit reports*). The first unit's demo page is made by following the guide from Item 91, *Spike and guide: get my unit's page generated from the template*. So the first unit waits for that spike. The units already in the product move into data only after the joining units. Some units may need a kind of reportable the product doesn't offer (see A69). Nobody has timed adding a unit (see A68). The published dataset already reaches Maven Secret with no work from developers. Reaching Maven Top Secret adds no field. But nobody has checked whether the dataset arrives there, or connected it if not (see Item 89, *Read every report on Maven Top Secret, beside each unit's status*). Maven and Warp Core Secret are both Palantir Foundry. So each report's classification controls who sees it on Maven, as it does on Warp Core Secret (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).

**Epic 46 — See where each system is, by the name my command gives it** · Score 0.80
- **Value 3.** The vision's *mission relevant*. CSpOC thinks of its forces by site and platform, and units call it by site name. But the published dataset is arranged by unit, and says nothing about where a system is. So CSpOC can't put published status on its map, and its developer matches units' systems to sites by hand. On 14 October 2026 that developer asked for each system's location in the published data. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC said the same. He also supported the common operating picture of SPACECOM's J3. He renamed at least 70% of the published reportables by hand to names CSpOC's users know. He also turned site names into map points by hand. It serves the watch officers of CSpOC, of SPACECOM's J3 and of any command that reads status on a map. Addresses A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 80%.** Two developers who built two commands' views both match the published reportables to names and places by hand. Neither found a shared record of sites to use instead. Watch officers haven't been asked. We still don't know whether the product should publish the site and location. They may instead already be held as shared records on Maven that the published reportables could point to. Nor do we know at what classification a location may be published (see Item 111, *Which site is each system, and is it the product's to publish where it is?*).
- **Complexity 3.** Two fields on the published reportables. Their values are kept only in Secret production, as status levels are. The product team sets them as data, so the epic waits on Epic 23, *Keep each unit's list of systems as data, not code*. The fields can't be taken back once subscribers build on them. They must also cross the diode to Warp Core Top Secret (see A55). Where a satellite is comes from other sources, not from the unit, so the epic doesn't publish it.

**Epic 51 — Start my report's classification at the one my unit uses most** · Score 0.80
- **Value 2.** The vision's *mission relevant*, a little. Reporters keep choosing a product that doesn't make them set the same thing on every report. It saves time only at units whose reports mostly use a classification other than their reportables'. The more often a unit reports, the more time it saves. Some units submit hundreds of reports a month. It doesn't make the published status more accurate. Addresses A84, *a unit's usual release is safe as a default*.
- **Confidence 80%.** Capt Lancaster of 10 SOPS told us their reporters set the report classification on every report, and that a default would help. Yi Liu of the product team says 10 SOPS's reports are mostly SECRET with the REL TO ACGU caveat, released to Australia, Canada, the UK and the US. But its reportables are NOFORN. So 10 SOPS's usual classification likely differs from its reportables'. The approach is a default like Epic 29's, built with low-code tools. Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's*, counts which units' reports mostly use another classification. Until then, nobody knows.
- **Complexity 2.** One value in each unit's data, and a default on the same field as Epic 29, *Default my report's classification to its reportable's*. Both are low-code and can be taken down again. Item 142 builds it together with Epic 29's default. It rests on A84.

**Epic 23 — Keep each unit's list of systems as data, not code** · Score 0.75
- **Value 3.** The vision's *mission relevant*, and *adaptable*. Roughly 15 operational units don't publish yet. Once a command needs their status for its mission, keeping units and reportables as data lets them join without an engineer for each. They join through Epic 32, *Get the status of every operational unit presented to or retained by my command*. Mission Delta 3's (MD3's) units come first, so they are its first real test. A unit's reportables also change less than once a quarter, usually as a batch when it moves to a new command's tactical control. Today each change needs an engineer, because what a unit reports is partly in code. Once they are data, a change still goes out in a release. But it needs no engineer, whoever maintains the product, Rise8 included (see the options brief). Addresses A29, *the team taking over uses only low-code tools*, A63, *every data change can be made with the platform's own tools*, and A65, *a unit's page can be generated from its data*.
- **Confidence 50%.** The product owner confirms the Value. Every operational unit that doesn't publish yet must be added, each with its reportables and a page to report from. Epic 32 adds them. A template already generates a unit page, with batch submission, from a list of a unit's reportables. But we don't know what else it needs, or whether its page does everything a built page does (see A65). We won't know until Item 91, *Spike and guide: get my unit's page generated from the template*, a probe, tries it. We also don't know what a missing reportable costs (see Item 62, *What does a reportable missing from the product cost?*). And nobody has yet made every kind of change with Warp Core's data tools alone (see A63).
- **Complexity 2.** Units and reportables move from code into data, which people edit with Warp Core's own data tools. Epics 9 and 10, *Show each reportable only to people cleared for it* and *Record a status change*, then read that data. It is more than configuration. A unit reports from its own unit page, so a unit added as data needs a page generated from its data. A template already generates one from a list of reportables, but the product team doesn't yet know what else it needs (see A65). The form for people outside the product team is Epic 38, *Add my unit's reportables without the product team*, and it could be very hard. Restricted reportables need someone cleared for them (see A30, *the team taking over is cleared for every reportable*). Nobody knows how hard the page is. But the score stays at 2 because Item 91 is a clear stopping point. If the template can't generate a usable page, we stop there, and the units already in the product keep their pages.

**Epic 49 — Read only the reports that still stand, without my command building a filter** · Score 0.75
- **Value 3.** The vision's *up to date and accurate*. Once Epic 11, *Invalidate a report whose status change was wrong*, is released, every command whose product reads the published reports shows an invalidated report as current. This lasts until that command's development team builds a filter. It serves the watch officers at each such command, each time a report is invalidated. The product's data suggests mistakes are common (see Epic 11). Addresses A82, *commands repoint without remapping*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** Our belief. Nobody has asked which subscribers' products read the published reports, or how they pick the reports they show (see Item 129, *Which commands' products would show an invalidated report as current?*). On the TOP SECRET network, NSDC reads only the published reportables (see A55).
- **Complexity 2.** A view of the published reports, with the same fields, built with low-code tools. But it is a new output that subscribers will build on, so it can't be changed or removed once released. It must reach Maven Secret and cross the diode to Warp Core Top Secret (see A55). It depends on Epic 11's invalid field, from Item 103, *Invalidate a report whose status change was wrong*.

**Epic 45 — See a unit's planned maintenance beside its status** · Score 0.60
- **Value 3.** The vision's *mission relevant*. A command with tactical control approves and deconflicts units' planned maintenance. It decides on three things: each unit's reported status, the maintenance coming up and its own special instructions. The published dataset holds only the first. On 14 October 2026 CSpOC's combat development team lead called the schedule the biggest piece missing from it. A component command's operations cell asked for maintenance windows on 30 September 2026. On 3 November 2026 5 SWS Det 1's crew raised systems going into maintenance mode as part of what it reports. It serves the watch officers of every command that approves maintenance, each time a unit plans some. Addresses A75, *a unit will record its planned maintenance once, in the product*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 80%.** Two commands asked for it, and CSpOC described how it keys the schedule in by hand today. But nobody has asked units where their schedule comes from, or whether they would record it once in the product (see A75 and Item 110, *Where does a unit's planned maintenance come from, and would the unit publish it once?*).
- **Complexity 4.** A new kind of record that reporters submit, change and cancel. Every version is published as a new part of the published dataset. Subscribers will build on it, so it can't be taken back. It must also cross the diode to Warp Core Top Secret (see A55). Units already schedule maintenance in their own tools, and CSpOC keeps its copy in another tool. So the epic may mean taking the schedule from those tools rather than from a form. We don't know those tools yet.

**Epic 26 — Get the problems I report fixed after handoff** · Score 0.53
- **Value 2.** The vision's *adaptable*, which comes last, and the product owner expects handoff to be quarters away. It serves every reporter, on every problem, for as long as the product runs after handoff. Without it, Epic 24, *Tell the team that runs the product when something is wrong*, reports problems nobody can fix. Addresses A35, *the product team can learn to fix problems without Rise8*, A36, *every part built with code has an owner after handoff*, A29, *the team taking over uses only low-code tools*, and A64, *the team taking over knows Palantir Foundry*.
- **Confidence 80%.** Leadership is exploring the handoff, and a problem of this kind has already happened. In summer 2026 an update to the shared identity service stopped several units reporting for a day or two. Reporting stopped until Rise8 created the groups and permissions it expected. A team that doesn't write code could not have done that (see A36). Whether the product team can learn to fix the rest without Rise8 is still only our belief (see A35). The product team judges that most triage needs coding experience. The map and the triage guide pay off whoever maintains the product, including Rise8 after months away (see the options brief). So the number holds even though the handoff isn't decided.
- **Complexity 3.** No feature code, and the triage guide starts from the bug reports and incidents that have come in so far. But most triage needs coding experience. So the guide is written for a reader who knows Foundry (see A64), and it passes fixes that need code to the escalation list. Access and escalation need agreement from several owners. The length of the handover period rests on A35.

**Epic 37 — See which part of a system is broken** · Score 0.50
- **Value 3.** The vision's *mission relevant*. It covers reports of SYSCAP reportables. A component command asked for it on 30 September 2026. 4 EWS is a unit joining the product. On 30 October 2026 it told us its equipment usually drives its status. It said that showing which parts are down would cut the questions its crews answer. It said this would also show which parts fail often. The status reason may already name the part. Addresses A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** One reader and one joining unit have asked for it. We don't know whether status reasons already name the part. We also don't know whether other readers need the part as a separate value. Nor do we know whether OPSCAP reportables need it too, since 4 EWS's mission status follows its equipment (see Item 84, *Do the published reports say what is broken and when it will be back?*).
- **Complexity 3.** A list of parts for each SYSCAP reportable, kept only in Secret production because it may be sensitive. An optional report field, chosen from that list. And a new field in the published dataset, which subscribers may build on and which must reach TOP SECRET (see A55).

**Epic 47 — Know what each system is and why it matters** · Score 0.50
- **Value 3.** The vision's *mission relevant*. The published reportables give a system's name, unit and status, but not what it is or why it matters. So a watch officer who sees a system change colour on a map can't judge what the change means. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC asked for a description of each system. He had added descriptions by hand from a list a CSpOC officer sent round, and called them poor. It would serve the watch officers of every command whose view shows the published reportables, on every change. Addresses A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** One developer asked, and he isn't a watch officer. We don't know whether watch officers already know what each system is, or whom they ask (see Item 126, *Do watch officers need to know what each system is, and where do they learn it today?*).
- **Complexity 3.** One field on the published reportables, kept only in Secret production because it may be sensitive. The product team sets it as data, so the epic waits on Epic 23, *Keep each unit's list of systems as data, not code*. The field can't be taken back once subscribers build on it, and it must cross the diode to Warp Core Top Secret (see A55). Each unit must help write its reportables' descriptions.

**Epic 50 — Join my command's data to each published system by its weapon system ID** · Score 0.50
- **Value 2.** The vision's *mission relevant*. MD3's electronic warfare squadrons (EWS) are presented to component field commands. Those commands read the units' status in their own products, from the published dataset, beside their own data. It is held below the cap of 3 because it helps only subscribers that haven't yet matched the published reportables to their own data. CSpOC and NSDC already have. It serves the watch officers of each of those component field commands, on every EWS reportable. Addresses A83, *component field commands key their data on weapon system ID*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** Only the product team's belief. No component field command has said how it would join the published reportables to its own data. None has said whether that data carries a weapon system ID (see A83 and Item 134, *Would component field commands join the published reportables to their data by weapon system ID?*).
- **Complexity 2.** One field on the published reportables, set as data on the EWS. The EWS join the product as data anyway (see Epic 23, *Keep each unit's list of systems as data, not code*). But the field can't be taken back once subscribers build on it, so it waits for Item 134. It must also cross the diode to Warp Core Top Secret (see A55).

**Epic 24 — Tell the team that runs the product when something is wrong** · Score 0.50
- **Value 1.** The vision's *adaptable*, a little, which comes last. The feedback tool already lets reporters reach the product team, and they used it when submitting broke. It already records each problem with its reporter and time. What is left is recording the unit and page, which saves the product team a question. Most of the value is in problems reaching the product team at all. When submitting broke, they waited days to be seen (see A39, *the product team sees in-app notifications in time*). After handoff, which is quarters away, reporters may not know who to reach (see A32, *reporters know how to reach the product team*). It is also how faults in recording a status change reach the product team, because recording is not monitored (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md). Showing the reporter what became of a problem is its own outcome, Epic 39, *Know my problem is being worked on*. Addresses A32, A39 and A40, *the product team needs the unit and page of each problem*.
- **Confidence 50%.** Whether the product team needs the unit and page is only our belief (see A40), and the problem after handoff is unconfirmed. Item 51, *Report a problem with the unit and page it's about*, records them as a probe and counts how often the product team uses them.
- **Complexity 1.** The form is built, and every signed-in reporter can send a problem through it. What is left is two fields within Warp Core's low-code tools.

**Epic 39 — Know my problem is being worked on** · Score 0.50
- **Value 1.** None of the vision directly. It supports reporters, and the product owner has put that behind reach, timing and accuracy. It serves every reporter who reports a problem, while the problem is open. A reporter who can't tell whether anyone is working on their problem may report the part that broke by phone or email. Those reports reach no subscriber. Epic 26, *Get the problems I report fixed after handoff*, also records each fix against the problem's state that this epic adds. Addresses A41, *reporters need to see what became of a problem*.
- **Confidence 50%.** Whether reporters need it is only our belief (see A41), and What's new already lists what was fixed. Item 52, *See what became of each problem I reported*, ships the list as a probe. It counts how often reporters open it, and counts the follow-up questions before and after.
- **Complexity 1.** A state on each problem and a list for its reporter, on the feedback tool that is already built. Both fit within Warp Core's low-code tools, and the list can be taken down again.

**Epic 20 — Get a draft from a system's own status** · Score 0.40
- **Value 4.** The vision's *up to date and accurate*. In the product's data from March to July 2026, nearly all the wait between an incident and its published report came before the reporter recorded the status change (see Item 44, *Why are reports submitted days to months after the incident?*). For a system that reports its own status, the draft would arrive the moment the change happens, whatever holds the reporter up. It would carry any report fields the system's data holds. Some units have a job aid that the product already keeps (see Epic 44, *See the status my job aid gives a reportable*, in spec.md). For them, the change would also draft the status the job aid gives the reportable it feeds. The reporter then only approves it, and keeps the final say. Whether a published report may one day meet the timing standard is for an authority above S9LA, not product work. But this is what would let it arrive in time. It applies only to systems that report their own status. It is worth most if their late changes are ones commands needed sooner (see A53, *the late reports are the ones commands need*). Readers want it too. On 30 September 2026 a component command receiving its first units asked for their reporting to be automated from the start. A former commander called putting OPSCAP and SYSCAP reports together a waste of their time. In a follow-up, the component command's operations cell said a system it believes is working but isn't puts the mission at risk. It also said a report days after the change is not acceptable (see A53). Addresses A12, *no system reports its own status*, A34, *systems can be connected without code*, A47, *a system's own data can fill in report fields*, A50, *the call comes first*, A51, *the time of incident is the real one*, A52, *late recording is local*, and A53.
- **Confidence 50%.** We don't know whether any system reports its own status (see A12). We also don't know where that data is kept or who owns it, what it holds (see A47), or whether it can be connected without code (see A34). So we don't yet know where to start.
- **Complexity 5.** Each system needs an integration, on data and interfaces we haven't seen, whose owners we don't know. The product team must keep each one working after handoff. We can't size it until we know where to start. For some units, the rules that turn systems' statuses into a reportable's status already exist as data (see Epic 44, *See the status my job aid gives a reportable*, in spec.md). So drafting the reportable the job aid feeds adds little, but the integrations are still unknown.

**Epic 19 — Link a status change to the change that caused it** · Score 0.33
- **Value 2.** The vision's *mission relevant*, a little. Only a subscriber who needs to see which reports share an incident, perhaps for later analyses. Subscribers haven't asked for it, and watch officers need each reportable's latest status, not the incident. Addresses A24, *a unit may have any number of reportables*, and A55, *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** We don't know who would use the link, or why (see Item 17, *Does any subscriber need to see which reports share an incident?*), or whether SYSCAP reportables belong to OPSCAP ones (see A24).
- **Complexity 3.** A link between status changes, published with each report, on a model of reportables that changes if A24 is false.

**Epic 48 — See that my command has my report** · Score 0.30
- **Value 3.** The vision's *up to date and accurate*. Commands require a unit to get acknowledgement that its report was received. A call gives it at once, and the product doesn't. So reporters call first and enter the report in the product later. On 3 November 2026 5 SWS Det 1's crew told us a call is faster than the product, and it gets them acknowledgement. If the product showed the command's acknowledgement, the report could reach the published dataset as soon as the command hears of it. It is held below the cap of 4 because it helps only at units whose commands would accept an acknowledgement in their product in place of the call. Addresses A50, *the call comes first*.
- **Confidence 50%.** One unit told us. No command has been asked whether it would accept an acknowledgement in its product instead of the call (see Item 127, *Would a command accept an acknowledgement in its product instead of the call?*).
- **Complexity 5.** Each command's product must write its acknowledgements back to the product. That is a new way in for subscribers' developers, who aren't ours to direct. A command that reads on the TOP SECRET network can't write back across the one-way diode. And a command may have to change how it requires acknowledgement, which isn't ours to change.

**Epic 38 — Add my unit's reportables without the product team** · Score 0.25
- **Value 2.** The vision's *adaptable*, which comes last. It removes the product team as the gate on what units report, so the published dataset can grow without it. But the changes are rare. It helps only if two things happen. First, the product owner names people outside the product team to make them, which is leadership's choice between the options in the options brief. Second, a command agrees to make them, and none has yet. Addresses A62, *a safe form can be built with low-code tools*, and A73, *a command will keep its own units' reportables*.
- **Confidence 50%.** It is only our belief that anyone outside the product team would keep the data (see Item 86, *Who should keep units and their reportables up to date?*). The product team also judges that a form safe enough for them could be very hard (see A62).
- **Complexity 4.** A form with guards on status levels and classification, limited to named people and their units. It must apply Warp Core markings correctly, which the product team expects to be very hard with low-code tools. Its need rests on a decision leadership hasn't made. It waits on Epic 23, *Keep each unit's list of systems as data, not code*, for the data it writes.

**Epic 17 — See how long a draft has been waiting** · Score 0.25
- **Value 1.** None of the vision directly. It helps the reporter time the call to the command with tactical control. That call goes by phone, not through the published dataset, so the dataset gets neither more up to date nor further-reaching. We believe reporters record a status change only after that call (see A50, *the call comes first*). If so, no draft exists while they time it, so it helps nobody. Addresses A50.
- **Confidence 50%.** Problem unconfirmed. The reporting instruction sets a waiting period for some reportables. But reports are submitted long after it ends, so showing the time left in it would help nobody.
- **Complexity 2.** One elapsed time per draft, from the product's clock. But keeping it up to date without a reload may need a custom widget beyond the low-code tools.

**Epic 41 — Report my unit's status on the TOP SECRET network** · Score 0.20
- **Value 2.** The vision's *mission relevant*, but only if some units can't report what they need to on SIPR. That is only our belief (see Item 99, *Which units need to report on the TOP SECRET network, and why?*). It is held below the cap of 3 until Item 99 says how many units it reaches, and whether their commands need them.
- **Confidence 50%.** The product team expects the product will need to run on the TOP SECRET network, but nobody has said which units would report there, or why.
- **Complexity 5.** The whole product, including its unit data, pages and published dataset, runs on a second network. On that network, nothing comes back down the diode. So its reports must stay apart from those that cross the diode from SIPR. It builds on Epic 23, *Keep each unit's list of systems as data, not code*, so a unit there is added as data.

---

## Epic 11 — Invalidate a report whose status change was wrong

**As a** unit reporter, **I want** to invalidate a published report whose reportable, status or time of incident is wrong, **so that** subscribers stop acting on a status that was never true.

**Problem**
A report's reportable, status and time of incident come from its status change. Reporters cannot correct them (see Epic 8, *Correct a report I got wrong*). Recording a new status change alone doesn't remove the wrong one. A report against the wrong reportable leaves that reportable at the wrong status. A report with a time of incident later than the real one stays current, because it has the latest time of incident. A report of the right status at the same time of incident replaces a wrong status as reported status (see Epic 8's cases 8.10, 8.12 and 8.13, *the status change recorded later gives the reported status*). But anyone reading the published reports still sees the wrong report as valid. They see two statuses for the same moment and can't tell which is wrong. Subscribers keep acting on the wrong status, so the reporter has to message them to ignore it. In October 2026 the product's data held about 600 reports that shared their reportable and time of incident with another report. The product team reads these as reporters recording the status again to fix a mistake, so mistakes are common. Nobody has asked reporters yet. The data shows wrong statuses, but nobody knows how often the reportable or time of incident is wrong.

**Output**
- On the unit page, the reporter invalidates a published report and confirms before it takes effect.
- Invalidating saves a last version of the report, marked invalid, in the private dataset. Every earlier version stays there, so the mistake stays on the record. The published dataset leaves out every version of the invalidated report (see Epic 1, *Report once, reach every subscriber*).
- An invalidated report no longer counts toward reported status. The reportable's reported status comes from its remaining valid reports. If none are left, it is FMC.
- The invalidated report's status change also stops counting toward the reportable's working status. This works the same way as dismissing a draft with a revert (see Epic 7, *Hold a status change until it's confirmed*, in spec.md).
- No one can correct or restore an invalidated report.
- The reporter then records the right status change (see Epic 10, *Record a status change*) and submits its report.
- The reporter may instead invalidate a report and submit its replacement in one step. They record the right status change and fill in its report fields, as when reporting in one go (see Epic 28, *Report an incident's status changes together*). The product saves and publishes the invalid version and the new report together, or neither. So subscribers never see the reportable fall back to an earlier status between the two. That earlier status may show a capability as available when it is not.
- The replacement starts with the wrong report's reportable, status, time of incident and report fields filled in. The reporter changes only what was wrong. If they change the status to FMC, the replacement has no ETRO, as with any report at FMC.
- Only a user with unit permission for the unit may invalidate its reports (see Epic 6, *Change only the units I have permission for*).
- Wherever the reporter confirms an invalidation, with or without a replacement, the product says why the reported status will change: "Commands see the status with the latest time of incident among valid reports. Earlier reports are kept as history." This is the same copy that the forms to record a status change and submit a report show (see Epic 10, *Record a status change*, in spec.md), with "among valid reports" added.
- The published dataset gets no new field. So the OPSCAP dashboard on Warp Core Secret and Warp Core Top Secret leaves out every invalidated report, with no change needed. Subscribers' own products also leave them out, with no change needed.

**User outcome**
The reporter takes a wrong status change out of the picture in the product, instead of messaging subscribers to ignore a report.

**Impact**
No subscriber acts on a status reported against the wrong reportable or at the wrong time. The mistake stays on the record.

**Validation signal**

**11.V1 · Outcome reached**
- **Given** The product's data, and subscribers
- **When** After launch, over the sample period, we count the invalidations in the product. We also count reports that a later report for the same reportable and time of incident replaced, where the replaced report was not invalidated. We count the same from the product's data for a period of the same length before launch. We also ask subscribers how many messages told them to ignore a report
- **Then** Reporters invalidate wrong reports in the product. Fewer replaced reports stay valid than before launch, and subscribers get no messages telling them to ignore a report
- **If not** Ask reporters why they still send these messages, and add an epic to the roadmap for it, such as Epic 21, *Say why I invalidated a report*

Epic 11 has no discovery item, because the product's data already shows the problem. About 600 reports share their reportable and time of incident with another report. 11.V1 takes its baseline from reports submitted before launch. Three items deliver Epic 11: Item 103, *Invalidate a report whose status change was wrong*, Item 128, *Invalidate a wrong report and submit its replacement in one step*, and Item 137, *Start a replacement from the wrong report, changing only what was wrong*.

**Test cases**

In test-cases.csv, under Epic 11.

---

## Epic 27 — See the drafts I left waiting

**As a** unit reporter, **I want** the drafts I left waiting shown where I can't miss them, **so that** I submit or dismiss each one soon after I call the command, not days or months later.

**Problem**
The timing standard is met once the reporter has called the command with tactical control. The draft in the product has no deadline of its own (see Epic 7, *Hold a status change until it's confirmed*). The product lists drafts newest first, in a list that can be collapsed. This order helps the reporter find the one just recorded. But each new draft pushes the older ones further down. So a draft left waiting sinks out of sight, and the list keeps growing. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change. But some waited hours or days. The product team looked at 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. At these units, most of a report's time to reach the commands passes between the draft and its submission. That is true even at 18 SDS and 15 SPSS Det 1, whose reports reach the commands fairly quickly in total. A report that waits may be one a command needed sooner (see A53, *the late reports are the ones commands need*). Meanwhile, stakeholders who read the published dataset, such as HQ, see an old status and ask the unit for their own copy. We believe reporters leave old drafts because the drafts are buried, not on purpose. We haven't confirmed this with users. On 3 November 2026, the crew of 5 SWS Det 1, one of the six units, said it doesn't make sense that drafts aren't sent out. So some reporters may leave a draft because they think recording the change sent it.

**Output**
- The unit page shows the unit's stale drafts above its list of drafts, oldest first. The list itself stays newest first.
- While the list is collapsed, it still shows how many stale drafts the unit has.
- The product shows or counts only drafts the user may see (see Epic 9, *Show each reportable only to people cleared for it*).
- A feature flag shows it only to the users in its group. The group starts with the reporters of 11 SWS, 5 SWS Det 1, 4 SOPS, 5 SWS Det 3, 18 SDS and 15 SPSS Det 1. Reporters at other units join only once the validation cases have their counts and the product owner agrees.
- The *Stale draft experiment* tab of the product team's Quiver dashboard shows the product team each unit's reports by week. For each week, it shows how many were submitted and the typical time from recording each status change to first submitting its report. It covers every week in the product's data and marks the week the view went live. It shows the units in the feature flag's group apart from the rest. It compares each side's change in typical time for a period before and a period after the view went live. It says whether the difference is significant and lets the product team download the raw data. Only the product team can open it.
- The *Reporting time by reporter* tab sits beside it, so the product team can ask the reporters of late reports why they waited. The product team picks a period. For that period, it lists each unit that recorded a status change, slowest first. Each unit shows its typical time from the time of incident to first submitting each report. Under each unit, it lists each user who recorded a status change or submitted a report for it in that period. Each user shows how many they recorded or submitted and the date of the last. It shows their email address where Warp Core's directory holds one, and otherwise only their name. Only the product team can open it.

**User outcome**
The reporter submits or dismisses each draft soon after the call, instead of letting old drafts pile up under newer ones.

**Impact**
The published dataset shows each unit's reported status. So stakeholders other than the command with tactical control can rely on it instead of asking the unit.

**Validation signal**

**27.V1 · Outcome reached**
- **Given** The baseline from Item 63, *See my stale drafts above the list*: the reports submitted after their draft became stale, from the product's data before it went live
- **When** After launch, over the sample period, we use the product's data to count the reports submitted after their draft became stale. We ask the reporter of each why it waited
- **Then** Fewer than in the baseline, and none waited because it was buried under newer drafts
- **If not** Ask reporters why stale drafts still wait, and change the epic

**27.V2 · Outcome reached**
- **Given** The baseline from Item 63: the stale drafts on the day it went live, from the product's data
- **When** At the end of the sample period, we count the stale drafts in the product's data
- **Then** Fewer drafts are stale than in the baseline
- **If not** Ask reporters why they leave stale drafts, and change the epic

**27.V3 · A53, *the late reports are the ones commands need***
- **Given** Watch officers at several commands, and the reports submitted after their draft became stale, from the product's data before and after it went live
- **When** Once 27.V1 has its counts, we take each late report to the watch officers of the command with tactical control for it. We ask whether they needed it sooner to plan, task or brief
- **Then** Some were needed sooner. Close A53 as confirmed
- **If not** Close A53 as disproved. Rescore this epic and Epic 20, *Get a draft from a system's own status*, down, because the late reports they remove mattered little

**27.V4 · A74, *quick units gain from the stale-draft view***
- **Given** The baseline from Item 63: the typical time from draft to submission at 18 SDS and 15 SPSS Det 1 in the weeks before it went live, from the *Stale draft experiment* tab (see case 27.11)
- **When** After launch, over the sample period, we read the same times from the tab. We ask those units' reporters whether the view gets in their way
- **Then** Their typical time from draft to submission is no longer than in the baseline, and fewer of their drafts wait until they are stale. Close A74 as confirmed
- **If not** Ask those reporters what slows them, and change the view before it reaches other units' reporters

**27.V5 · Outcome reached**
- **Given** The baseline from Item 63: each group unit's typical time from recording a status change to submitting its report in the weeks before it went live, from the *Stale draft experiment* tab (see case 27.11)
- **When** After launch, over the sample period, we read the same times from the tab, for the units in the feature flag's group and for the units outside it
- **Then** The group units' typical time is shorter than in the baseline. It drops by more than any change at the units outside the group. The tab says the difference is below the significance level the product team sets
- **If not** Ask the group units' reporters what keeps their drafts waiting, and change the epic before the view reaches other units' reporters

Item 63 in backlog.md tests this epic. It is a probe that ships the output and takes the baselines (Problem is real). Item 113, *Get the stale-draft view judged by how soon my reports go in*, builds the *Stale draft experiment* tab that 27.V4 and 27.V5 read. Once Item 63 is live, Item 106, *See my stale drafts above the list, whatever my unit*, measures 27.V1, 27.V2, 27.V4 and 27.V5. If they pass, Item 106 shows the view to every reporter. Item 139, *Get asked why my unit's reports are slow*, builds the *Reporting time by reporter* tab, so the product team can find and ask the reporters that 27.V1 names. 27.V1 counts each late report, not a share on time, because one late report may be the one a command needed (see A53).

**Test cases**

In test-cases.csv, under Epic 27.

---

## Epic 29 — Default my report's classification to its reportable's

**As a** unit reporter, **I want** each report's classification to start at its reportable's, **so that** I don't hide its status change from subscribers by mistake.

**Problem**
A report may be classified lower than its reportable (see Epic 9, *Show each reportable only to people cleared for it*). Then a subscriber allowed to see only the report's classification sees the report text but not the published status change. So they read why something changed, but not which reportable changed or its new status. Today the reporter sets the report's classification from scratch every time. Nobody has named a reason to classify a report lower on purpose. So we believe reporters do it by mistake, but we haven't confirmed this with users.

**Output**
- When a status change drafts a report, the report's classification starts at its reportable's classification.
- The reporter may fill in the report fields once for several reportables (see Epic 28, *Report an incident's status changes together*). If those reportables all share one classification, the report classification starts at it. If they don't, it starts empty, and the reporter sets it as today.
- The reporter may record several status changes and submit their reports in one go. This makes no draft (see Epic 28). Then the report classification starts at the selected reportables' classification if they share one. If they don't, it starts empty.
- The reporter may still change the report's classification, even to one lower than its reportable's. Once they set a classification, it is kept and never reset to the default.
- Each published report keeps its own classification and its status change's classification. So we can count the reports classified lower than their reportable.

**User outcome**
The reporter classifies a report lower than its reportable only when they mean to.

**Impact**
Subscribers get each report with its status change, instead of text about a reportable they cannot identify.

**Validation signal**

**29.V1 · Outcome reached**
- **Given** The baseline from Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's*: the published reports classified lower than their reportable, taken from the product's data before it went live
- **When** After launch, over the sample period, we count the published reports classified lower than their reportable. We ask the reporter of each one whether they meant it
- **Then** Fewer than the baseline, and each one was meant
- **If not** Ask reporters why they changed the default. Ask the product owner whether the draft should warn them, or whether Epic 9 should block it instead

Item 142 tests this in backlog.md. It is a probe. It ships this output together with Epic 51's and takes the baseline (Problem is real). It also checks A77, *a unit's reportables share one classification*. The default for reporting several reportables together relies on A77.

**Test cases**

In test-cases.csv, under Epic 29.

---

## Epic 21 — Say why I invalidated a report

**As a** unit reporter, **I want** to give a reason when I invalidate a report, **so that** subscribers know why without calling me.

**Problem**
An invalidated report shows only that it is invalid (see Epic 11, *Invalidate a report whose status change was wrong*). Subscribers cannot tell why. When the reporter invalidates it on its own, subscribers also cannot tell whether a replacement is coming. When the reporter invalidates it with a replacement, the replacement arrives at the same time. But nothing links the two. So subscribers may not see that the new report stands in for the invalidated one, especially when it is for another reportable. Either way, they may call the unit to ask during the incident. We believe this, but we haven't confirmed it with users (see A25, *invalidating needs no reason*).

**Output**
- Invalidating a report asks for a reason. The reporter cannot confirm the invalidation without one.
- The reason is saved in the invalid version and published with it (see Epic 1, *Report once, reach every subscriber*).

**User outcome**
The reporter explains an invalidation once, in the product, instead of answering calls about it.

**Impact**
Subscribers know at once whether to wait for a replacement report. The reason also stays on the record.

**Validation signal**

**21.V1 · Outcome reached**
- **Given** The baseline from Item 26, *Do subscribers call about invalidated reports?*
- **When** After launch, we count the same things again over the sample period
- **Then** Calls and messages about invalidated reports fall below the baseline
- **If not** Ask subscribers what the reason leaves out, and change the epic

A discovery item in discovery.md tests this epic: Item 26 (Problem is real). A25, *invalidating needs no reason*, and A55, *a field added on SECRET reaches TOP SECRET*, wait until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 21.

---

## Epic 18 — Show me how to fix a wrong status change on a draft

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Problem**
Reporters cannot edit a draft's reportable, status and time of incident (see Epic 7, *Hold a status change until it's confirmed*). A reporter who tries to change one finds it locked. They may not know that the fix is to dismiss the draft and record a new status change. We believe this, but haven't confirmed it with users.

**Output**
- When the reporter tries to change a draft's reportable, status or time of incident, the draft tells them to dismiss it and record a new status change. It offers both actions.
- Before the reporter dismisses the draft, it warns that report fields already filled in won't carry over to the new status change.
- Each time the guidance is shown, the product records it with its unit and time. It also records whether the reporter then dismissed the draft.

**User outcome**
The reporter fixes a wrong status change on a draft themselves, first time, instead of asking someone how.

**Impact**
Wrong status changes are fixed before they are submitted, so fewer mistakes reach subscribers.

**Validation signal**

**18.V1 · Outcome reached**
- **Given** The baseline from Item 73, *Be told how to fix a locked draft field*: the product team's requests for help with a locked field before it went live
- **When** After launch, over the sample period, we count two things: the times the guidance was followed by a dismissal, and the requests for help with a locked field
- **Then** Reporters dismiss and re-record after the guidance, and requests for help fall below the baseline
- **If not** Ask reporters what was unclear, and change the guidance

Tested in backlog.md by Item 73, a probe that ships the output and takes the baseline (Problem is real).

**Test cases**

In test-cases.csv, under Epic 18.

---

## Epic 32 — Get the status of every operational unit presented to or retained by my command

**As a** watch officer at a command that CFC's operational units are presented to or retained by, **I want** every one of those units to publish its status through the product, and its published reports to reach the platform where my command builds its products, **so that** I read their status, and why each reportable is down, in my command's products instead of relying on second-hand reporting.

**Problem**
About 20 of CFC's roughly 35 operational units publish their status through the product. On 6 October 2026, the product owner told us the product must reach every operational unit that is presented to a command or retained by one. Until a unit publishes, the commands it is presented to or retained by get its status second-hand. They get it from CSpOC, other commands' reporting, other people and other commands' pages. That status may be out of date or disagree with what the unit reported. Also, every command that needs a unit's status asks the unit for it. Late or wrong status is worse than none, because commands decide on it. Mission Delta 3's (MD3's) units are CFC's electronic warfare units. They are being presented to component commands and are the first to join. Today the product team adds each unit in the product's code. That won't keep pace with about 15 units joining (see A68, *the remaining units can be added within quarters*). Joining also takes several meetings. In a first meeting, the product team asks a unit what it reports. Afterwards, the unit tells the product team what it didn't have to hand. The product team then builds the unit's page, and a second meeting reviews it (see A70, *one demonstration settles what a unit reports*). A joining unit may also need to report something the product doesn't offer yet (see A69, *a new unit can report with what the product does today*). Which units, and which of their statuses, each command needs is still being gathered.

4 EWS, the first of MD3's units the product team met, told us three things on 30 October 2026. First, each component command sets the report fields it requires in its special instructions (SPINS), so the fields differ from command to command (see A69). 4 EWS's crews deploy to different areas, under different component commands (see A81, *each unit has one command with tactical control*). Second, today a crew discusses a change with an analyst at the command, by phone or chat. The analyst decides whether the change goes up to the general now, later or not at all. That friction is deliberate, so leadership doesn't read a change without its context (see A80, *publishing doesn't bypass a command's escalation*). Third, its crews will keep posting changes on Chat Surfer, a chat tool, until their commands read the published dataset. So at first, reporting through the product is an extra step for crews who are already short of time (see A58, *presented units report once their component command can read them*).

The component commands build their products on Maven, the joint force's instance of the platform. The combatant commands build theirs there too. Maven has one instance on SIPR, Maven Secret, and one on the TOP SECRET network, Maven Top Secret. The component commands' products show that a unit's reportable is down, but not why. SPACEFOR-NORTH, one of the component commands, told us this on 30 September 2026. It said it would rather read the status from the source. Its staff pull unit status from many places, including chat, three times a week to brief their commander. A new operations cell with a small staff updates its status page on Maven by hand from each status email. Each command with tactical control sets its own status levels. So a reader who sees only a status level, or the colour their own products give it, may also not know what it means (see A60, *readers know what each status level means*). The published reports already hold why a reportable is at its status, what that means for the mission, what the unit is doing about it, and the ETRO. They also hold every earlier version. The whole published dataset, both its published reportables and its published reports, already reaches Maven Secret with no work from developers. By the latest reports of that sync, it takes about 5 seconds. Some of MD3's component commands may also read unit status on Maven Top Secret (see A71, *MD3's component commands read on Maven Top Secret*). Nobody has checked whether the published dataset reaches it. Where SPACEFOR-NORTH learns today why a unit is down is being gathered (see Item 83, *Where does the component command learn why a unit is down?*). MD3's units also want to know their component command can read what it needs before they report through the product (see A58, *presented units report once their component command can read them*).

**Output**
- Before its first meeting, each operational unit that doesn't publish yet sends the product team its job aids and reporting requirements. From them, the unit tells the product team its reportables and who its reporters are. For each reportable, it gives the classification and dissemination control, status levels and place in the unit's list. In that meeting, the unit sees its own page on the copy of the product on NIPR. If a unit sends nothing beforehand, the first meeting becomes a working session instead. During it, the product team gathers what the page needs and builds the page on the NIPR copy. Example status changes and reports are recorded and submitted on it. Reporters who have a Warp Core account try it, and the product team fixes what is wrong there and then. NIPR lacks Warp Core Secret's markings. So the dissemination control is recorded there but can't be fully enforced, and a placeholder stands in for anything classified, such as the real status levels.
- The product team then adds each unit to the product with what its demonstration settled. First it adds one unit, and that unit's reporters try it out. Then it adds the rest in two phases, in the order the commands need them. First come the units presented to a component field command: MD3's 4, 5, 16 and 76 EWS, 23 EWS once it is confirmed that it reports directly too, and Delta 7's 77 SURS. Then come the cyber and ISR squadrons, which are retained for internal operations rather than presented to a command. The product team adds each unit as data (see Epic 23, *Keep each unit's list of systems as data, not code*), using Warp Core's own data tools, with no code change. So Epic 23 is tried on the joining units before the units already in the product move into data. Each unit still reaches reporters through a release.
- The same data records the command with tactical control of the unit. The activity dashboard needs this to roll the unit's activity up to the command (see Epic 31, *Keep reports reaching my command's network*, in spec.md).
- The unit's reporters report from its unit page. Epic 23 generates the page from the unit's data if it can (see A65, *a unit's page can be generated from its data*). If it can't, the product team builds the page the way it builds every unit's page today, so the units don't wait on it. Reporters get unit permission from the shared identity service, as every reporter does (see Epic 6, *Change only the units I have permission for*, in spec.md).
- Once a unit publishes, its status shows on the OPSCAP dashboard on Warp Core Secret and on Warp Core Top Secret, beside the units already there. This serves readers who need only CFC's units' status. The dashboard isn't installed on Maven, because each instance would need its own install. Every change would also have to be made by hand in each (see *What subscribers build* in spec.md, and A72, *readers who need only CFC's status read it on the OPSCAP dashboard*).
- A unit that stops reporting through the product is retired. It is no longer offered for new status changes, and its reports stay in its history and in the published dataset.
- Every published report reaches Maven Secret and Maven Top Secret, beside the published reportables. Every version arrives with its report fields, and the latest version is marked. The fields are the same as in Warp Core Secret: none is added, renamed or removed. The reports already reach Maven Secret with no work from developers. So the product team checks whether they reach Maven Top Secret, and connects them only if they don't.
- Each report reaches Maven, on either network, with its own classification and its status change's classification. Maven shows a reportable, its status changes and each report only to users allowed to see them, as on Warp Core Secret (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- Each command builds its own way, in its own products, to go from a reportable's status to its report and earlier versions (see *What subscribers build* in spec.md, and A59, *a component command builds its own view of the reports*).

**User outcome**
The watch officer reads the status of every operational unit presented to or retained by their command. They read it in their command's products, or on the OPSCAP dashboard if CFC's status is all they need. The unit's own report tells them why a reportable is down and when it will be back. They no longer rely on second-hand reporting and other commands' pages.

**Impact**
Every command plans and tasks on each operational unit's own account of its status. Every other subscriber reads that same account. Each unit reports once instead of to every command that asks. Because units are added as data, the published dataset can keep growing the same way, even where a unit's page must still be built.

**Validation signal**

**32.V1 · Outcome reached**
- **Given** The baseline from Item 56, *Which operational units, and which of their statuses, does each command need?*
- **When** After each unit launches, over the sample period, we check the published dataset to see which units named by the commands publish. We ask the same watch officers how they get those units' status
- **Then** Every named unit publishes, and the watch officers get its status from their products instead of second-hand
- **If not** Ask the watch officers and the units what still stops them, and change the epic

**32.V2 · A42**
- **Given** Units added after launch, and the members of the product team who added them
- **When** After each unit is added, we ask whoever added it whether they needed Rise8. We ask the unit's reporters whether they needed Rise8 to submit their first report
- **Then** Neither did. Close A42 as confirmed
- **If not** Close A42 as disproved, and add to the epic what they needed from Rise8, such as a guide for a new unit's reporters

**32.V3 · Outcome reached**
- **Given** The baseline from Item 83: where SPACEFOR-NORTH's products got unit status and its reasons before launch, from the pages its staff shared
- **When** After launch, over the sample period, we ask its watch officers where they learned why each MD3 unit's reportable was down. We check its products' sources again
- **Then** They learned it from the published reports, not from second-hand reporting or other commands' pages
- **If not** Ask them what the published reports leave out, and add an epic to the roadmap for it, or rescore Epic 37, *See which part of a system is broken*

**32.V4 · A58**
- **Given** The units added, named by the product owner, and their reports in the published dataset
- **When** Over the sample period after each unit launches, we count its reports in the published dataset. We ask its reporters whether they sent its status any other way
- **Then** Each unit reports its status through the product. Close A58 as confirmed
- **If not** Close A58 as disproved, ask the units what else their commands need before they switch, and rescore the epic

**32.V5 · Outcome reached**
- **Given** The baseline from Item 56, from the commands' watch officers: how up to date and accurate each command's status of each named unit was before the unit published, and whether it was enough to decide on
- **When** Over the sample period after each unit launches, we ask the same watch officers the same questions about its published status
- **Then** They find its published status at least as up to date and accurate as before, and enough to decide on
- **If not** Ask them what is late, wrong or missing, and add an epic to the roadmap for it, or rescore the one that covers it, such as Epic 20, *Get a draft from a system's own status*

Discovery items in discovery.md test this epic: Item 56 (Problem is real, A71, A72, A80, A81), Item 83 (Problem is real, A59, A60) and Item 97, *How do reporters feel about reporting through the product?* (A67, *reporters keep using the product they report through*). Two probes test the rest: Item 98, *See a demo of my unit's page and settle it in our first meeting* (A70, A68, A69), and Item 96, *Report my unit's real status through the product* (A69). A probe tests A65 for Epic 23: Item 91, *Spike and guide: get my unit's page generated from the template*.

**Test cases**

In test-cases.csv, under Epic 32.

---

## Epic 46 — See where each system is, by the name my command gives it

**As a** watch officer at a command such as CSpOC, **I want** each published reportable to give its site or platform name and where it is on the ground, **so that** I see its status at its place on my command's own map.

**Problem**
CSpOC thinks of its forces by site and platform. Units give their site's name when they call CSpOC. But the product and the published dataset are arranged by unit. So a watch officer turns a unit and its reportable into a site in their head. CSpOC's developer built mappings by hand to join the published reportables with CSpOC's other sources. The mappings cover site names and status levels. One site has several entries across the sources CSpOC reads. The published reportables also don't say where a site is. So CSpOC can't put published status on its map. Another system CSpOC uses shows its sensors' coverage on a globe, coloured by status. That is how a watch officer sees a gap at a glance. On 14 October 2026, CSpOC's developer asked for each site's location in the published data. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC told us the same. He also supported the common operating picture of SPACECOM's J3, which reads the published dataset. He renamed at least 70% of the published reportables by hand, in his view's code, to names CSpOC's users know. He needed the full name in some places and a short one in others. A CSpOC officer had sent round a list of site names. He turned each one into a point on a map by hand. He called it "pretty painful" and "not first class". We don't know whether publishing the site and location is the product's job, or whether Maven already holds them as shared records (see Item 111, *Which site is each system, and is it the product's to publish where it is?*, in discovery.md).

**Output**
- A reportable may carry the name of its site or platform, as commands name it, in full and in short. A reportable on the ground may also carry its latitude and longitude. The product team keeps these in the product's configuration in Secret production, with the reportable's status levels, because they may be sensitive. They have the reportable's classification.
- They are published as new fields of the published reportables (see A55, *a field added on SECRET reaches TOP SECRET*). If a reportable has none, its fields are empty.
- A user sees them only if they are allowed to see the reportable's classification (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- A satellite's location comes from other sources, not from the unit, so it isn't published. A subscriber joins it to the reportable by the site or platform name.
- The product team sets them as data, with Warp Core's own tools (see Epic 23, *Keep each unit's list of systems as data, not code*).

**User outcome**
The watch officer sees each reportable's reported status at its place on their command's own map, beside their other sources. They no longer match units to sites in their head.

**Impact**
Commands see a gap in coverage as a place on the map, so they judge its mission impact sooner.

**Validation signal**

**46.V1 · Outcome reached**
- **Given** The baseline from Item 111, taken before launch. It counts how many published reportables CSpOC's and SPACECOM J3's views match by hand to a site, a name and a place
- **When** After launch, over the sample period, we ask how they name and place published status on their map. We ask the developers of OPS 360 and of SPACECOM J3's common operating picture, and CSpOC's watch officers
- **Then** They place it from the published fields, with no mapping of their own for the reportables that have them
- **If not** Ask them what stops them. If they keep their own mapping, ask the product owner whether the epic should stay

Tested by a discovery item in discovery.md: Item 111 (Problem is real). A55 waits until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 46.

---

## Epic 51 — Start my report's classification at the one my unit uses most

**As a** unit reporter at a unit that reports often, **I want** each report's classification to start at the one my unit's reports use most, **so that** I don't set the same classification and dissemination control on every report.

**Problem**
The reporter sets each report's classification, with its dissemination control, as one of the report fields. Today it starts empty. Epic 29, *Default my report's classification to its reportable's*, starts it at the reportable's classification. But a unit's reports may mostly use another classification, such as one released to allies when its reportables are not. Then the reporter still changes it on nearly every report. Yi Liu of the product team says most of 10 SOPS's reports are SECRET with the REL TO ACGU caveat. That caveat releases them to Australia, Canada, the UK and the US. The unit's reportables are NOFORN. Capt Lancaster of 10 SOPS told us their reporters set it every time they submit a report, and asked for a default. Some units submit hundreds of reports a month, so the time adds up. We don't yet know which units' reports mostly use a classification other than their reportables'.

**Output**
- A unit may have a report classification default. The unit's data stores it with the date it was set. Only the product team sets or removes it. The team sets it to the classification, with its dissemination control, that the unit's published reports used most over the sample period. It never sets one higher than the unit's reportables' classification, because every reporter of the unit may see that.
- When a status change at a unit with a default drafts a report, the report classification starts at the unit's default, not the reportable's. At a unit with no default, it starts at the reportable's, as Epic 29 says.
- The reporter may fill in the report fields once for several of the unit's drafts (see Epic 28, *Report an incident's status changes together*). Then the report classification starts at the unit's default.
- The reporter may record several of the unit's status changes and submit their reports in one go, which makes no draft. Then the report classification starts at the unit's default.
- The reporter may still change the report classification. Once they set one, it is kept and never reset to the default. Each published report keeps its own classification and its status change's. So we can count the reports whose classification differs from their unit's default.
- If the unit's default can't be loaded, the report classification starts empty and the draft says so. It never starts at any other classification.
- When the product team removes a unit's default, new drafts start at their reportable's classification again. Submitted reports keep the classification they were given.

**User outcome**
At a unit with a default, the reporter changes the report classification only when a report needs a different one from the unit's usual.

**Impact**
Reporters at the units that report most spend less time on each report. So reporting through the product costs them less than the channels it replaces, and they keep choosing it.

**Validation signal**

**51.V1 · Outcome reached**
- **Given** The baseline from Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's*. It is the share of 10 SOPS's published reports classified differently from their reportable, taken from the product's data before the default went live
- **When** After launch, over the sample period, we count the share of 10 SOPS's published reports classified differently from the unit's default. We ask Capt Lancaster and 10 SOPS's reporters whether they still set the classification on most reports
- **Then** The share is lower than the baseline, and the reporters say they no longer set it on most reports
- **If not** Remove 10 SOPS's default. Ask its reporters which classification their reports need and why. If no unit that reports often gains, delete Epic 51

Item 142 tests this in backlog.md. It is a probe that ships the default for 10 SOPS and takes the baseline (Problem is real). It also checks A84, *a unit's usual release is safe as a default*.

**Test cases**

In test-cases.csv, under Epic 51.

---

## Epic 23 — Keep each unit's list of systems as data, not code

**As a** unit reporter, **I want** a new reportable for my unit, or a change to the status levels a reportable allows, to reach the product without waiting on an engineer, **so that** I report it through the product instead of by phone or email.

**Problem**
A unit's reportables change over time: it takes on a new system, retires one, or the command with tactical control of the unit changes the status levels a reportable allows. The product team has made every such change so far, so it knows they come less than once a quarter, usually as a batch when a unit moves to a new command's tactical control, because each command has its own levels. Each has taken it a few days to reach the product, because what a unit reports is set partly in the product's code, so every change needs an engineer and a release. Kept as data, a change still needs a release, but no engineer. A unit also reports from its own unit page, so a unit added only as data would have nowhere to report from until a page is built for it (see A65, *a unit's page can be generated from its data*). Until it is made, the reporter cannot report the new reportable through the product and reports it the old way, and subscribers reading the published dataset don't find it there. Whoever maintains the product, a change that needs code waits longest, and if the product is handed to a team that doesn't write code (see A29, *the team taking over uses only low-code tools*), it could wait until an engineer is found. A restricted reportable also needs someone cleared for its classification to add it (see A30, *the team taking over is cleared for every reportable*). The changes are rare, but we haven't confirmed with the product owner or users which of them must reach the product, or what a missing reportable costs in the meantime.

**Output**
- Units, their reportables, and each reportable's status levels, classification and place in its unit's list are kept as data, not in code. This data is kept in Warp Core Secret and in the copy of the product on NIPR. Each reportable is OPSCAP or SYSCAP, and has a type. An OPSCAP reportable is a Mission or a Function. A SYSCAP reportable is a System or a Subsystem. When the unit doesn't say which, it is a Function or a System (see *Reportable type* in spec.md's glossary). The real status levels are classified and are entered only in Secret production.
- The unit page lists a unit's OPSCAP reportables in its top half and its SYSCAP reportables in its bottom half. Each half follows the order its data gives. So a unit's order is changed like the rest of its data. The order is not published.
- The product team adds, changes and retires these with Warp Core's own data tools, with no code change. Each change still reaches reporters through a release. Only members of the product team hold edit rights on the data. No command has agreed to use the tools or the guide yet. So the product team uses them itself before anyone at a command does. Epic 38, *Add my unit's reportables without the product team*, covers a form that lets people outside the product team, named by the product owner, make the same changes. Epic 41, *Report my unit's status on the TOP SECRET network*, covers running the product on the TOP SECRET network.
- The data refuses a reportable without status levels, a classification, or whether it is OPSCAP or SYSCAP.
- A unit added as data gets a unit page generated from its data. So its reporters can report from the release that adds it, without anyone building a page for it. This is tried on joining units first. Once joining units are shown to report from generated pages, the units already in the product move into the data and onto generated pages. They move one at a time, fewest reportables first, because a unit with many reportables can be much harder to move. After the move, each unit's page lists what it listed before, and its drafts and reports are unchanged. A unit whose page is too hard to move keeps its built page, which reads its reportables from the data.
- A retired reportable is no longer offered for new status changes. Its reports stay in the history and the published dataset.
- Changing a reportable's classification, with its dissemination control, also changes the classification of each of its earlier status changes. Each report keeps the classification its reporter gave it.
- A guide, written with Warp Core's own tools, says how to add a unit and generate its page. It also says how to make each kind of change to the unit's data. So another member of the product team, or a team taking over, makes each change from the guide alone. The guide changes whenever the way a change is made changes.

**User outcome**
The reporter reports a new reportable through the product from the release that adds it, instead of reporting it the old way until an engineer changes the code.

**Impact**
The product keeps matching the units it serves, whoever maintains it, so the published dataset stays the one place subscribers find unit status.

**Validation signal**

**23.V1 · Outcome reached**
- **Given** The baseline from Item 62, *What does a reportable missing from the product cost?*, and the reportables added as data
- **When** After launch, over the sample period, we ask reporters whether they reported any reportable outside the product because the product did not have it yet
- **Then** Fewer were reported outside the product than in the baseline, and none of the changes the product owner says must reach the product were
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

Tested by a discovery item in discovery.md: Item 62 (Problem is real). A65 is tested by a probe, Item 91, *Spike and guide: get my unit's page generated from the template*. A30, *the team taking over is cleared for every reportable*, is answered for Epic 26, *Get the problems I report fixed after handoff*, by Item 41, *Is the team taking over cleared for every reportable?*

**Test cases**

In test-cases.csv, under Epic 23.

---

## Epic 49 — Read only the reports that still stand, without my command building a filter

**As a** watch officer, **I want** my command's product to show only the reports that still stand, **so that** I never read an invalidated report as current.

**Problem**
Epic 11, *Invalidate a report whose status change was wrong*, keeps every version of an invalidated report in the published reports. It marks the last version invalid. A command's product that reads the published reports shows each report at its latest version. So it shows an invalidated report as if it still stood, beside the report that replaced it, unless its development team adds a filter on the new field. Each subscriber's team has to build that filter alone, on its own schedule. Until it does, its watch officers see a wrong report and can't tell it is wrong. We believe this, but we haven't asked which subscribers' products read the published reports, or how (see Item 129, *Which commands' products would show an invalidated report as current?*).

**Output**
- A new published output, the current reports. It holds each report's latest version, but only if that version is not invalid. A draft, a dismissed draft and an invalidated report are never in it.
- It has the same fields as the published reports. So a product that reads the published reports can read the current reports instead, without remapping (see A82, *commands repoint without remapping*). The engineers choose whether it is its own dataset or another schema.
- Each row keeps its report's classification, so only people allowed to see a report see it there (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- It changes in the same step as the published reports, as the published reportables do.
- It reaches Maven Secret and crosses the diode to Warp Core Top Secret, as the published reports do (see A55, *a field added on SECRET reaches TOP SECRET*).
- The published reports don't change. Every version stays there, mistakes included, so a command that wants the full record keeps reading them. Each command chooses which one it reads.
- Before release, the product team tells each subscriber's development team about it, along with Epic 11's notice about the invalid field. The product owner names the subscribers.
- Built with Warp Core's low-code tools.

**User outcome**
Once their command's product reads the current reports, the watch officer stops reading invalidated reports as current. They no longer have to work out which of two reports for the same moment stands.

**Impact**
No command acts on a report its unit has invalidated, and no subscriber's development team has to build its own filter to prevent it.

**Validation signal**

**49.V1 · Outcome reached**
- **Given** The baseline from Item 129, the platform owners' record of which products read the current reports, and the development teams of the subscribers the product owner names
- **When** After launch, over the sample period, we count the subscribers' products that read the current reports. For each report invalidated in the period, we ask each team whether its product showed it as current
- **Then** Every product that the baseline found showing invalidated reports as current now reads the current reports, or filters on the invalid field itself. No product showed an invalidated report as current
- **If not** Ask each team that hasn't moved why. If teams would rather filter themselves, ask the product owner whether Epic 49 should stay

**49.V2 · A82**
- **Given** The development teams of the subscribers that point their product at the current reports
- **When** After launch, as each team repoints, we ask what it had to change
- **Then** No team remapped a field. Each changed only which output its product reads
- **If not** Close A82 as false. Add what the teams remapped to the notice for the next subscribers, and rescore Epic 49

Item 129, *Which commands' products would show an invalidated report as current?*, tests whether the problem is real and takes 49.V1's baseline. Item 130, *Read only the reports that still stand from one published output*, delivers Epic 49. It also checks that the new output crosses to Warp Core Top Secret, as A55 does for a new field.

**Test cases**

In test-cases.csv, under Epic 49.

---

## Epic 45 — See a unit's planned maintenance beside its status

**As a** watch officer at a command such as CSpOC, **I want** each unit's planned maintenance windows in the published dataset, beside its reported status, **so that** I approve and deconflict maintenance from the unit's own record instead of a schedule my command keys in by hand.

**Problem**
A command with tactical control approves and deconflicts its units' planned maintenance. It bases each decision on the unit's reported status, its upcoming maintenance and the command's own special instructions. These instructions say which sites may be down at the same time. The published dataset holds only reported status. At CSpOC, planned maintenance is kept only in BLUESTAT. CSpOC's operators key it in by hand from the units' calls. So OPS 360, CSpOC's own view, joins the published status with BLUESTAT's schedule. Its developer has to decide which one to show when they differ. When its sources disagree, the watch officer calls the unit to learn which is true. CSpOC's combat development team lead told us this on 14 October 2026. A component command's operations cell asked for maintenance windows on 30 September 2026. We don't know where units' planned maintenance comes from today. We also don't know whether units would record it once in the product (see Item 110, *Where does a unit's planned maintenance come from, and would the unit publish it once?*, in discovery.md).

**Output**
- A reporter with unit permission records a planned maintenance window for one of the unit's reportables, and submits it. Submitting publishes it to the published dataset, beside the published reports and reportables (see A55, *a field added on SECRET reaches TOP SECRET*).
- The reporter may change or cancel a window that hasn't ended. Each change is published as a new version. A cancelled window stays on record, marked cancelled, and every version is kept.
- A window doesn't change the reportable's reported status. When the maintenance starts, the reporter records the status change as they do today.
- A window has its reportable's classification. A user sees it only if they are allowed to see that classification (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- It is built with Warp Core's low-code tools.

**User outcome**
The watch officer reads a unit's planned maintenance from the published dataset in their own products, beside its reported status, instead of from a schedule their command keys in by hand.

**Impact**
Commands deconflict maintenance on the schedule the unit itself keeps. So their decisions rest on first-hand data, and their operators stop keying it in.

**Validation signal**

**45.V1 · Outcome reached**
- **Given** The baseline from Item 110, taken before launch: how planned maintenance reaches CSpOC and the other commands that approve it, and how often their operators key it in by hand
- **When** After launch, over the sample period, we count the windows each unit publishes. We also ask CSpOC's watch officers and OPS 360's developer where they read upcoming maintenance
- **Then** They read it from the published dataset for the units that publish it, and key in less of it by hand than in the baseline
- **If not** Ask them what stops them. If units don't record their windows, close A75, *a unit will record its planned maintenance once, in the product*, as disproved, and ask the product owner whether the epic should stay

Tested by a discovery item in discovery.md: Item 110 (Problem is real, A75). A55 waits until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 45.

---

## Epic 26 — Get the problems I report fixed after handoff

**As a** unit reporter, **I want** the team that runs the product after handoff to fix the problems I report, **so that** I keep reporting status through the product instead of going back to phone and email.

**Problem**
Leadership is exploring handing the product to another team. If it does, a problem a reporter reports (see Epic 24, *Tell the team that runs the product when something is wrong*) reaches a product team that did not build the product and does not write code (see A29, *the team taking over uses only low-code tools*). That team may not know what the product is made of, how to find a problem's cause, what they must never change, or who fixes what they can't. If so, the problem stays open. The reporter works around it by phone and email, and stops trusting the product. Some parts of the product may have nobody to fix them once Rise8 leaves (see A36, *every part built with code has an owner after handoff*). We believe this, but haven't confirmed it (see A35, *the product team can learn to fix problems without Rise8*).

**Output**
- A map of the product, kept in Warp Core Secret next to it. For everything a reporter sees on a unit page, it shows the Warp Core resource behind it and what that resource does.
- A directory of the product's apps, kept as a Notepad page in Warp Core on NIPR. It lists each app the product team builds, such as the OPSCAP / SYSCAP INPUT TOOL and the OPSCAP dashboard. For each app, it says who uses it and the job they do with it. It also links to every copy of the app, on each network it runs on and in each environment there, such as Dev, Staging and Prod. For each copy, it notes what a maintainer needs to use it, such as the FS environment it checks permissions against. The directory is kept up to date as apps and copies are added, moved or retired.
- A triage guide, linked from every problem notification (see Epic 24). It covers each kind of problem reported so far in bug reports and incidents. It also covers each new kind that reporters send later. For each kind, it gives the likely cause, where to look and the fix. It is written for a reader who knows Palantir Foundry, the platform Warp Core runs on (see A64, *the team taking over knows Palantir Foundry*). Most triage needs coding experience. So where a fix needs code, the guide says so and names who to pass it to. It also lists what must never be changed. That means a submitted version and a field of the published dataset (see *Published dataset* in the spec.md glossary). It also means a reportable's classification, unless there is an order to change it (see Epic 33, *See 2 NWS's status now it is released to allies*, in spec.md).
- An escalation list that names who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, and whoever owns each part built with code.
- The product team's access, in place before handoff: edit rights on the product, markings for every reportable's classification (see A30, *the team taking over is cleared for every reportable*), and the problem and failed-submission notifications (see Epic 30, *Get a failed submission fixed without reporting it*, in spec.md).
- A handover period in which Rise8 and the product team fix reported problems together. It lasts until the product team fixes each kind of problem on its own. Each fix is recorded on its problem, with when it was fixed and whether the product team could have made it alone. If a fix is undone, its problem shows as open again.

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
- **Given** Before handoff: when each problem was reported and fixed (see Epic 24 and case 26.4), and how many reports reporters sent by phone or email because the product went wrong
- **When** After handoff, over the sample period, we measure both again
- **Then** The time from reported to fixed stays within the target the product team sets, and reports by phone or email do not rise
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

Tested by discovery items in discovery.md: Item 43, *Does every part built with code have an owner after handoff?* (A36), Item 41, *Is the team taking over cleared for every reportable?* (A30), Item 88, *Does the team taking over know Palantir Foundry?* (A64).

**Test cases**

In test-cases.csv, under Epic 26.

---

## Epic 37 — See which part of a system is broken

**As a** watch officer, **I want** each report of a SYSCAP reportable to say which of its parts is broken, as a value my command's products can show and count, **so that** I know what is broken without asking the unit.

**Problem**
A SYSCAP reportable's status says the whole system is degraded. The status reason names the broken part only if the reporter types it, in their own words. So a command's products cannot show the broken part beside the status, or count how often the same part fails. Instead, the watch officer asks the unit or CSpOC. A component command asked on 30 September 2026 to see which part is broken. 4 EWS, a unit joining the product, told us on 30 October 2026 that its equipment usually drives its status. A unit can even drop a level with everything working, because a part broke and it has no spare. 4 EWS said that showing which parts are down, and where the spares are, would cut the questions its crews answer. We don't know whether status reasons already name the part. We also don't know whether other readers need it as its own value (see Item 84, *Do the published reports say what is broken and when it will be back?*, in discovery.md).

**Output**
- A SYSCAP reportable may have a list of its parts. The list is kept in the product's configuration in Secret production, with the reportable's status levels. The list has the reportable's classification, because which part of a system is broken can be sensitive.
- A SYSCAP reportable's draft offers an optional report field for the broken parts. The reporter can choose them only from the reportable's list. OPSCAP reportables don't offer this field.
- The reporter fills in, submits and corrects this field like any other report field (see Epic 1, *Report once, reach every subscriber*, and Epic 8, *Correct a report I got wrong*, in spec.md). It is published with each version as a new field of the published reports (see A55, *a field added on SECRET reaches TOP SECRET*).
- A user sees a reportable's parts only if they are allowed to see its classification (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).

**User outcome**
The watch officer reads which part of a system is broken in their command's products, instead of asking the unit or CSpOC.

**Impact**
Commands use what the unit reported to judge how long a system will be down and whether the same fault recurs.

**Validation signal**

**37.V1 · Outcome reached**
- **Given** The baseline from Item 84, taken before launch. It has two parts: the share of published status reasons for SYSCAP reportables below FMC that name a part, and how often watch officers asked a unit or CSpOC which part was broken
- **When** After launch, over the sample period, we count the reports of SYSCAP reportables below FMC that have broken parts filled in. We also ask the same watch officers again
- **Then** More reports name the broken part than in the baseline, and watch officers ask less often
- **If not** Ask reporters why they leave it empty, and ask the product owner whether it should be required

Tested by a discovery item in discovery.md: Item 84 (Problem is real). A55 waits until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 37.

---

## Epic 47 — Know what each system is and why it matters

**As a** watch officer at a command such as CSpOC, **I want** each published reportable to say what it is and why it matters, **so that** I can judge what a change in its status means for the mission.

**Problem**
The published reportables give each system's name, its unit and its reported status. They say nothing about what the system is or what it supports. So when a system on a command's map changes colour, the people reading it can't tell what it is or why the change matters. The developers who build commands' views on the published dataset aren't domain experts either. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC told us he added descriptions by hand. He also supported the common operating picture of SPACECOM's J3, which reads the published dataset. He took the descriptions from a list that a CSpOC officer had sent round. He said the list "wasn't great" and is little used. He asked for each system to come with what it is: "What does it represent? Who cares about it? What's attached to it?" We believe watch officers need this to judge a change's mission impact. We haven't confirmed this with watch officers.

**Output**
- A reportable may carry a short description, written with its unit: what it is and the mission it supports. The description may be sensitive, so the product team keeps it in the product's configuration in Secret production, with the reportable's status levels. It has the reportable's classification.
- It is published as a new field of the published reportables (see A55, *a field added on SECRET reaches TOP SECRET*). If a reportable has no description, the field is empty.
- A user sees it only if they are allowed to see the reportable's classification (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- The product team sets it as data, with Warp Core's own tools (see Epic 23, *Keep each unit's list of systems as data, not code*). Letting units write it themselves is part of Epic 38, *Add my unit's reportables without the product team*.

**User outcome**
The watch officer reads what a system is and why it matters beside its status. They no longer ask someone what it is, or rely on a description their developer added by hand.

**Impact**
Commands judge a change's mission impact sooner. Every command's view describes a system the same way, in its unit's words.

**Validation signal**

**47.V1 · Outcome reached**
- **Given** The baseline from Item 126, taken before launch: which published reportables CSpOC's and SPACECOM J3's views describe by hand, and how often their watch officers ask what a system is
- **When** After launch, over the sample period, we ask those views' developers where their descriptions come from. We ask their watch officers how often they still ask
- **Then** The views show the published description and add none of their own for the reportables that have one. Watch officers ask less often than the baseline
- **If not** Ask them what the published description lacks. If they keep their own, ask the product owner whether the epic should stay

Tested by a discovery item in discovery.md: Item 126 (Problem is real). A55 waits until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 47.

---

## Epic 50 — Join my command's data to each published system by its weapon system ID

**As a** watch officer at a component field command, **I want** each published reportable to carry the ID of the weapon system it belongs to, **so that** my command's products show its status beside our own data on that weapon system, without our developers matching each reportable by hand.

**Problem**
The published reportables name each system the way its unit names it. If a command's products hold other data on the same weapon systems, the command has to match each published reportable to its own records by hand. CSpOC and NSDC have already done that work. On 3 November 2026 the Palantir developer who built OPS 360 for CSpOC told us he renamed at least 70% of the published reportables by hand (see Epic 46, *See where each system is, by the name my command gives it*). MD3's electronic warfare squadrons (EWS) are presented to component field commands that haven't done this work yet. Those commands start to read the published dataset on Maven as those units join (see Epic 32, *Get the status of every operational unit presented to or retained by my command*). The product team believes a weapon system ID would tell them what each reportable is, in general. They could then join it to their own data without a mapping of their own (see A83, *component field commands key their data on weapon system ID*). No component field command has told us so yet.

**Output**
- A reportable may carry a weapon system ID (see *Weapon system ID* in spec.md's glossary). Several reportables may share one, at one unit or at several. The product team keeps it in the product's configuration in Secret production, with the reportable's status levels, because it may be sensitive. It has the reportable's classification.
- It is published as a new field of the published reportables. Like every field of the published dataset, it reaches Maven Secret with no work from developers. The component field commands build there. It must also cross the diode to Warp Core Top Secret (see A55, *a field added on SECRET reaches TOP SECRET*). If a reportable has no weapon system ID, the field is empty.
- Before the field is released, the product team describes it to the development team of each subscriber that reads the published reportables. They start with the component field commands.
- A user sees it only if they are allowed to see the reportable's classification (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- The product team sets it as data, with Warp Core's own tools (see Epic 23, *Keep each unit's list of systems as data, not code*). It is tried first on the EWS joining the product, starting with 4 EWS. This is because their component field commands still have to match the published reportables to their data.

**User outcome**
The watch officer sees each EWS reportable's published status in their command's products, beside their own data on its weapon system. Their developers join the two by the weapon system ID instead of matching each reportable by hand.

**Impact**
Component field commands use the published dataset in their own products as soon as their units publish. They don't first have to pay the cost of matching it to their data. Each EWS's status then reaches them from its one report.

**Validation signal**

**50.V1 · Outcome reached**
- **Given** The baseline from Item 134, taken before launch: how the component field commands that MD3's EWS are presented to match the published reportables to their own data, and how many they match by hand
- **When** After launch, over the sample period, we ask those commands' development teams how they join the published reportables to their data. We ask their watch officers whether their products show each EWS's status beside it
- **Then** They join by the weapon system ID, with no mapping of their own for the reportables that carry one
- **If not** Ask them what stops them. If they keep their own mapping, ask the product owner whether the epic should stay

Tested by a discovery item in discovery.md: Item 134, *Would component field commands join the published reportables to their data by weapon system ID?* (Problem is real, A83). Item 135, *Join my command's data to each EW squadron's systems by weapon system ID*, delivers the epic and tests A55.

**Test cases**

In test-cases.csv, under Epic 50.

---

## Epic 24 — Tell the team that runs the product when something is wrong

**As a** unit reporter, **I want** to tell the team that runs the product about a problem from the page where I found it, **so that** it reaches the people who can fix it without my finding out who to call.

**Problem**
When the product goes wrong, the reporter has to tell someone who can fix it. For example, a reportable is missing or recording a status change fails. The feedback tool on every unit page already lets reporters tell the product team, and reporters have used it. But it doesn't record which unit or page they were on. It also notifies the product team only in the product, where a problem can wait until someone looks. When submitting broke, the reporters' problems waited several days. This happened because only one person with access to Warp Core Secret checked it, two days a week. More of the product team is getting access (see A39, *the product team sees in-app notifications in time*). The tool records each problem with its reporter and time, so the product team can ask the reporter where they were. We believe the team needs the unit and page so it doesn't have to ask (see A40, *the product team needs the unit and page of each problem*). After handoff, the people reporters knew at Rise8 are gone. Reporters may not know who the new product team is (see A32, *reporters know how to reach the product team*). They report status by phone or email instead, and the problem stays unfixed. We believe this, but haven't confirmed it with users.

**Output**
- Every unit page offers the feedback tool's "Report Issue". Every signed-in reporter can send a problem, whatever groups they hold in the shared identity service. The reporter describes the problem. The product records it with the unit, the page, the reporter and the time, and notifies the product team.
- Reporting a problem never changes the unit's data, and needs no unit permission.

**User outcome**
The reporter reports a problem with the product from inside it, and keeps reporting status through it, instead of hunting for someone to call.

**Impact**
Problems reach the product team after handoff, instead of being lost or reaching people who have left. Epic 26, *Get the problems I report fixed after handoff*, gets them fixed. Epic 39, *Know my problem is being worked on*, shows the reporter what became of each.

**Validation signal**

**24.V1 · Problem is real**
- **Given** Rise8 and the program office, after handoff
- **When** Over the sample period, we count the calls and messages about the product that reach them instead of the product team
- **Then** Some do. The count is the baseline for 24.V2
- **If not** Delete the epic

**24.V2 · Outcome reached**
- **Given** The baseline from 24.V1
- **When** After launch, over the sample period, we count the problems reported through the product. We also count the calls and messages that reach Rise8 or the program office. We ask reporters how many status reports went by phone or email because the product went wrong
- **Then** Problems arrive through the product, calls and messages fall below the baseline, and fewer reports go by phone or email
- **If not** Ask reporters why they didn't use the form, and change the epic

**24.V3 · A32**
- **Given** Reporters at each unit, after handoff
- **When** We ask who runs the product and how to reach them
- **Then** They name the product team and how to reach it. Close A32 as confirmed, and rescore the epic
- **If not** Close A32 as disproved, and rescore the epic

**24.V4 · A39, *the product team sees in-app notifications in time***
- **Given** The feedback tool's records, and the product team's own records of when it picked up each problem
- **When** Alongside the epic's delivery, over the sample period, we compare the two. Once the team taking over is named, we ask them whether they will watch the product's notifications
- **Then** Every problem was picked up within the time the product owner accepts, and the team taking over will watch the notifications. Close A39 as confirmed
- **If not** Close A39 as disproved. Add a delivery item that also notifies the product team outside the product, in a way the platform owners offer

Tested in backlog.md by the probe Item 51, *Report a problem with the unit and page it's about* (A40). Every case above except 24.V4 needs the product handed over. Item 50, *Report a problem from any unit page*, was the epic's first slice. It is the feedback tool reporters already use. Item 72, *Send a problem whatever groups I hold*, confirmed every signed-in reporter can send a problem (A54, *every reporter can send a problem*).

**Test cases**

In test-cases.csv, under Epic 24.

---

## Epic 39 — Know my problem is being worked on

**As a** unit reporter, **I want** to see whether each problem I reported is open, fixed or withdrawn, **so that** I trust it is being worked on and keep reporting through the product while it is.

**Problem**
A reporter tells the product team about a problem through the feedback tool on every unit page (see Epic 24, *Tell the team that runs the product when something is wrong*). Once they send it, they can't see it again. What's new tells every user what was released and fixed. But it is written for everyone, not for the reporter, and says nothing about a problem that is still open. So the reporter can't tell whether anyone is working on their problem. We believe they then ask the product team, or stop using the part of the product that broke and report its status by phone or email instead (see A41, *reporters need to see what became of a problem*). We believe this, but haven't confirmed it with users.

**Output**
- Each problem has a state: open when it is sent, fixed when the product team marks it fixed, or withdrawn when its reporter withdraws it. The product team no longer sees a withdrawn problem as open.
- The reporter sees each problem they reported, with when they reported it and its state. They see only their own. Each time a reporter opens their list of problems, the product records who opened it and when.
- None of this changes a unit's data, or needs unit permission.

**User outcome**
The reporter checks their list instead of asking the product team. While their problem is open, they keep reporting through the part of the product that broke, instead of falling back on phone and email.

**Impact**
Reporters keep trusting the product when it goes wrong, so their reports keep reaching every subscriber from the published dataset. Epic 26, *Get the problems I report fixed after handoff*, also records each fix against the problem's state.

**Validation signal**

**39.V1 · Outcome reached**
- **Given** The follow-up questions about reported problems, counted from the product team's records before the list was built (see Item 52, *See what became of each problem I reported*)
- **When** After launch, over the sample period, we count the follow-up questions again. We also ask the reporters who reported a problem whether, while it was open, they reported status for the part that broke by phone or email
- **Then** Follow-up questions fall below the baseline, and reporters kept reporting that part through the product
- **If not** Ask the product owner whether the epic should stay, and take the list down if not

Tested in backlog.md by the probe Item 52 (A41). This probe also takes 39.V1's baseline.

**Test cases**

In test-cases.csv, under Epic 39.

---

## Epic 20 — Get a draft from a system's own status

**As a** unit reporter, **I want** a status change that a system reports about itself to arrive as a draft, **so that** I confirm it instead of typing it in.

**Problem**
A status change reaches the product only once a reporter notices it and types it in, with every report field, while working the incident. Some systems may already report their own status. But we don't know which ones, where that data is kept, who owns it, or whether the product could reach it. If systems do report their own status, the reporter types a change the product could have received. The change then waits for the reporter, or never reaches the published dataset. For some units, the product already works out the status their job aid gives a reportable from its systems' statuses (see Epic 44, *See the status my job aid gives a reportable*, in spec.md). But it does this only once the reporter has entered each system's status, so the reportable's change waits for the reporter too. We don't know whether any system reports its own status (see A12, *no system reports its own status*). We don't know whether a system's data holds any report field (see A47, *a system's own data can fill in report fields*). We also don't know whether the product team can connect a system without code (see A34, *systems can be connected without code*).

**Output**
- For a system that reports its own status, the product receives each status change. It records the change with its reportable, status and time of incident, and this drafts a report (see Epic 7, *Hold a status change until it's confirmed*).
- On the draft, each report field that the system's own data holds is filled in. The reporter may change it.
- The unit's job aid may give a reportable's status from that system's status. If so, the change also counts toward the reportable's calculated status (see Epic 44). When the calculated status changes, the change also drafts a status change of the reportable at the new calculated status. If mission conditions call for another status, the reporter dismisses that draft and records the right one.
- The reporter fills in the other report fields and submits or dismisses the draft like any other. Nothing is published until the reporter submits.

**User outcome**
Instead of typing them in, the reporter confirms the status changes and report fields that systems report. The reporter also confirms the statuses their job aid gives from them.

**Impact**
A system's status changes reach the published dataset sooner, and fewer go unreported, so every subscriber sees a more up-to-date status.

**Validation signal**

**20.V1 · Outcome reached**
- **Given** The baseline its *Problem is real* item takes once its delivery starts: how late each system's own status changes reach the published dataset, or whether they reach it at all
- **When** After launch, over the sample period, we take the same measures for each connected system from its own data and the published dataset
- **Then** For every connected system, the time falls and fewer of its changes go unreported
- **If not** Ask its reporters what still holds its drafts back, and change the epic

Tested by a discovery item in discovery.md: Item 44, *Why are reports submitted days to months after the incident?* (A50, *the call comes first*, A51, *the time of incident is the real one*, A52, *late recording is local*). Its other questions wait until its delivery starts. They are: whether its problem is real, and where systems' own status is kept and who owns it. They also include A12, *no system reports its own status*, A47, *a system's own data can fill in report fields*, and A34, *systems can be connected without code*. A53, *the late reports are the ones commands need*, is measured by Epic 27, *See the drafts I left waiting* (27.V3).

**Test cases**

In test-cases.csv, under Epic 20.

---

## Epic 19 — Link a status change to the change that caused it

**As a** unit reporter, **I want** to link a status change to the one that caused it, **so that** subscribers see one incident instead of unrelated reports.

**Problem**
One incident can change several reportables. For example, an OPSCAP reportable drops because a SYSCAP one did. Reporters record and submit those changes together (see Epic 28, *Report an incident's status changes together*). But each change reaches subscribers as its own report. The reporter explains the connection in each status reason or by phone. Subscribers haven't asked for grouped reports, and we don't know who would use the connection, or why. We believe some subscriber needs it, but we haven't confirmed it (see A24, *a unit may have any number of reportables*).

**Output**
- When recording a status change, the reporter may choose another status change of the same unit as its cause. The reporter can only choose one whose report has been submitted.
- Each report is still drafted, submitted and published on its own (see Epic 1, *Report once, reach every subscriber*). The link is published with it.

**User outcome**
The reporter links related changes once, instead of explaining the connection in each report or by phone.

**Impact**
Subscribers see which degradations share a cause, and act on the incident rather than on each report.

**Validation signal**

**19.V1 · Outcome reached**
- **Given** The baseline from Item 17, *Does any subscriber need to see which reports share an incident?*
- **When** After launch, over the sample period, we count the status reasons that refer to another reportable's change, and we ask reporters again
- **Then** Fewer status reasons explain a connection, and reporters no longer phone to explain one
- **If not** Ask reporters why, and change the epic

Tested by a discovery item in discovery.md: Item 17 (Problem is real). A24, *a unit may have any number of reportables*, and A55, *a field added on SECRET reaches TOP SECRET*, wait until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 19.

---

## Epic 48 — See that my command has my report

**As a** unit reporter, **I want** to see when the command with tactical control has acknowledged my published report, **so that** I can report through the product without also calling to get the acknowledgement.

**Problem**
A command needs to know of a change in a unit's status within its timing standard. It also requires the unit to get acknowledgement that its report was received. A phone call gives both at once. The product gives the reporter no sign that anyone has read a published report. Commands acknowledge reports in their own products, if at all, and the reporter never sees that. On 3 November 2026, 5 SWS Det 1's crew told us it is "faster to send a phone call than write in OSIT, and you can also get acknowledgement." They report to MWC by phone and Chat Surfer, a chat tool. They report to CSpOC by phone, Chat Surfer and the product. So they call first and enter the report in the product later (see A50, *the call comes first*). We believe reporters would report through the product first if it told them the command had the report. We haven't confirmed this. We also haven't confirmed that any command would accept an acknowledgement in its product in place of the call.

**Output**
- A subscriber's product can record that it acknowledged a published report, with who acknowledged it and when. It records the acknowledgement against the version of the report it read.
- On the report in the product, the reporter sees each command that has acknowledged it, and when. If no command has acknowledged a report, the report says so.
- Only a user who may see the report sees its acknowledgements (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- A draft can't be acknowledged, because no subscriber sees it.
- The product records each acknowledgement. So the time from submitting a report to its acknowledgement can be counted from the product's data.

**User outcome**
The reporter submits the report in the product and waits for the command's acknowledgement there. The reporter no longer calls first and enters the report afterwards.

**Impact**
Each change reaches the published dataset as soon as it is reported, not after the call. So every subscriber reads it as soon as the command with tactical control does.

**Validation signal**

**48.V1 · Outcome reached**
- **Given** The baseline from Item 127, taken before launch: how units get acknowledgement of a report today, and how long after the call their reports reach the product
- **When** After launch, over the sample period, we use the product's data to count the reports acknowledged and the time from each report to its acknowledgement (see case 48.1). We ask reporters at the units whose commands acknowledge in their products whether they still call first
- **Then** Reporters at those units submit the report before or without the call, and their reports reach the product sooner than the baseline
- **If not** Ask reporters why they still call. If the command still requires the call, ask the product owner whether the epic should stay

Tested by a discovery item in discovery.md: Item 127 (Problem is real).

**Test cases**

In test-cases.csv, under Epic 48.

---

## Epic 38 — Add my unit's reportables without the product team

**As a** unit reporter, **I want** a person the product owner names at my command or unit to use a form in the product to add a reportable my unit gains, or change the status levels it allows, **so that** it is in the product as soon as it exists, without waiting on the product team.

**Problem**
Once units and reportables are kept as data (see Epic 23, *Keep each unit's list of systems as data, not code*), the product team changes them with Warp Core's own data tools. We can't give those tools to people outside the product team, for three reasons. The tools assume the user knows the product's data. They let mistakes through, such as a reportable with no classification or the wrong one, which could show it to someone not cleared for it (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md). And they give edit rights on all the product's data to anyone who makes one change. So every change still waits on the product team, and the published dataset grows only as fast as the product team works. We believe the product owner will name people outside the product team, at the commands or the units, to keep units and reportables up to date. We haven't confirmed this (see Item 86, *Who should keep units and their reportables up to date?*). No command has agreed to use the product's data tools yet, so the product team uses them itself first (see A73, *a command will keep its own units' reportables*). A form safe enough for those people may be very hard to build with low-code tools (see A62, *a safe form can be built with low-code tools*).

**Output**
- A form in the product lets a person the product owner names add a reportable to a unit with its status levels and classification, change the status levels a reportable allows, and retire a reportable. None of this needs a code change, though each change still reaches reporters through a release. The form writes the data from Epic 23, and the rest of the product reads it as before.
- The form refuses a reportable without status levels or a classification, and names the missing value. It offers only the classifications the person holds the markings for, and refuses any other.
- Only the product team and the people the product owner names may use the form. A named person may change only the units they are named for. The form refuses anyone else, and any change to any other unit.
- The form records who made each change and when, so the product team can see which changes were made without it.
- Built with Warp Core's low-code tools.

**User outcome**
The reporter reports a new reportable through the product from the day their command or unit adds it, instead of waiting for the product team to add it.

**Impact**
The published dataset keeps matching the units it serves without the product team acting as the gate. So it can grow to as many units as commands need, whoever maintains the product.

**Validation signal**

**38.V1 · Outcome reached**
- **Given** The people the product owner named, and the form's record of who made each change and when
- **When** After launch, over the sample period, we count the changes people outside the product team made through the form. We also count the changes the product team still made for their units. We ask the named people what stopped them making the changes they didn't make
- **Then** The named people made the changes to their units, and the product team made none for those units
- **If not** Ask the product owner whether anyone outside the product team should keep the data. If not, delete the epic

Tested by a discovery item in discovery.md: Item 86 (Problem is real, and A73). A62, *a safe form can be built with low-code tools*, is tested when the epic's delivery starts.

**Test cases**

In test-cases.csv, under Epic 38.

---

## Epic 17 — See how long a draft has been waiting

**As a** unit reporter, **I want** each draft to show how long it has been since the time of incident, **so that** I can judge how much longer I can wait to confirm a change before I risk missing the timing standard.

**Problem**
While a draft waits (see Epic 7, *Hold a status change until it's confirmed*), the reporter must work out the time since the incident themselves. During a busy incident they can lose track. They may then call the command with tactical control too early or too late for the timing standard. At its strictest, that standard is about 5 minutes. We believe this, but haven't confirmed it with users. The problem also assumes the draft exists before the call. If reporters record a status change only after they call the command (see A50, *the call comes first*), there is no draft to show the time on.

**Output**
- Each draft shows the time elapsed since its time of incident. It keeps this up to date while the reporter is on the page.

**User outcome**
The reporter calls the command with each confirmed change in time, without working out the elapsed time in their head.

**Impact**
More status changes reach the command with tactical control within the timing standard.

**Validation signal**

**17.V1 · Outcome reached**
- **Given** The product owner gives each reportable's timing standard. The units' records give the share of calls to the command that missed it over the sample period before launch
- **When** After launch, over the sample period, we use the units' records to compare the time of each call with the time of incident of its status change
- **Then** A smaller share of calls misses its timing standard
- **If not** Ask reporters why they still miss it, and change the epic

Tested by a discovery item in discovery.md: Item 44, *Why are reports submitted days to months after the incident?* (A50). If its answer shows the call comes first, we delete the epic. We won't check whether its problem is real until its delivery starts.

**Test cases**

In test-cases.csv, under Epic 17.

---


## Epic 41 — Report my unit's status on the TOP SECRET network

**As a** unit reporter at a unit that needs to report on the TOP SECRET network, **I want** to report my unit's status in the product there, **so that** subscribers on that network read it in the published dataset instead of getting it by phone or email.

**Problem**
The product runs only on SIPR. The diode carries its published dataset up to the TOP SECRET network, and nothing comes back down. Some units must report a status on the TOP SECRET network, such as a unit whose reportable is classified above SECRET. These units can't report that status through the product. So they report it the old way, and subscribers don't find it in the published dataset. The product team expects the product will need to run there. But we haven't confirmed with the product owner or any unit which units would report there, or why (see Item 99, *Which units need to report on the TOP SECRET network, and why?*). The product team had expected 3 and 5 SOPS to be the first. These units work in a special access program. But they are out of scope for now, because of their classification.

**Output**
- The product runs on Warp Core Top Secret, with its unit pages, drafts, reports and unit data. Unit data is kept as data, as in Epic 23, *Keep each unit's list of systems as data, not code*. The guide from Epic 23 says how to make each change there.
- A reporter with unit permission records and submits status changes there, as on Warp Core Secret. The product publishes each report to the published dataset on Warp Core Top Secret. There, each report sits beside the reports that cross the diode from SIPR, so subscribers read both together. Nothing goes down to SIPR.
- Each report keeps its classification. It is shown only to users allowed to see it (see Epic 9, *Show each reportable only to people cleared for it*, in spec.md).
- Built with Warp Core's low-code tools.

**User outcome**
The reporter reports their unit's status on the TOP SECRET network through the product, instead of by phone or email.

**Impact**
Subscribers on the TOP SECRET network read every unit's status in one published dataset, including units that can't report on SIPR.

**Validation signal**

**41.V1 · Outcome reached**
- **Given** The baseline from Item 99, *Which units need to report on the TOP SECRET network, and why?*, and the reports submitted on Warp Core Top Secret, from the product's data
- **When** After launch, over the sample period, we count those reports. We also ask the units' reporters whether they reported any status there outside the product
- **Then** The units Item 99 named report through the product, and fewer statuses are reported outside it than in the baseline
- **If not** Ask the reporters what stopped them, and change the epic. Or ask the product owner whether the epic should stay

Tested by a discovery item in discovery.md: Item 99 (Problem is real).

**Test cases**

In test-cases.csv, under Epic 41.

---
# Open assumptions

This section lists the open assumptions and risks that the product team can act on. Each one names the item that tests it. If the test needs the running product, it names the epic whose validation case tests it instead. That item's or epic's priority counts the assumption. We don't list a belief that nothing tests. Each assumption starts with a bold line that gives its ID, its name and its priority. Other parts quote the name after the ID. A bullet follows for each field below.

- **Assumption.** Something we take for granted or accept as true without formal proof.
- **Risk.** An uncertain future event that will have a negative impact if it happens and the assumption is wrong.
- **Addressed by.** The item that tests the assumption, with its epic in brackets. Or the epic and validation case that test it once the epic is live. Or, for a roadmap epic that holds its one question elsewhere, the epic, tested when its delivery starts.
- **Severity (1–3).** How big the impact is if the risk actually happens.
- **Uncertainty (1–3).** How much we doubt or distrust our data, assumptions or estimates.
- **Priority.** Severity × Uncertainty.

We group open assumptions under spec.md's themes, plus one extra theme for roadmap epics that fit none of them. Each assumption sits under the theme of the epic whose risk it carries. We sort them by priority, highest first. For ties, the higher severity goes first, then the older date. Closed assumptions are in archive/closed-assumptions.md, with the most recently closed first. Each one gives the date it closed and how: *Confirmed*, *Disproved* or *Withdrawn*. It then says who settled it and where the answer now lives.

## Reporting a status change

**A37 · Stakeholders stop asking for their own copy** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Once a unit publishes a report, stakeholders other than the command with tactical control, such as HQ, read it in their own products. They stop asking the reporter for their own copy by email, chat or phone.
- **Risk.** Stakeholders keep asking for their own copy. So the reporter still re-sends each status, and Epic 1, *Report once, reach every subscriber*, saves them no time.
- **Addressed by.** Epic 1, *Report once, reach every subscriber* (1.V3)

**A50 · The call comes first** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The reporter records a status change in the product only after calling the command with tactical control. So the recording delay is the wait for the call and the call itself.
- **Risk.** Recording waits for another reason, such as the fault being fixed first or nobody being free to type it. So a fix aimed at the call leaves the delay in place.
- **Addressed by.** Item 44, *Why are reports submitted days to months after the incident?* (Epics 20, 17)

**A51 · The time of incident is the real one** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The time of incident a reporter gives is when the status actually changed, not when they record it.
- **Risk.** Reporters give the time they record it, so the product's data hides the recording delay, reports look more up to date than they are, and subscribers read the wrong time of incident.
- **Addressed by.** Item 44, *Why are reports submitted days to months after the incident?* (Epics 20, 17)

**A53 · The late reports are the ones commands need** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** A few reports reach the published dataset hours or days after the incident. These include status changes a command needed sooner to plan, task or brief. So a high share of reports on time does not make the dataset up to date.
- **Risk.** The late reports are changes nobody needed sooner. So the effort spent on them buys little, and the typical time would have been the better measure.
- **Addressed by.** Item 3, *Does the time of incident matter to the commands and other subscribers?* (Epic 10); Epic 27, *See the drafts I left waiting* (27.V3)

**A61 · Commands need the current status, not the time of incident** · Priority 9
- **Opened** 2026-09-30 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The command with tactical control is the subscriber that matters most. It uses each unit's reported status to plan, task and brief, not the exact time the status changed. So a late or wrong time of incident costs it nothing.
- **Risk.** Commands or other subscribers use the time of incident itself, such as to tell how long a system has been down. So if the reporter gives the moment they typed it as the time of incident, it misleads them.
- **Addressed by.** Item 3, *Does the time of incident matter to the commands and other subscribers?* (Epic 10)

**A74 · Quick units gain from the stale-draft view** · Priority 6
- **Opened** 2026-10-15 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** Showing stale drafts above the list doesn't slow a unit whose reports already reach the commands fairly quickly, such as 18 SDS or 15 SPSS Det 1. It still shortens how long their drafts wait, because most of their time is between the draft and its submission.
- **Risk.** The view gets in the way of reporters who already submit quickly. So their reports reach the commands later. A feature meant for the units that wait then harms the units that report best.
- **Addressed by.** Epic 27, *See the drafts I left waiting* (27.V4)

**A12 · No system reports its own status** · Priority 6
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** No system sends a machine-readable signal of its own status, such as a fault or health message, that the product could receive. We don't know where such a signal would be kept, or who owns it, so there is no one place to look. Every status change reaches the product because the reporter notices it and records it.
- **Risk.** Some systems do send one. So their reporters type changes the product could have received. This takes their time during the incident and lets mistakes in. On 14 October 2026 CSpOC's combat development team lead told us that one of CSpOC's own systems shows the status of the ground-based sensors. Nobody has asked whether it gets that status from the sensors or from people.
- **Addressed by.** Epic 20, *Get a draft from a system's own status* (when its delivery starts)

**A34 · Systems can be connected without code** · Priority 6
- **Opened** 2026-09-27 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** A system that reports its own status can be connected to the product with Warp Core's low-code data tools, without writing code.
- **Risk.** Each connection needs code the product team cannot maintain after handoff. So it breaks when the system's data changes, and drafts stop arriving without anyone noticing.
- **Addressed by.** Epic 20, *Get a draft from a system's own status* (when its delivery starts)

**A47 · A system's own data can fill in report fields** · Priority 6
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The data of a system that reports its own status holds more than the status, such as a description of the fault. That data can fill in report fields on the draft.
- **Risk.** The data holds only the status. So the reporter still types every report field, and drafts from systems wait as long as the rest.
- **Addressed by.** Epic 20, *Get a draft from a system's own status* (when its delivery starts)

**A48 · A failed submit in one go can be retried** · Priority 6
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** When a reporter records status changes and submits their reports in one go, the product saves the status changes first and then submits the reports. If submitting fails, the reporter can still submit those reports, or nothing is left saved and they record them again.
- **Risk.** The saved status changes are left with no draft and no report, so the reporter cannot see or submit them. They record the incident again, leaving stray status changes in the private dataset, or give up and report by phone.
- **Addressed by.** Item 60, *What is left when submitting in one go fails?* (Epic 28)

**A24 · A unit may have any number of reportables** · Priority 4
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A unit may have any number of OPSCAP and SYSCAP reportables, including none of either.
- **Risk.** Every unit has exactly one OPSCAP reportable, or each SYSCAP reportable belongs to an OPSCAP one, and the product models units the wrong way.
- **Addressed by.** Epic 19, *Link a status change to the change that caused it* (when its delivery starts)

**A25 · Invalidating needs no reason** · Priority 4
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** The reporter doesn't need to give a reason to invalidate a report.
- **Risk.** Subscribers cannot tell why a report was invalidated, or which report replaces it. So they keep calling the unit to ask.
- **Addressed by.** Epic 21, *Say why I invalidated a report* (when its delivery starts)

**A52 · Late recording is local** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A few units cause most of the long recording delays, month after month.
- **Risk.** The long delays are spread across units, so help for a few units leaves most late reports late.
- **Addressed by.** Item 44, *Why are reports submitted days to months after the incident?* (Epics 20, 17)

**A55 · A field added on SECRET reaches TOP SECRET** · Priority 3
- **Opened** 2026-09-29 · **Severity** 1 · **Uncertainty** 3
- **Assumption.** The published dataset in Warp Core Secret may gain a field that its copy in Warp Core Top Secret doesn't have yet. When that happens, reports keep crossing the diode and arrive there with the new field. This holds whichever network gets the change first.
- **Risk.** The transfer fails, or drops the field, until Warp Core Top Secret has the change. So watch officers on the TOP SECRET network stop getting reports, or get them without the field. The order of deployment then has to be managed. Today no command relies on the published reports there. NSDC is the only command that reads the published dataset there. It reads only the published reportables and their reported status. When the reports stopped arriving there, the reportables and their status kept arriving, so NSDC kept its unit status. But a field added to the published reportables would put NSDC's unit status at risk. A command that comes to rely on the published reports there would lose them. The product may also take on a customer that works on the TOP SECRET network. This is not confirmed (see A71, *MD3's component commands read on Maven Top Secret*). If it is confirmed, raise the severity.
- **Addressed by.** Item 130, *Read only the reports that still stand from one published output* (Epic 49); Item 135, *Join my command's data to each EW squadron's systems by weapon system ID* (Epic 50); Epic 21, *Say why I invalidated a report* (when its delivery starts); Epic 19, *Link a status change to the change that caused it* (when its delivery starts); Epic 37, *See which part of a system is broken* (when its delivery starts); Epic 45, *See a unit's planned maintenance beside its status* (when its delivery starts); Epic 46, *See where each system is, by the name my command gives it* (when its delivery starts); Epic 47, *Know what each system is and why it matters* (when its delivery starts)

## Who may change and see a unit's data

**A79 · FS version 2.1 keeps the product's permissions** · Priority 6
- **Opened** 2026-10-28 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** Version 2.1 of the shared identity service keeps the shape of the permissions and groups the product checks. If it does change them, shared services tells us before FS Prod moves. The product team can then create what the new version expects first.
- **Risk.** The move changes the shape of the permissions and groups without warning, as an update did in summer 2026. Testers on NIPR then lose unit permission. Engineers can't build or test changes until the product team creates the groups and permissions the new version expects.
- **Addressed by.** Item 122, *Keep my unit permission when the shared identity service moves to version 2.1* (Epic 6)

**A84 · A unit's usual release is safe as a default** · Priority 6
- **Opened** 2026-12-11 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** A report may start at the classification its unit's reports use most, even when that classification is released more widely than its reportable. The product owner and the unit's security manager accept that. Reporters still check the classification against what they write.
- **Risk.** A reporter accepts the default without checking. Then allies read report fields that should have stayed NOFORN. Or the product owner allows no default released more widely than the reportable. Then Epic 51 helps only units whose reports already match their reportables.
- **Addressed by.** Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's* (Epic 51)

**A44 · Reporters drop the NOFORN caveat on 2 NWS's reports** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Once 2 NWS's reportables are classified SECRET with the REL TO FVEY caveat, their reporters also classify each report SECRET with the REL TO FVEY caveat.
- **Risk.** Reporters keep classifying reports with the NOFORN caveat. Allied stakeholders then see each status change without its status reason, mission impact, actions taken or ETRO.
- **Addressed by.** Epic 33, *See 2 NWS's status now it is released to allies*, in spec.md (33.V2)

**A77 · A unit's reportables share one classification** · Priority 4
- **Opened** 2026-10-16 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Every reportable on a unit's page has the same classification and dissemination control. cfc-unit-reach-map.tsv shows this for each unit already in the product. But nobody has checked it against the product's data or for the units still to join.
- **Risk.** A reporter may fill in the report fields once for reportables with different classifications. When they do, the report classification starts empty, as it does today. So the reporter can still classify some of those reports lower than their reportable by mistake.
- **Addressed by.** Item 142, *Have my report's classification start at my unit's usual one, or else at its reportable's* (Epic 29)

**A9 · Refusing changes during an identity outage is acceptable** · Priority 2
- **Opened** 2026-09-25 · **Severity** 2 · **Uncertainty** 1
- **Assumption.** Refusing every change while the shared identity service is unreachable is acceptable (Epic 6, *Change only the units I have permission for*, case 6.5: *a submission is refused while the identity service is unreachable*).
- **Risk.** An identity service outage during an incident stops units publishing, so subscribers don't see the change until it ends, and reporters send it by phone or email instead.
- **Addressed by.** Epic 6, *Change only the units I have permission for* (6.V2)

## Reading a unit's status

**A60 · Readers know what each status level means** · Priority 9
- **Opened** 2026-09-30 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** A watch officer at a component command reads a reportable's status level in their products and knows what it means. This holds even though the command with tactical control of the unit sets the levels and the reporter applies their criteria.
- **Risk.** They read a level, or the colour their products give it, differently from the unit that reported it. They then plan on a system being able to do what it can't. A component command's staff told us they would need to agree what the colours on their pages mean. They asked what a white status is. CSpOC's developer told us on 14 October 2026 that the product's status levels differ from those of CSpOC's other sources, some of which use colours. So he mapped one to the other by hand.
- **Addressed by.** Item 83, *Where does the component command learn why a unit is down?* (Epic 32)

**A68 · The remaining units can be added within quarters** · Priority 9
- **Opened** 2026-10-06 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Once a unit's reportables are known, the product team can quickly add the unit and put the product in its reporters' hands. 16 operational units are in scope and don't publish yet. This pace is fast enough to add them within months to quarters, as the product owner plans. On 19 October 2026 the product team estimated each phase. The phases run side by side from November 2026, so every unit in scope publishes by the end of February 2027. The units presented to component field commands take about two months. The retained cyber and ISR squadrons take about two months. The phases can run side by side because the development is not hard. Building a unit's page from the template takes less than a day. That is because these units want their reportables as tiles in their own order, with no grouping. Most of each phase goes on gathering requirements, training reporters and meeting back and forth with each unit.
- **Risk.** Each unit takes longer than planned. So units wait to join, commands keep getting their status second-hand, and the product misses the reach the product owner set.
- **Addressed by.** Item 98, *See a demo of my unit's page and settle it in our first meeting*, a probe (Epic 32)

**A69 · A new unit can report with what the product does today** · Priority 9
- **Opened** 2026-10-06 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** A unit joining the product can report its OPSCAP and SYSCAP to its commands. It can do this with the kinds of reportable, status levels and report fields the product already offers.
- **Risk.** A unit needs something the product doesn't offer, so it can't switch. It keeps reporting the old way, and its commands keep getting its status second-hand. 4 EWS told us on 30 October 2026 that each component command sets its required report fields in its special instructions (SPINS). So one command asks for different fields than another. 4 EWS's own copies are a year old, so the current SPINS must come from the commands. Nobody has compared their fields with the product's.
- **Addressed by.** Item 98, *See a demo of my unit's page and settle it in our first meeting*, a probe (Epic 32); Item 96, *Report my unit's real status through the product*, a probe (Epic 32)

**A75 · A unit will record its planned maintenance once, in the product** · Priority 9
- **Opened** 2026-10-15 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** A unit that plans maintenance records each window once, in the product, and no longer sends it to each command another way. Its reporters have the time to do it.
- **Risk.** Units already schedule maintenance in tools of their own, and CSpOC keeps its copy in BLUESTAT. So the product is one more place to key it in. Units skip it, the published schedule is incomplete, and commands keep trusting their own copy. Or reporters resent the extra entry and avoid the product (see A67, *reporters keep using the product they report through*). CSpOC's developer told us on 14 October 2026 that sites schedule maintenance their own ways, and that different sensors use different scheduling systems.
- **Addressed by.** Item 110, *Where does a unit's planned maintenance come from, and would the unit publish it once?* (Epic 45)

**A80 · Publishing doesn't bypass a command's escalation** · Priority 9
- **Opened** 2026-10-30 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** A unit's published report reaches its command's watch officers and analysts. The command still decides when a change goes up to its leadership. So a unit can publish without losing control over who learns of a change, and when.
- **Risk.** Leadership reads a change in the published dataset before the command's analysts have weighed it. Leadership also lacks the context the unit gives the analysts. The unit's crews then spend their time explaining the change, so the unit holds back its reports or keeps reporting the old way. 4 EWS told us on 30 October 2026 that today a crew talks a change over with an analyst at the command, by phone or chat. The analyst decides whether it goes to the general now, the next day or not at all. That friction is deliberate. 4 EWS asked for steps that each organisation sets before a change goes further, such as an analyst and then a battle director. The units already in the product haven't raised this.
- **Addressed by.** Item 56, *Which operational units, and which of their statuses, does each command need?* (Epic 32)

**A58 · Presented units report once their component command can read them** · Priority 6
- **Opened** 2026-09-30 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** CFC presents MD3's units to component commands. These units report their status through the product once the published reports reach the component command's products with what it needs.
- **Risk.** The units keep reporting the old way, whatever the component command can read. So their status never reaches the published dataset, and the component command keeps relying on second-hand reporting. Units being presented to one component command have said they won't adopt a new way of reporting until they know it meets that command's needs. 4 EWS told us on 30 October 2026 that its crews will keep posting changes on Chat Surfer, a chat tool. They do this because it reaches the command and their partners with the context. So until its component commands read the published dataset, reporting through the product is an extra step for crews already short of time.
- **Addressed by.** Epic 32, *Get the status of every operational unit presented to or retained by my command* (32.V4)

**A67 · Reporters keep using the product they report through** · Priority 6
- **Opened** 2026-10-06 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** Reporters at the units that publish find the product easy enough to keep reporting through it. They don't avoid it and report by phone or email instead.
- **Risk.** Frustrated reporters avoid the product. So the published status falls out of date and is no longer worth basing decisions on, however many units join. On 3 November 2026 5 SWS Det 1's crew told us a call is faster than the product. A call also gets them the acknowledgement the command requires (see Epic 48, *See that my command has my report*).
- **Addressed by.** Item 97, *How do reporters feel about reporting through the product?* (Epic 32)

**A59 · A component command builds its own view of the reports** · Priority 6
- **Opened** 2026-09-30 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** A component command's own team adds the published reports to its products on Maven. So its watch officers can go from a unit's status to why it is down.
- **Risk.** It has no team, or no time, to build it. So its watch officers still see only a status level, even though the reports reach Maven, and they ask the product team to build a view for them (see *What subscribers build* in spec.md). A new operations cell at one component command has a small staff. It updates its status page on Maven by hand from each status email. So it can edit pages there but may not have time to build on the published dataset.
- **Addressed by.** Item 83, *Where does the component command learn why a unit is down?* (Epic 32)

**A70 · One demonstration settles what a unit reports** · Priority 6
- **Opened** 2026-10-07 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** Before its first meeting with the product team, a unit joining the product can tell the team what its reportables are. For each one it gives the classification and dissemination control, the status levels and their order. It also says who its reporters are. The unit then settles all this in that first meeting, in a demonstration of its own page on the copy of the product on NIPR. No second meeting is needed to review a page built afterwards.
- **Risk.** Units can't tell us in advance, or the demonstration leaves too much to change. So each unit still needs a meeting, a wait, a page built and a second meeting. The roughly 15 units then take longer to join than the product owner plans (see A68, *the remaining units can be added within quarters*). On NIPR a unit sees placeholders for anything classified, such as its real status levels. So some of what it settles may still change in Secret production.
- **Addressed by.** Item 98, *See a demo of my unit's page and settle it in our first meeting*, a probe (Epic 32)

**A71 · MD3's component commands read on Maven Top Secret** · Priority 6
- **Opened** 2026-10-07 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** Some of the component commands that MD3's units are presented to read unit status on Maven Top Secret. So they need the published reportables and reports there, as well as on Maven Secret, which the published dataset already reaches.
- **Risk.** None of them does. Then connecting the published dataset to Maven Top Secret is work nobody uses. It also adds one more network where a new field must arrive before a command builds on it (see A55, *a field added on SECRET reaches TOP SECRET*). Nobody has asked them which network they read on.
- **Addressed by.** Item 56, *Which operational units, and which of their statuses, does each command need?* (Epic 32)

**A81 · Each unit has one command with tactical control** · Priority 6
- **Opened** 2026-10-30 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** Each operational unit is presented to or retained by one command at a time, and reports its reportables to that command. So the product records one command with tactical control for each unit. The activity dashboard rolls the unit's activity up to that command.
- **Risk.** A unit's crews deploy under several commands at once. Then its activity rolls up to only one of them, and the same unit must meet several commands' required report fields (see A69, *a new unit can report with what the product does today*). 4 EWS told us on 30 October 2026 that it is a large unit, and its crews deploy to different areas under different component commands.
- **Addressed by.** Item 56, *Which operational units, and which of their statuses, does each command need?* (Epic 32)

**A83 · Component field commands key their data on weapon system ID** · Priority 6
- **Opened** 2026-11-10 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** MD3's electronic warfare squadrons are presented to component field commands. These commands keep data of their own on the same weapon systems. That data names each weapon system by an ID from a list they already use. So if each published reportable carries a weapon system ID, they can join it to their data without a mapping of their own.
- **Risk.** They key their data on something else, or keep none. Then the published field goes unused. But once any subscriber builds on it, it can't be taken back. Their developers still match each reportable by hand, as CSpOC's developer did.
- **Addressed by.** Item 134, *Would component field commands join the published reportables to their data by weapon system ID?* (Epic 50)

**A72 · Readers who need only CFC's status read it on the OPSCAP dashboard** · Priority 4
- **Opened** 2026-10-07 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A command or stakeholder that needs only CFC's units' status for its mission decisions can read it on the OPSCAP dashboard on Warp Core Secret or Warp Core Top Secret. One that needs more builds its own products on the published dataset, as CSpOC and NSDC do.
- **Risk.** A command that needs only CFC's status works only on another instance of the platform, such as Maven, where the dashboard isn't. It then has to build a view it wouldn't otherwise need. Or it asks the product team to install the dashboard there. That means a separate install, and every change made by hand in each instance. As instances are added, this is more than the product team can keep up.
- **Addressed by.** Item 56, *Which operational units, and which of their statuses, does each command need?* (Epic 32)

**A82 · Commands repoint without remapping** · Priority 4
- **Opened** 2026-11-04 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** When a command's product reads the published reports, it can read the current reports instead by changing only which output it reads.
- **Risk.** The two differ in a way that makes development teams remap fields. So commands move slowly or not at all, and keep showing invalidated reports as current.
- **Addressed by.** Epic 49, *Read only the reports that still stand, without my command building a filter* (49.V2)

## Keeping the product working

**A35 · The product team can learn to fix problems without Rise8** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** The product team can learn to fix the problems reporters report, without an engineer. They learn from a map of the product, a triage guide and a handover period of fixes made with Rise8.
- **Risk.** Some kinds of problem still need Rise8 when the handover period ends. After handoff those problems stay open, and reporters go back to phone and email. The product team already judges that most triage needs coding experience (see A64, *the team taking over knows Palantir Foundry*).
- **Addressed by.** Epic 26, *Get the problems I report fixed after handoff* (26.V3)

**A36 · Every part built with code has an owner after handoff** · Priority 9
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Every part of the product that the product team cannot change without code has an owner who will fix it after handoff. S9LA's leadership decides who that is. The options brief sets out the choices: the engineers S9LA contracts (Rise8 or another firm), maintaining it alongside their other projects; the platform developers who already build CSpOC's and NSDC's products; or a named owner for each part, such as the platform owners or the owners of the shared identity service.
- **Risk.** A fault in such a part has nobody to fix it, and the epics that rest on it stop working. One example is the live permission check from Epic 6, *Change only the units I have permission for*. In summer 2026 an update to the shared identity service changed the shape of its permissions and user groups. Several units could not report for a day or two, until Rise8 created the groups and permissions the new version expected.
- **Addressed by.** Item 43, *Does every part built with code have an owner after handoff?* (Epic 26)

**A42 · Units can be onboarded without Rise8** · Priority 9
- **Opened** 2026-09-29 · **Severity** 3 · **Uncertainty** 3
- **Assumption.** Without help from Rise8, the product team can add a new unit with its reportables and the command with tactical control of it. The unit's reporters can then submit their first report, also without help from Rise8.
- **Risk.** Every new unit waits on Rise8. So the published dataset stops growing when Rise8 leaves, and commands keep calling the units that aren't in it.
- **Addressed by.** Epic 32, *Get the status of every operational unit presented to or retained by my command* (32.V2)

**A29 · The team taking over uses only low-code tools** · Priority 6
- **Opened** 2026-09-27 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** The team taking over the product are Warp Core users, not engineers. They hold the permissions to change the product's data, forms, pages and pipelines in Warp Core Secret, and change it only with Warp Core's low-code tools.
- **Risk.** They cannot make the changes the product needs, such as adding a unit's new reportable, because those changes need code or permissions they lack. So the product falls behind the units, and reporters go back to phone and email.
- **Addressed by.** Epic 23, *Keep each unit's list of systems as data, not code* (23.V2); Epic 26, *Get the problems I report fixed after handoff* (26.V4)

**A64 · The team taking over knows Palantir Foundry** · Priority 6
- **Opened** 2026-10-01 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** At minimum, the team taking over the product has experience with Palantir Foundry, the platform Warp Core runs on. The product team judges that most triage needs coding experience. So the triage guide is written for a reader who knows Foundry, and it passes fixes that need code to the escalation list.
- **Risk.** If they don't know it, they can't follow the triage guide or use the map of the product to find a problem's cause. Every problem then waits on the escalation list or on Rise8, and reporters go back to phone and email.
- **Addressed by.** Item 88, *Does the team taking over know Palantir Foundry?* (Epic 26)

**A65 · A unit's page can be generated from its data** · Priority 6
- **Opened** 2026-10-02 · **Severity** 3 · **Uncertainty** 2
- **Assumption.** Once units are kept as data, Warp Core's low-code tools can generate a unit page for a unit added as data. The page has every control a unit page offers, so nobody needs to build a page for a new unit. The product team already has a template that generates a unit page, with batch submission, from a list of a unit's reportables. What is still unknown is what else it needs.
- **Risk.** Each new unit needs a page built for it, which may need an engineer. So adding a unit, such as MD3's units joining now, is not only a data change, and it waits on the product team.
- **Addressed by.** Item 91, *Spike and guide: get my unit's page generated from the template* (Epic 23)

**A32 · Reporters know how to reach the product team** · Priority 6
- **Opened** 2026-09-27 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** After handoff, reporters know who the product team is and how to reach them.
- **Risk.** Reporters take problems with the product to people who have left. The problems go unfixed, and units go back to reporting by phone and email.
- **Addressed by.** Epic 24, *Tell the team that runs the product when something is wrong* (24.V3)

**A39 · The product team sees in-app notifications in time** · Priority 6
- **Opened** 2026-09-28 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The product team sees each problem sent through the feedback tool soon enough from its notification in the product, without being told any other way.
- **Risk.** Problems wait unseen until someone on the product team opens the product, above all after handoff. So they stay unfixed, and reporters go back to phone and email.
- **Addressed by.** Epic 24, *Tell the team that runs the product when something is wrong* (24.V4)

**A45 · End-to-end tests can run in Warp Core Secret** · Priority 6
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The end-to-end tests run on the copy of the product on NIPR. They can also run against the product in Warp Core Secret, where reporters use it.
- **Risk.** If they can't, the covered workflows are checked only on NIPR. A change that breaks a workflow only in Warp Core Secret then reaches reporters before anyone knows.
- **Addressed by.** Item 59, *Can the end-to-end tests run in Warp Core Secret?* (Epic 34)

**A62 · A safe form can be built with low-code tools** · Priority 6
- **Opened** 2026-10-01 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** Warp Core's low-code tools can build a form through which people outside the product team add and change units and their reportables. The form guards status levels and classification, limits people to the units they are named for, and applies Warp Core markings correctly.
- **Risk.** The form can't be built, or it costs far more than the few changes a year it saves. Then Epic 38, *Add my unit's reportables without the product team*, needs code and an owner for it after any handoff (see A36, *every part built with code has an owner after handoff*), or isn't built, and every change keeps waiting on the product team. The product team already judges the form could be very hard to build.
- **Addressed by.** Epic 38, *Add my unit's reportables without the product team* (when its delivery starts)

**A73 · A command will keep its own units' reportables** · Priority 6
- **Opened** 2026-10-08 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** Once the product team has used the data tools and the guide itself, a command, or its units, will agree to keep its own units' reportables up to date in the product. None has agreed yet.
- **Risk.** No command agrees. Then Epic 38, *Add my unit's reportables without the product team*, builds a form nobody outside the product team uses, and every change keeps waiting on the product team.
- **Addressed by.** Item 86, *Who should keep units and their reportables up to date?* (Epic 38)

**A78 · The diode passes encoded fields** · Priority 6
- **Opened** 2026-10-28 · **Severity** 2 · **Uncertainty** 3
- **Assumption.** The diode's guard lets a report's text fields through when they are encoded in Base64. Base64 writes any text with only plain letters, digits and a few symbols. So every character a reporter types could cross to the TOP SECRET network.
- **Risk.** The guard blocks encoded fields because it can't inspect them. Then a character the diode can't carry can still stop reports from reaching the TOP SECRET network. The product team keeps filtering out the characters it knows about. It also keeps checking for hidden characters by hand in each release.
- **Addressed by.** Item 121, *Keep my reports crossing to the TOP SECRET network, whatever characters they hold* (Epics 1 and 31)

**A30 · The team taking over is cleared for every reportable** · Priority 4
- **Opened** 2026-09-27 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** The team that takes over the product at handoff is cleared for every reportable's classification. So it can add and change restricted reportables. Rise8, the product team until handoff, is cleared for every one, so the risk starts only at handoff. Nobody can check this until the product owner names that team.
- **Risk.** After handoff, nobody on the product team can see a restricted reportable. So nobody can add it or keep it up to date, and units report it outside the product (see Epic 9, *Show each reportable only to people cleared for it*).
- **Addressed by.** Item 41, *Is the team taking over cleared for every reportable?* (Epic 26)

**A41 · Reporters need to see what became of a problem** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** A reporter who reported a problem through the feedback tool needs to see whether it was fixed. Otherwise they ask the product team or stop using the part that broke.
- **Risk.** Reporters can't tell that a problem was fixed, so they keep reporting status by phone or email for that part of the product. Or they don't care, and we build what nobody uses.
- **Addressed by.** Item 52, *See what became of each problem I reported*, a probe (Epic 39)

**A46 · The team taking over can run the end-to-end tests** · Priority 4
- **Opened** 2026-09-29 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** After handoff, the team taking over runs the end-to-end tests on each change it makes and reads their results, without Rise8. It runs them on a government-furnished Windows machine.
- **Risk.** If they can't, they go back to hours of testing by hand or skip testing. Then each change reaches reporters later or breaks a workflow they rely on.
- **Addressed by.** Epic 34, *Get changes to the product without waiting on manual testing* (34.V2)

**A63 · Every data change can be made with the platform's own tools** · Priority 4
- **Opened** 2026-10-01 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Once units and reportables are kept as data, the product team makes every kind of change to them with Warp Core's own data tools and no code. These changes are adding a reportable, removing a status level, changing a classification and retiring a reportable. Each change still goes out in a release.
- **Risk.** Some change, such as re-marking a classification, still needs code, so it still needs an engineer. A maintainer who doesn't write code can't make it. Epic 33, *See 2 NWS's status now it is released to allies*, in spec.md, was made with a custom Action, partly in code, because the order couldn't wait.
- **Addressed by.** Epic 23, *Keep each unit's list of systems as data, not code* (23.V3)

**A85 · Shared services' release notes run on every network the apps do** · Priority 4
- **Opened** 2026-12-12 · **Severity** 2 · **Uncertainty** 2
- **Assumption.** Shared services' release notes run on NIPR, on SIPR and on JWICS. So What's new in every copy of OSIT and the OPSCAP dashboard can open them.
- **Risk.** They don't run on JWICS. Then the OPSCAP dashboard there has no shared services' release notes to open. Its readers lose What's new until the product owner decides what it opens.
- **Addressed by.** Item 145, *Read each app's release notes in shared services from What's new* (Epic 52)

**A38 · Reporters report a failed status change through the feedback tool** · Priority 3
- **Opened** 2026-09-28 · **Severity** 3 · **Uncertainty** 1
- **Assumption.** When recording a status change fails, the reporter tells the product team through the feedback tool. So faults in recording get fixed, even though nobody monitors recording.
- **Risk.** Reporters work around a failed recording by phone or email without telling anyone. So recording stays broken, no drafts are made, and subscribers don't see the changes.
- **Addressed by.** Epic 30, *Get a failed submission fixed without reporting it* (30.V2)

**A40 · The product team needs the unit and page of each problem** · Priority 2
- **Opened** 2026-09-29 · **Severity** 1 · **Uncertainty** 2
- **Assumption.** The product team cannot find the cause of many problems sent through the feedback tool without knowing which unit and page they came from.
- **Risk.** The feedback tool never records them, so the product team keeps asking reporters, and problems take longer to fix. Or the product team doesn't need them, and we build what nobody uses.
- **Addressed by.** Item 51, *Report a problem with the unit and page it's about*, a probe (Epic 24)
