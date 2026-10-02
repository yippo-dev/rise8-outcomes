# Roadmap — detail

The product team's working roadmap: every epic not yet delivered, in rank order, with the reasons behind each score, its validation cases and its test cases. The plain-English version for S9LA and other government stakeholders is [roadmap.md](roadmap.md), which holds the same epics in the same order. What the product already does is in [spec.md](spec.md), whose glossary defines the terms used here, and the work that decides whether to build each epic, and how, is in [backlog.md](backlog.md). An epic keeps its number for life, so the numbers below are not in sequence, and it moves to spec.md once it is delivered.

## Priority

Score = (Value × Confidence) ÷ Complexity, highest first. Value (1–5) is how far the epic moves the vision in [spec.md](spec.md), and for how many users: an epic that moves none of its parts directly scores low, however useful it is to someone. Confidence (50%, 80% or 100%) is how sure we are of the other two numbers, and stays at 50% while the problem is only our belief. Complexity (1–5) is how hard or risky the epic is to build.

Leadership is exploring handing the product to another team, which would change it only with Warp Core's low-code tools (see [A29](assumptions.md#keeping-the-product-working), *the team taking over uses only low-code tools*). It is likely but not decided, and no date is set. Complexity therefore also counts anything an epic needs beyond those tools, because after a handoff nobody could maintain it. Who maintains the product in the long run, Rise8, another team or the commands themselves, is an open question for leadership, set out in [the options brief](reports/2026-10-05-maintainer-options-brief.md), and the scores below are not yet judged against each option.

**1. Epic 33 — See the status of units released to allies** · Score 3.00
- **Value 3.** The vision's *publish once, reach everyone* and *mission relevant*. Allied stakeholders read the published dataset, but of the two units whose reportables carry the NOFORN caveat they see only the text of the reports each reporter released, without the reportable, its status level or the time of incident. An order now releases one of them to allies, every status change included, so allies see each reportable's current status at once. It reaches only that one unit, because the other stays with the NOFORN caveat, and its reports keep the classification each reporter gave them. Addresses [A44](assumptions.md#who-may-change-and-see-a-units-data), *reporters drop the NOFORN caveat on the released units' reports*, and [A49](assumptions.md#who-may-change-and-see-a-units-data), *allied stakeholders tell the test squad from a real unit*.
- **Confidence 100%.** Allied stakeholders could not see the two units' reportables or status changes, the order names only one of them, the product owner says it covers every status change the unit has recorded, Warp Core markings are known to hide and show them, and the product team has already released other units the same way, with the REL TO FVEY caveat, because they cannot be released with no caveat.
- **Complexity 1.** A change to the classification of one unit's and the test squad's reportables, which Rise8 can make now, with no new feature. Once [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), *Report a new reportable without waiting for a release*, is delivered, a later order is a data change, made with Warp Core's own tools by the product team, or through the form from [Epic 38](#epic-38--add-my-units-reportables-without-the-product-team), *Add my unit's reportables without the product team*, by someone the product owner names.

**2. Epic 23 — Report a new reportable without waiting for a release** · Score 2.00
- **Value 4.** The vision's *self-sustaining* and *mission relevant*. A unit's reportables change less than once a quarter, usually as a batch when it moves to a new command's tactical control, so its reach is small, but each change the product lacks keeps a reportable out of the published dataset, and today each needs an engineer and a release, because what a unit reports is partly in code. Whole units join too: electronic warfare units that CFC is presenting to component commands are joining the product now, each needing its reportables added. Keeping them as data is needed whoever maintains the product, Rise8 included (see [the options brief](reports/2026-10-05-maintainer-options-brief.md)), and it is how [Epic 32](#epic-32--get-status-from-every-unit-my-command-needs), *Get status from every unit my command needs*, adds a unit. Addresses [A29](assumptions.md#keeping-the-product-working), *the team taking over uses only low-code tools*, and [A63](assumptions.md#keeping-the-product-working), *every data change can be made with the platform's own tools*.
- **Confidence 50%.** The product owner has confirmed how often reportables change, but not which changes must reach the product or what a missing one costs (see [Item 62](backlog.md#item-62--what-does-a-reportable-missing-from-the-product-cost), *What does a reportable missing from the product cost?*), and nobody has yet made every kind of change with Warp Core's data tools alone (see A63).
- **Complexity 1.** Units and reportables moved from code into data that Epics 9 and 10, *Show each reportable only to people cleared for it* and *Record a status change*, then read, edited with Warp Core's own data tools, with no new screen. The form for people outside the product team, which could be very hard, is [Epic 38](#epic-38--add-my-units-reportables-without-the-product-team), *Add my unit's reportables without the product team*. Restricted reportables need someone cleared for them (see [A30](assumptions.md#keeping-the-product-working), *the team taking over is cleared for every reportable*).

**3. Epic 26 — Get the problems I report fixed after handoff** · Score 1.33
- **Value 5.** The vision's *self-sustaining*. Every reporter, on every problem, for as long as the product runs after handoff. Without it, [Epic 24](#epic-24--tell-the-team-that-runs-the-product-when-something-is-wrong), *Tell the team that runs the product when something is wrong*, reports problems nobody can fix. Addresses [A35](assumptions.md#keeping-the-product-working), *the product team can learn to fix problems without Rise8*, [A36](assumptions.md#keeping-the-product-working), *every part built with code has an owner after handoff*, [A29](assumptions.md#keeping-the-product-working), *the team taking over uses only low-code tools*, and [A33](assumptions.md#reporting-a-status-change), *a failed publish can be fixed without code*.
- **Confidence 80%.** Leadership is exploring the handoff, and a problem of this kind has already happened: in summer 2026 an update to the shared identity service stopped several units reporting for a day or two, until Rise8 created the groups and permissions it expected, which a team that doesn't write code could not have done (see A36). Whether the product team can learn to fix the rest without Rise8 is still only our belief (see A35). The map and the triage guide pay off whoever maintains the product, Rise8 after months away included (see [the options brief](reports/2026-10-05-maintainer-options-brief.md)), so the number holds though the handoff isn't decided.
- **Complexity 3.** No feature code, but the triage guide needs real problems from Epic 24, access and escalation need agreement from several owners, and the handover period's length rests on A35.

**4. Epic 32 — Get status from every unit my command needs** · Score 1.25
- **Value 5.** The vision's *mission relevant* and *self-sustaining*. Every command, for every unit it needs that doesn't publish yet, and each of those units, which then reports once instead of to every command that asks. Addresses [A42](assumptions.md#keeping-the-product-working), *units can be onboarded without Rise8*.
- **Confidence 50%.** Only our belief until [Item 56](backlog.md#item-56--do-commands-need-status-from-units-that-dont-publish-yet), *Do commands need status from units that don't publish yet?*, meets the commands.
- **Complexity 2.** Adding a unit is a data change once [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), *Report a new reportable without waiting for a release*, is delivered, plus the command with tactical control and its reporters' permissions, so it waits on that epic. Whether someone outside Rise8 can do it rests on A42, and on the form from [Epic 38](#epic-38--add-my-units-reportables-without-the-product-team), *Add my unit's reportables without the product team*, if the product owner names someone outside the product team.

**5. Epic 14 — Get my report published even when publishing fails** · Score 1.00
- **Value 5.** The vision's *publish once, reach everyone* and *up to date*. Every report to every subscriber: a failed report means no subscriber sees the change. Every report is pushed from the private dataset to the published one on SECRET, so it matters even though no command relies on the published reports on TOP SECRET today. The activity dashboard now shows a stop in publishing to a whole network (see [Epic 31](spec.md#epic-31--keep-reports-reaching-my-commands-network), *Keep reports reaching my command's network*, in spec.md), but not one failed report, and nothing retries it. Addresses [A14](assumptions.md#reporting-a-status-change), *a failed publish can be detected and retried*, and [A33](assumptions.md#reporting-a-status-change), *a failed publish can be fixed without code*.
- **Confidence 80%.** Publishing has failed, since data stopped reaching Warp Core Top Secret, and the product team judges it can catch a failed publish in the product and retry it, but nobody has seen how publishing fails in Warp Core Secret (see A14, which [Item 78](backlog.md#item-78--get-my-report-published-after-publishing-fails), *Get my report published after publishing fails*, a probe, answers by recording every attempt), or whether the product team can fix a fault without code (see A33).
- **Complexity 4.** The product team expects catching and retrying a failed publish to be simple, which lowers it from 5, but it still needs notifications with steps a non-engineer can follow, one notification per fault, and exactly-once publishing in submission order, on a platform whose failure behaviour we haven't seen.

**6. Epic 36 — Read why a unit is down, from the source** · Score 1.00
- **Value 4.** The vision's *publish once, reach everyone* and *mission relevant*. Every subscriber that builds on Maven, where the published dataset already reaches and where CSpOC and the combatant commands build their products, including each component command as CFC presents units to it. A component command told us on 30 September 2026 that its products show only that a unit's system is down, and that it learns why second-hand. In a follow-up, its staff said they pull status from many places, including chat, three times a week to brief their commander, and a new operations cell with a small staff said it updates its status page on Maven by hand from each status email, which it can't keep up as its units grow. The published reports already hold why, the mission impact, the actions taken and the ETRO, so if they reach Maven, only the component command's own view is missing. Addresses [A58](assumptions.md#reading-a-units-status), *presented units report once their component command can read them*, [A59](assumptions.md#reading-a-units-status), *a component command builds its own view of the reports*, and [A60](assumptions.md#reading-a-units-status), *readers know what each status level means*.
- **Confidence 50%.** Two staffs at one component command confirmed the problem, but whether the published reports reach Maven, or only each reportable's current status, is unknown until [Item 83](backlog.md#item-83--do-the-published-reports-reach-maven), *Do the published reports reach Maven?*, which deletes the epic if they already do.
- **Complexity 2.** S9LA says the way the product publishes makes sending its data to another instance of Palantir's platform simple, and it adds no field, but each report must keep its classification on Maven (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*, in spec.md), which the product team hasn't checked there.

**7. Epic 24 — Tell the team that runs the product when something is wrong** · Score 1.00
- **Value 2.** The vision's *self-sustaining*, a little. The feedback tool already lets reporters reach the product team, and they used it when submitting broke. What is left, recording the unit and page and showing the reporter what became of each problem, saves the product team a question and the reporter a follow-up. It is also how faults in recording a status change reach the product team, since recording is not monitored (see [Epic 30](spec.md#epic-30--get-a-failed-submission-fixed-without-reporting-it), *Get a failed submission fixed without reporting it*, in spec.md). Addresses [A32](assumptions.md#keeping-the-product-working), *reporters know how to reach the product team*, [A39](assumptions.md#keeping-the-product-working), *the product team sees in-app notifications in time*, [A40](assumptions.md#keeping-the-product-working), *the product team needs the unit and page of each problem*, [A41](assumptions.md#keeping-the-product-working), *reporters need to see what became of a problem*, and [A54](assumptions.md#keeping-the-product-working), *every reporter can send a problem*.
- **Confidence 50%.** Whether the parts left are needed is only our belief (see A40 and A41), What's new already lists what was fixed, and the problem after handoff is unconfirmed. Each part left ships as a probe that learns as it goes: [Item 72](backlog.md#item-72--send-a-problem-whatever-groups-i-hold), *Send a problem whatever groups I hold*, fixes the feedback tool's refusal of at least one signed-in user, [Item 51](backlog.md#item-51--report-a-problem-with-the-unit-and-page-its-about), *Report a problem with the unit and page it's about*, records them and counts how often the product team uses them, and [Item 52](backlog.md#item-52--see-what-became-of-each-problem-i-reported), *See what became of each problem I reported*, ships the reporter's list and counts how often reporters open it.
- **Complexity 1.** The form is built, and what is left is within Warp Core's low-code tools, unless the refusal Item 72 fixes needs more.

**8. Epic 27 — See the drafts I left waiting** · Score 1.00
- **Value 2.** The vision's *up to date*, for the drafts that wait only. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change, and nearly all the wait came before the change was recorded, which this epic doesn't touch (see [A50](assumptions.md#reporting-a-status-change), *the call comes first*, tested for [Epic 20](#epic-20--get-a-draft-from-a-systems-own-status), *Get a draft from a system's own status*). The drafts that wait hours or days may still be reports a command needed sooner (see [A53](assumptions.md#reporting-a-status-change), *the late reports are the ones commands need*), and each leaves stakeholders an old status and a reason to ask the unit for their own copy (see [A37](assumptions.md#reporting-a-status-change), *stakeholders stop asking for their own copy*). Addresses A53.
- **Confidence 50%.** The product owner confirms old drafts sink under newer ones in a list that can be collapsed, and the product's data shows most drafts don't wait. How many do, and whether they wait because they are buried, is only our belief until [Item 63](backlog.md#item-63--see-my-stale-drafts-above-the-list), *See my stale drafts above the list*, a probe, shows them to reporters and counts what happens. Whether commands needed them sooner is 27.V3, once the probe has its list of late reports.
- **Complexity 1.** An oldest-first view of stale drafts and a count on the unit page, with no notifications, which Warp Core's low-code tools give without code and which can be taken down again. That makes it a cheap test of the problem.

**9. Epic 29 — Warn me before I classify a report lower than its reportable** · Score 1.00
- **Value 2.** The vision's *publish once, reach everyone*, a little. A subscriber allowed to see only a report's classification gets its text but not its status change. Only reports classified lower than their reportable, which we believe are rare mistakes.
- **Confidence 50%.** Nobody knows why a report would be classified lower on purpose. [Item 64](backlog.md#item-64--be-warned-before-i-classify-a-report-lower-than-its-reportable), *Be warned before I classify a report lower than its reportable*, a probe, ships the warning and counts those reports before and after it.
- **Complexity 1.** One comparison of two classifications on the draft, and a warning, within Warp Core's low-code tools, which can be taken down again.

**10. Epic 21 — Say why I invalidated a report** · Score 1.00
- **Value 2.** The vision's *publish once, reach everyone*, a little. Only reporters who invalidate a report, which should be rare, and the calls from subscribers it saves them. Addresses [A25](assumptions.md#reporting-a-status-change), *invalidating needs no reason*, and [A55](assumptions.md#reporting-a-status-change), *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** Problem unconfirmed. [Epic 11](spec.md#epic-11--invalidate-a-report-whose-status-change-was-wrong) is live, so [Item 26](backlog.md#item-26--do-subscribers-call-about-invalidated-reports), *Do subscribers call about invalidated reports?*, can count now. Whether watch officers can already tell why (see A25) waits until its delivery starts. It can't start with a probe, because the reason is a new field in the published dataset, which subscribers may build on.
- **Complexity 1.** One required field on the invalid version that Epic 11, *Invalidate a report whose status change was wrong*, already saves and publishes.

**11. Epic 35 — Keep reporting when a behind-the-scenes change goes wrong** · Score 0.53
- **Value 2.** The vision's *self-sustaining*, a little. In 2026 one release of the product broke reporting: notifications to watch officers stopped the reporters in the group they were released to for 7 days, mostly because nobody knew, which the failure notifications and end-to-end tests now catch (see [Epic 30](spec.md#epic-30--get-a-failed-submission-fixed-without-reporting-it), *Get a failed submission fixed without reporting it*, and [Epic 34](spec.md#epic-34--get-changes-to-the-product-without-waiting-on-manual-testing), *Get changes to the product without waiting on manual testing*, in spec.md). A flag would have saved only the time from finding the fault to undoing it. Most planned changes are ones reporters see, which the product team can already switch, or new fields and shared data, which a flag can't hold back, and the two behind the scenes, retrying a failed publish (see [Epic 14](#epic-14--get-my-report-published-even-when-publishing-fails), *Get my report published even when publishing fails*) and drafts from a system's own status (see [Epic 20](#epic-20--get-a-draft-from-a-systems-own-status), *Get a draft from a system's own status*), run with no user to check (see [Item 76](archive/done-items.md#done), *How often would a feature flag have kept a bad change from every reporter?*). Addresses [A56](assumptions.md#keeping-the-product-working), *a feature flag contains a bad change to its group*, and [A57](assumptions.md#keeping-the-product-working), *feature flags cost little to keep*.
- **Confidence 80%.** Counted from the product team's records of the year's faults and the planned changes, not asked of reporters. The product team's proof of concept on recording a status change showed that adding or removing a user switches the change for them at once, but not that a flag contains a change that overloads data or services every user shares (see A56), or what flags cost to keep (see A57).
- **Complexity 3.** A shared check built once and connected to the service that holds each flag's group, a call in each flagged change, and tests of users in and out of the group, failed look-ups, shared systems and switching off. Each flag adds clean-up work, and a shared check built with code needs an owner after handoff (see [A36](assumptions.md#keeping-the-product-working), *every part built with code has an owner after handoff*). Delivery also waits on leadership's decision whether to fund a limited pilot, which the product team recommends against for now.

**12. Epic 18 — Show me how to fix a wrong status change on a draft** · Score 0.50
- **Value 1.** None of the vision directly. Only reporters who get a status change wrong, before submitting, and mistakes still get fixed without it, only more slowly.
- **Confidence 50%.** Problem unconfirmed. [Epic 7](spec.md#epic-7--hold-a-status-change-until-its-confirmed) is live, so [Item 73](backlog.md#item-73--be-told-how-to-fix-a-locked-draft-field), *Be told how to fix a locked draft field*, a probe, ships the guidance and counts requests for help before and after it.
- **Complexity 1.** Guidance and a warning on top of the dismiss and record actions that Epics 7 and 10, *Hold a status change until it's confirmed* and *Record a status change*, already give.

**13. Epic 20 — Get a draft from a system's own status** · Score 0.40
- **Value 4.** The vision's *up to date*. In the product's data from March to July 2026, nearly all the wait between an incident and its published report came before the reporter recorded the status change (see [Item 44](backlog.md#item-44--why-are-reports-submitted-days-to-months-after-the-incident), *Why are reports submitted days to months after the incident?*). For a system that reports its own status, the draft would arrive the moment the change happens, with any report fields its data holds, whatever holds the reporter up. Only systems that report their own status, and it is worth most if their late changes are ones commands needed sooner (see [A53](assumptions.md#reporting-a-status-change), *the late reports are the ones commands need*). Readers want it too: on 30 September 2026 a component command receiving its first units asked for their reporting to be automated from the start, and a former commander called putting OPSCAP and SYSCAP reports together a waste of their time. In a follow-up, the component command's operations cell said a system it believes is working but isn't puts the mission at risk, and that a report days after the change is not acceptable (see A53). Addresses [A12](assumptions.md#reporting-a-status-change), *no system reports its own status*, [A34](assumptions.md#reporting-a-status-change), *systems can be connected without code*, [A47](assumptions.md#reporting-a-status-change), *a system's own data can fill in report fields*, [A50](assumptions.md#reporting-a-status-change), *the call comes first*, [A51](assumptions.md#reporting-a-status-change), *the time of incident is the real one*, [A52](assumptions.md#reporting-a-status-change), *late recording is local*, and A53.
- **Confidence 50%.** We don't know whether any system reports its own status (see A12), where that data is kept or who owns it, what it holds (see A47), or whether it can be connected without code (see A34), so we don't yet know where to start.
- **Complexity 5.** An integration for each system, on data and interfaces we haven't seen and whose owners we don't know, that the product team must keep working after handoff. We can't size it until we know where to start.

**14. Epic 38 — Add my unit's reportables without the product team** · Score 0.38
- **Value 3.** The vision's *self-sustaining*. It takes the product team out of the gate on what units report, so the published dataset can grow without it, but the changes are rare, and it helps only if the product owner names people outside the product team to make them, which is leadership's choice between the options in [the options brief](reports/2026-10-05-maintainer-options-brief.md). Addresses [A62](assumptions.md#keeping-the-product-working), *a safe form can be built with low-code tools*.
- **Confidence 50%.** Only our belief that anyone outside the product team would keep the data (see [Item 86](backlog.md#item-86--who-should-keep-units-and-their-reportables-up-to-date), *Who should keep units and their reportables up to date?*), and the product team's judgement that a form safe enough for them could be very hard (see A62).
- **Complexity 4.** A form with guards on kind, status levels and classification, limited to named people and their units, that must apply Warp Core markings correctly, which the product team expects to be very hard with low-code tools, and whose need rests on a decision leadership hasn't made. It waits on [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), *Report a new reportable without waiting for a release*, for the data it writes.

**15. Epic 13 — Know my report was published** · Score 0.33
- **Value 2.** The vision's *publish once, reach everyone*, a little. Every reporter after every submission, but before it went live few reporters called to check a report or submitted one twice, so it saves few calls or duplicate reports, and what it gives reporters is being sure, from the product, that subscribers see their report. It addresses no open assumption.
- **Confidence 50%.** Only our belief that reporters take publishing on trust and want to be sure, so [Item 74](backlog.md#item-74--see-that-my-report-was-published), *See that my report was published*, a probe, ships the publishing state and asks reporters how sure they are before and after it.
- **Complexity 3.** Reading each report's publishing state back from the published dataset is simple, adds no field to it, and can be taken down again, but the product team judges reading back the time it was published much harder, so that is [Item 82](backlog.md#item-82--see-the-time-my-report-was-published), *See the time my report was published*, built only once the probe confirms the problem. Showing a failed report being retried is left to [Epic 14](#epic-14--get-my-report-published-even-when-publishing-fails), *Get my report published even when publishing fails*, so this epic doesn't wait on [A14](assumptions.md#reporting-a-status-change), *a failed publish can be detected and retried*.

**16. Epic 19 — Link a status change to the change that caused it** · Score 0.33
- **Value 2.** The vision's *mission relevant*, a little. Only a subscriber who needs to see which reports share an incident, perhaps for later analyses. Subscribers haven't asked for it, and watch officers need each reportable's latest status, not the incident. Addresses [A24](assumptions.md#reporting-a-status-change), *a unit may have any number of reportables*, and [A55](assumptions.md#reporting-a-status-change), *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** We don't know who would use the link, or why (see [Item 17](backlog.md#item-17--does-any-subscriber-need-to-see-which-reports-share-an-incident), *Does any subscriber need to see which reports share an incident?*), or whether SYSCAP reportables belong to OPSCAP ones (see A24).
- **Complexity 3.** A link between status changes, published with each report, on a model of reportables that changes if A24 is false.

**17. Epic 37 — See which part of a system is broken** · Score 0.33
- **Value 2.** The vision's *mission relevant*, a little. Only reports of SYSCAP reportables, and one component command has asked for it. The status reason may already name the part. Addresses [A55](assumptions.md#reporting-a-status-change), *a field added on SECRET reaches TOP SECRET*.
- **Confidence 50%.** One reader's request, and we don't know whether status reasons already name the part, or whether other readers need it as its own value (see [Item 84](backlog.md#item-84--do-the-published-reports-say-what-is-broken-and-when-it-will-be-back), *Do the published reports say what is broken and when it will be back?*).
- **Complexity 3.** A list of parts for each SYSCAP reportable, kept only in Secret production because it may be sensitive, an optional report field chosen from it, and a new field in the published dataset, which subscribers may build on and which must reach TOP SECRET (see A55).

**18. Epic 17 — See how long a draft has been waiting** · Score 0.25
- **Value 1.** None of the vision directly. It helps the reporter time the call to the command with tactical control, which goes by phone, not through the published dataset, so the dataset gets neither more up to date nor further-reaching. And if reporters record a status change only after that call, as we believe (see [A50](assumptions.md#reporting-a-status-change), *the call comes first*), no draft exists while they time it, so it helps nobody. Addresses A50.
- **Confidence 50%.** Problem unconfirmed. The reporting instruction sets a waiting period for some reportables, but reports are submitted long after it ends, so showing the time left in it would help nobody.
- **Complexity 2.** One elapsed time per draft from the product's clock, but keeping it up to date without a reload may need a custom widget beyond the low-code tools.

---

## Epic 33 — See the status of units released to allies

**As a** watch officer at an allied stakeholder, **I want** the status changes of units released to allies shown to me in the published dataset, **so that** I read their status in my own products like every other subscriber.

**Problem**
Every reportable of two units was classified SECRET with the NOFORN caveat, so their status changes carried it too, and allied stakeholders reading the published dataset could not see them. Each report keeps the classification its reporter gave it, so where a reporter released it, an allied stakeholder could read the report's fields but not which reportable had changed, its status level or the time of incident (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*, in spec.md, whose case 9.3 shows a report classified lower than its reportable). An order now directs that one of the two units be released to allies. The other is not released, and stays the only unit with the NOFORN caveat. The released unit cannot be released with no caveat, so it is classified SECRET with the REL TO FVEY caveat, as the product team did before for other units whose status changes allies could not see. The order covers every status change the released unit has recorded, earlier ones included, but not their reports, which keep the classification each reporter gave them. Reporters cannot change a reportable's classification, so the product team has to.

**Output**
- The product team changes every reportable of the units the order names from SECRET with the NOFORN caveat to SECRET with the REL TO FVEY caveat, which releases them to allied stakeholders. No other real unit's reportables change: the unit the order leaves out keeps the NOFORN caveat, and every other one already has the REL TO FVEY caveat.
- The product team changes the test squad's reportables the same way, so it matches the released unit, and a problem an allied stakeholder has with a unit's status can be replicated on it. Nothing else about the test squad changes (see [A49](assumptions.md#who-may-change-and-see-a-units-data), *allied stakeholders tell the test squad from a real unit*).
- Every status change of those reportables takes the new classification, those recorded before the change included, since a status change has its reportable's classification (see [Epic 10](spec.md#epic-10--record-a-status-change), *Record a status change*, in spec.md).
- Reports are untouched. Each keeps the classification its reporter gave it, and every version is unchanged, so an ally sees an earlier report's fields only if its reporter classified it with the REL TO FVEY caveat.
- Reporters set each new report's classification as before. An allied stakeholder sees a report's fields only when the report is classified SECRET with the REL TO FVEY caveat (see [A44](assumptions.md#who-may-change-and-see-a-units-data), *reporters drop the NOFORN caveat on the released units' reports*).
- Each published report keeps its own classification and its status change's, so the released units' reports that still carry the NOFORN caveat can be counted.

**User outcome**
The allied watch officer reads the released unit's status changes in their own products from the published dataset, instead of report text with no reportable, status level or time of incident.

**Impact**
Allied stakeholders act on the same reports as every other subscriber, so the released unit publishes once to them too.

**Validation signal**

**33.V1 · Outcome reached**
- **Given:** Watch officers at the allied stakeholders who could not see the released unit's status changes, named by the product owner
- **When:** Over the sample period after the change, we ask them how they got each of the released unit's status changes
- **Then:** They read them in their own products from the published dataset
- **If not:** Ask them what still stops them, and change the epic

**33.V2 · A44**
- **Given:** The released unit's reports published since the change, from the product's data (see case 33.1)
- **When:** Over the sample period, we count those whose report classification still carries the NOFORN caveat
- **Then:** None does. Close A44 as confirmed
- **If not:** Close A44 as disproved, and ask the product owner whether [Epic 29](#epic-29--warn-me-before-i-classify-a-report-lower-than-its-reportable), *Warn me before I classify a report lower than its reportable*, should also warn when a report is classified higher than its reportable

**33.V3 · A49**
- **Given:** The watch officers from 33.V1
- **When:** Over the sample period after the change, we ask them whether the test squad has shown up in their products as a unit
- **Then:** It hasn't, or they knew it was not a real unit. Close A49 as confirmed
- **If not:** Close A49 as disproved, and ask the product owner whether the test squad goes back to the NOFORN caveat

Tested by discovery items: none. [Item 57](archive/done-items.md#done), *Does the order release what the two units reported before it?*, is done: the order covers every status change, earlier ones included, and leaves reports as they are. It has no *Problem is real* item: allied stakeholders could not see the two units' reportables or status changes, and the order to release one of them confirms the problem for it, so 33.V1 measures the outcome directly, without a baseline.

**Test cases**

**33.1 · Success**
- **Given:** Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A
- **When:** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat
- **Then:** A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's

**33.3 · Failure**
- **Given:** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When:** The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset
- **Then:** They see System 1 and its status change, but not the report fields

**33.4 · In progress**
- **Given:** A draft for Unit A's System 1 was recorded before the change
- **When:** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat
- **Then:** Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields

**33.5 · Empty**
- **Given:** Unit A's System 2 has never had a status change
- **When:** The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset
- **Then:** There is no status change or report of System 2 for them to see

**33.6 · Success**
- **Given:** Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat
- **When:** The product team changes System 1 to SECRET with the REL TO FVEY caveat
- **Then:** Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's current status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields

**33.7 · Success**
- **Given:** The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When:** The product team changes System 9 to SECRET with the REL TO FVEY caveat
- **Then:** System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team

**33.8 · Success**
- **Given:** Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B
- **When:** The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat
- **Then:** System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees neither System 3 nor its status changes

---

## Epic 23 — Report a new reportable without waiting for a release

**As a** unit reporter, **I want** a reportable my unit gains, or a change to the status levels a reportable allows, to be in the product as soon as it is real, **so that** I report it through the product instead of by phone or email.

**Problem**
A unit's reportables change over time: it takes on a new system, retires one, or the command with tactical control of the unit changes the status levels a reportable allows. The product owner receives such a request less than once a quarter, usually as a batch when a unit moves to a new command's tactical control, because each command has its own levels. Each change has taken the product team a few days to reach the product, because what a unit reports is set partly in the product's code, so every change needs an engineer and a release. Until it is made, the reporter cannot report the new reportable through the product and reports it the old way, and subscribers reading the published dataset don't find it there. Whoever maintains the product, a change that needs code waits longest, and if the product is handed to a team that doesn't write code (see [A29](assumptions.md#keeping-the-product-working), *the team taking over uses only low-code tools*), it could wait until an engineer is found. A restricted reportable also needs someone cleared for its classification to add it (see [A30](assumptions.md#keeping-the-product-working), *the team taking over is cleared for every reportable*). The changes are rare, but we haven't confirmed with the product owner or users which of them must reach the product, or what a missing reportable costs in the meantime.

**Output**
- Units, their reportables, and each reportable's kind (OPSCAP or SYSCAP), status levels and classification are kept as data in Warp Core Secret, not in code. The real status levels are classified and are entered only in Secret production.
- The product team adds, changes and retires them with Warp Core's own data tools, with no code change or release. Only the product team holds edit rights on the data. A form through which people the product owner names outside the product team make the same changes is [Epic 38](#epic-38--add-my-units-reportables-without-the-product-team), *Add my unit's reportables without the product team*.
- The data refuses a reportable without a kind, status levels or classification.
- A retired reportable is no longer offered for new status changes. Its reports stay in the history and the published dataset.

**User outcome**
The reporter reports a new reportable through the product from the day it is added, instead of reporting it the old way until the product catches up.

**Impact**
The product keeps matching the units it serves, whoever maintains it, so the published dataset stays the one place subscribers find unit status.

**Validation signal**

**23.V1 · Outcome reached**
- **Given:** The baseline from [Item 62](backlog.md#item-62--what-does-a-reportable-missing-from-the-product-cost), *What does a reportable missing from the product cost?*, and the reportables added as data
- **When:** After launch, over the sample period, we ask reporters whether they reported any reportable outside the product because the product did not have it yet
- **Then:** Fewer were than in the baseline, and none of the changes the product owner says must reach the product
- **If not:** Ask the product team what slowed the change, and change the epic

**23.V2 · A29, *the team taking over uses only low-code tools***
- **Given:** The team taking over, once the product owner names it, before handoff
- **When:** They add a reportable to the test squad with Warp Core's own data tools and their own permissions
- **Then:** They add it without code or help. Close A29 as confirmed
- **If not:** Close A29 as disproved, and give them the permissions or tools they lack before handoff (see [Epic 26](#epic-26--get-the-problems-i-report-fixed-after-handoff), *Get the problems I report fixed after handoff*), or the form from Epic 38

**23.V3 · [A63](assumptions.md#keeping-the-product-working), *every data change can be made with the platform's own tools***
- **Given:** The product team and the test squad, once units and reportables are data
- **When:** They make one change of each kind on the test squad with Warp Core's own data tools: add a reportable, remove a status level, change a classification, and retire a reportable
- **Then:** Every change is made without code or a release. Close A63 as confirmed
- **If not:** Close A63 as disproved, and move whatever still needs code into data under this epic's Output

Tested by a discovery item in [backlog.md](backlog.md): Item 62 (Problem is real). A30, *the team taking over is cleared for every reportable*, is answered for Epic 26, *Get the problems I report fixed after handoff*, by [Item 41](backlog.md#item-41--is-the-team-taking-over-cleared-for-every-reportable), *Is the team taking over cleared for every reportable?*

**Test cases**

**23.1 · Success**
- **Given:** Unit A gains System 4, which allows FMC and NMC
- **When:** The product team adds System 4 to Unit A as SYSCAP, with its status levels and classification, in the data, and the reporter then records a status change
- **Then:** System 4 is offered, with only FMC and NMC, with no release in between

**23.2 · Success**
- **Given:** System 1 no longer allows PMC
- **When:** The product team removes PMC from System 1 in the data
- **Then:** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**23.3 · Failure**
- **Given:** A reportable for Unit A without a kind, status levels or classification (one case each)
- **When:** The product team saves it in the data
- **Then:** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**23.4 · Failure**
- **Given:** A user who is not on the product team
- **When:** They try to change Unit A's reportables in the data
- **Then:** The change is refused, and Unit A's page is unchanged

**23.5 · In progress**
- **Given:** The reporter has a draft for System 1 waiting
- **When:** The product team adds System 4 to Unit A
- **Then:** The draft is unchanged, and System 4 is offered for the next status change

**23.6 · Reverted**
- **Given:** System 4 has published reports
- **When:** The product team retires it
- **Then:** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**23.7 · Empty**
- **Given:** Unit B has no reportables
- **When:** The product team opens Unit B in the data
- **Then:** Unit B holds no reportables, and its page lists none
---

## Epic 26 — Get the problems I report fixed after handoff

**As a** unit reporter, **I want** the problems I report to be fixed by the team that runs the product after handoff, **so that** I keep reporting status through the product instead of going back to phone and email.

**Problem**
If leadership hands the product to another team, as it is exploring, a problem a reporter reports (see [Epic 24](#epic-24--tell-the-team-that-runs-the-product-when-something-is-wrong), *Tell the team that runs the product when something is wrong*) reaches a product team that did not build the product and does not write code (see [A29](assumptions.md#keeping-the-product-working), *the team taking over uses only low-code tools*). If they don't know what the product is made of, how to find a problem's cause, what they must never change, or who fixes what they can't, the problem stays open. The reporter works around it by phone and email, and stops trusting the product. Some parts of the product may have nobody to fix them once Rise8 leaves (see [A36](assumptions.md#keeping-the-product-working), *every part built with code has an owner after handoff*). We believe this, but haven't confirmed it (see [A35](assumptions.md#keeping-the-product-working), *the product team can learn to fix problems without Rise8*).

**Output**
- A map of the product, kept in Warp Core Secret next to it. For everything a reporter sees on a unit page, it shows the Warp Core resource behind it and what that resource does.
- A triage guide, linked from every problem notification (see Epic 24). For each kind of problem reporters send, it gives the likely cause, where to look and the fix. It also says what must never be changed: a submitted version, a field of the published dataset (see *Published dataset* in the spec.md glossary), or a reportable's classification without an order to change it (see [Epic 33](#epic-33--see-the-status-of-units-released-to-allies), *See the status of units released to allies*).
- An escalation list naming who fixes each thing the product team cannot: the platform owners, the owners of the shared identity service, and whoever owns each part built with code.
- The product team's access, in place before handoff: edit rights on the product, markings for every reportable's classification (see [A30](assumptions.md#keeping-the-product-working), *the team taking over is cleared for every reportable*), and the problem, failed-submission and publishing-fault notifications (see [Epic 30](spec.md#epic-30--get-a-failed-submission-fixed-without-reporting-it), *Get a failed submission fixed without reporting it*, in spec.md, and [Epic 14](#epic-14--get-my-report-published-even-when-publishing-fails), *Get my report published even when publishing fails*).
- A handover period in which Rise8 and the product team fix reported problems together, until the product team fixes each kind on its own. Each fix is recorded on its problem with when it was fixed and whether the product team could have made it alone, and a problem whose fix is undone shows as open again.

**User outcome**
The reporter's problems keep getting fixed after handoff, so they keep reporting status through the product instead of going back to phone and email.

**Impact**
The product outlives Rise8's part in it. Units keep publishing once, and commands keep one source of unit status.

**Validation signal**

**26.V1 · Problem is real**
- **Given:** The problems reported during the handover period (see Epic 24)
- **When:** We count those the product team could not fix without Rise8, and why (see case 26.4)
- **Then:** Some needed Rise8
- **If not:** Shorten the handover period, and rescore the epic

**26.V2 · Outcome reached**
- **Given:** Each problem's reported and fixed times (see Epic 24 and case 26.4), and reporters' count of reports sent by phone or email because the product went wrong, before handoff
- **When:** After handoff, over the sample period, we measure both again
- **Then:** The time from reported to fixed stays within the target the product owner sets, and reports by phone or email do not rise
- **If not:** Extend the handover period for the kinds of problem that miss the target

**26.V3 · A35**
- **Given:** The fixes recorded during the handover period (see case 26.4)
- **When:** At the end of the handover period, we check each kind of problem
- **Then:** The product team fixed every kind on its own at least once. Close A35 as confirmed
- **If not:** Close A35 as disproved, and extend the handover period or name an owner for the kinds they cannot fix

**26.V4 · A29**
- **Given:** The product team, during the handover period
- **When:** They make one change in each part of the product the map shows, alone, with Warp Core's low-code tools and their own permissions
- **Then:** Every change is made without code or help. Close A29 as confirmed
- **If not:** Close A29 as disproved, and add the missing permissions to their access or name an owner in the escalation list

**26.V5 · [A33](assumptions.md#reporting-a-status-change), *a failed publish can be fixed without code***
- **Given:** A publishing fault staged during the handover period
- **When:** The product team fixes it from the notification's steps, with Warp Core's own tools
- **Then:** They fix it without code or Rise8. Close A33 as confirmed
- **If not:** Close A33 as disproved, and name who fixes publishing faults in the escalation list

Tested by discovery items in [backlog.md](backlog.md): [Item 43](backlog.md#item-43--does-every-part-built-with-code-have-an-owner-after-handoff), *Does every part built with code have an owner after handoff?* (A36), [Item 41](backlog.md#item-41--is-the-team-taking-over-cleared-for-every-reportable), *Is the team taking over cleared for every reportable?* (A30).

**Test cases**

**26.1 · Success**
- **Given:** After handoff, a reporter reports "System 4 is missing"
- **When:** The product team follows the triage guide from the notification
- **Then:** They add System 4 as data, with Warp Core's own data tools (see [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), *Report a new reportable without waiting for a release*), and mark the problem fixed, without Rise8. The reporter sees it fixed

**26.2 · Failure**
- **Given:** A reported problem is a permission the shared identity service refuses
- **When:** The product team looks it up in the triage guide
- **Then:** The guide names the identity service's owners to pass it to, and the problem stays open until they fix it

**26.3 · Failure**
- **Given:** The quickest fix for a problem would change a submitted version or a field of the published dataset
- **When:** The product team checks the triage guide
- **Then:** The guide says not to, and gives the safe fix instead, such as a correction, an invalidation or a new field

**26.4 · In progress**
- **Given:** During the handover period, a reporter reports a problem
- **When:** Rise8 and the product team fix it together
- **Then:** The fix is recorded with when it was fixed and whether the product team could have made it alone, and the triage guide gains an entry if it had none

**26.5 · Reverted**
- **Given:** The product team's fix breaks Unit A's page
- **When:** They undo it from the change history in Warp Core
- **Then:** Unit A's page is as it was before the fix, and the problem shows as open again

**26.6 · Empty**
- **Given:** A problem of a kind the triage guide has no entry for
- **When:** The product team looks it up
- **Then:** The guide names who to pass unknown problems to, and the team adds an entry once it is fixed

**26.7 · Success**
- **Given:** Unit A's page shows its reportables, its drafts and the feedback tool
- **When:** The product team looks each of them up in the map
- **Then:** Each has an entry naming the Warp Core resource behind it and what that resource does

**26.8 · Success**
- **Given:** The product owner has named Team B to take over the product, and Team B is cleared for every classification of Unit A's reportables
- **When:** Before handoff, each member of Team B opens Unit A's page, and a reporter sends a problem and a submission fails
- **Then:** Each member can edit the product, sees every reportable of Unit A, and receives the problem notification and the failed-submission notification

---

## Epic 32 — Get status from every unit my command needs

**As a** watch officer, **I want** every unit my command needs status from to publish it to the published dataset, **so that** I read their status in my command's products instead of calling each unit.

**Problem**
Only the units that use the product publish their status. For every other unit a command depends on, the watch officer still gets status by phone, chat or email, so their command's products show only part of the picture, and each of those units is asked for its status by every command that needs it. Today the product team adds each unit, which doesn't grow with the number of units and doesn't outlast Rise8's part in the product (see [A42](assumptions.md#keeping-the-product-working), *units can be onboarded without Rise8*). We believe commands need status from units that don't publish yet, but haven't confirmed it with them.

**Output**
- A new unit is added to the product with its reportables as data (see [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), *Report a new reportable without waiting for a release*), with no code change or release: by the product team with Warp Core's own data tools, or by someone the product owner names through the form from [Epic 38](#epic-38--add-my-units-reportables-without-the-product-team), *Add my unit's reportables without the product team*, so that adding a unit never waits on an engineer, whoever maintains the product.
- The same data records the command with tactical control of the new unit, which the activity dashboard needs to roll its activity up to the command (see [Epic 31](spec.md#epic-31--keep-reports-reaching-my-commands-network), *Keep reports reaching my command's network*, in spec.md). It is classified, and is entered only in production.
- The new unit's reporters get unit permission from the shared identity service, as every reporter does (see [Epic 6](spec.md#epic-6--change-only-the-units-i-have-permission-for), *Change only the units I have permission for*, in spec.md).
- A unit that stops reporting through the product is retired. It is no longer offered for new status changes, and its reports stay in its history and in the published dataset.

**User outcome**
The watch officer reads the status of every unit their command needs in their command's products, instead of calling the units that don't publish.

**Impact**
The published dataset grows with the units commands need, without Rise8, into the enterprise's source of unit status.

**Validation signal**

**32.V1 · Outcome reached**
- **Given:** The baseline from [Item 56](backlog.md#item-56--do-commands-need-status-from-units-that-dont-publish-yet), *Do commands need status from units that don't publish yet?*
- **When:** After launch, over the sample period, we check in the published dataset which of the units the commands named publish, and ask the same watch officers how they get those units' status
- **Then:** Every named unit publishes, and the watch officers get its status from their products instead of calling it
- **If not:** Ask the watch officers and the units what still stops them, and change the epic

**32.V2 · A42**
- **Given:** The units added after launch, and the people the product owner named to add them
- **When:** After each unit is added, we ask whoever added it whether they needed Rise8, and the unit's reporters whether they needed Rise8 to submit their first report
- **Then:** Neither did. Close A42 as confirmed
- **If not:** Close A42 as disproved, and add to the epic what they needed from Rise8, such as a guide for a new unit's reporters

Tested by a discovery item in [backlog.md](backlog.md): Item 56 (Problem is real).

**Test cases**

**32.1 · Success**
- **Given:** Unit C is not in the product. Command 1 has tactical control of it, and it has System 5, which allows FMC and NMC
- **When:** The product team, or someone the product owner named, adds Unit C with System 5 and Command 1, and a reporter with unit permission for Unit C records and submits a status change of System 5
- **Then:** The report appears in the published dataset, and each network's activity dashboard shows Unit C's activity under Command 1

**32.2 · Failure**
- **Given:** A user who is neither on the product team nor named by the product owner
- **When:** They try to add a unit, in the data or through the form
- **Then:** No change is offered, and a unit added anyway is refused

**32.3 · In progress**
- **Given:** Unit C has been added, and a user has no unit permission for it yet
- **When:** They open Unit C's page
- **Then:** The page is read-only, and says they have no unit permission and how to request it from the identity service

**32.4 · Empty**
- **Given:** Unit C has been added with no reportables
- **When:** A reporter with unit permission for Unit C opens its page
- **Then:** No reportables are listed, and no status change can be recorded

**32.5 · Reverted**
- **Given:** Unit C has published reports, and it stops reporting through the product
- **When:** The product team, or someone the product owner named, retires Unit C
- **Then:** Unit C is no longer offered for new status changes. Its reports stay in its history and in the published dataset

---

## Epic 14 — Get my report published even when publishing fails

**As a** unit reporter, **I want** the product to keep trying to publish my report if publishing fails, and to get it fixed if it keeps failing, **so that** my report still reaches every subscriber without my submitting it again.

**Problem**
A submitted report is saved in the private dataset and then published to the published dataset. If publishing fails, the reporter has no way to know it or fix it, so subscribers may never see the change. Publishing has failed: data stopped reaching Warp Core Top Secret, and the activity dashboard caught it (see [Epic 31](spec.md#epic-31--keep-reports-reaching-my-commands-network), *Keep reports reaching my command's network*, in spec.md). The dashboard shows a stop on a whole network, but not one report that failed, and nothing retries it. The product team expects to catch a failed publish in the product and retry it, but hasn't yet seen how publishing fails in Warp Core Secret (see [A14](assumptions.md#reporting-a-status-change), *a failed publish can be detected and retried*). After handoff, the product team fixing it will not write code (see [A33](assumptions.md#reporting-a-status-change), *a failed publish can be fixed without code*).

**Output**
- If a submitted report cannot be published because of a fault that can clear on its own, such as a timeout or the platform being unavailable, the product retries on the reporter's behalf, waiting longer before each retry. The report stays in the private dataset and is never lost.
- Each version is published once, by its identity, so a retry never adds a second copy of a version that was published before its attempt reported a failure.
- If retrying still fails after a set number of retries, or the fault is one retrying cannot clear, such as a report the published dataset refuses, the product team is notified with the report, the failure and the steps to fix it in Warp Core's own tools, so they can get the report to subscribers as soon as possible. A fault that retrying cannot clear is not retried.
- After the product team is notified, the product keeps retrying a fault that can clear on its own, less often, so a fault that clears needs nobody to fix it.
- A fault that fails several reports sends the product team one notification listing them, and a reminder at a set interval while it lasts, not one notification per report.
- The private dataset records every attempt to publish a report: its version, the attempt number, the time and the error, so the product team can see what failed and how often.
- Reports for the same reportable are published in the order they were submitted, so a retried report never replaces a later one.
- While a report is being retried, the reporter sees it as "Not published yet", and that it is being retried, where [Epic 13](#epic-13--know-my-report-was-published), *Know my report was published*, shows its publishing state.

**User outcome**
The reporter submits once and returns to the incident, even when publishing fails. They don't re-submit or fall back to email, chat or phone.

**Impact**
A publishing fault doesn't stop a status change reaching subscribers, and it is fixed sooner.

**Validation signal**

**14.V1 · Outcome reached**
- **Given:** The published dataset and reporters
- **When:** After launch, over the sample period, we count the reports submitted twice for the same status change, and ask reporters whether they sent a report another way because publishing failed
- **Then:** None was re-submitted or sent another way because publishing failed
- **If not:** Ask reporters why, and change the epic

**14.V2 · A33**
- **Given:** A publishing fault staged during the handover period
- **When:** The product team fixes it from the notification's steps, with Warp Core's own tools
- **Then:** They fix it without code or Rise8. Close A33 as confirmed
- **If not:** Close A33 as disproved, and name who fixes publishing faults after handoff (see [Epic 26](#epic-26--get-the-problems-i-report-fixed-after-handoff), *Get the problems I report fixed after handoff*)

Tested in [backlog.md](backlog.md) by [Item 78](backlog.md#item-78--get-my-report-published-after-publishing-fails), *Get my report published after publishing fails*, a probe that ships the retry and records every attempt (A14). [Item 25](archive/done-items.md#done), *Does publishing fail often enough to handle?* (Problem is real), is done: publishing to Warp Core Top Secret has failed.

**Test cases**

**14.1 · Success**
- **Given:** Publishing Unit A's report fails once
- **When:** The product retries
- **Then:** The report appears in the published dataset exactly once. The reporter does nothing

**14.2 · Failure**
- **Given:** Publishing Unit A's report keeps failing
- **When:** Retrying does not succeed
- **Then:** The product team is notified with the report, the failure and the steps to fix it. The report stays in the private dataset

**14.3 · In progress**
- **Given:** Unit A's report is being retried
- **When:** A subscriber reads the published dataset
- **Then:** The report is not there yet, and Unit A's last published report is still shown

**14.4 · In progress**
- **Given:** An earlier report for System 1 is being retried
- **When:** A later report for System 1 is submitted
- **Then:** Both are published in the order they were submitted, and the later one stays the latest

**14.5 · Success**
- **Given:** The product team has fixed a publishing fault
- **When:** Publishing resumes
- **Then:** Every waiting report appears in the published dataset exactly once, in submission order

**14.6 · Empty**
- **Given:** Every report has been published
- **When:** No publish fails
- **Then:** The product team gets no notification

**14.7 · Failure**
- **Given:** Publishing Unit A's report has failed, and the product is retrying it
- **When:** The reporter views the report
- **Then:** It shows "Not published yet" and that it is being retried

**14.8 · In progress**
- **Given:** Publishing Unit A's report has failed twice
- **When:** The product retries a third time
- **Then:** The private dataset holds a record of each of the three attempts, with the report's version, the attempt number, its time and its error

**14.9 · Failure**
- **Given:** Publishing Unit A's report fails with a fault retrying cannot clear, such as a report the published dataset refuses
- **When:** The product handles the failure
- **Then:** It does not retry. The product team is notified at once with the report, the failure and the steps to fix it. The report stays in the private dataset

**14.10 · Failure**
- **Given:** One publishing fault fails the reports of Unit A and Unit B
- **When:** Retrying still fails after the set number of retries
- **Then:** The product team gets one notification listing both reports, then a reminder at the set interval while the fault lasts, not a notification per report

**14.11 · Success**
- **Given:** Publishing Unit A's report kept failing, and the product team has been notified
- **When:** The fault clears without anyone fixing it
- **Then:** The product's next retry publishes the report exactly once

---

## Epic 36 — Read why a unit is down, from the source

**As a** watch officer at a component command, **I want** every published report to reach Maven with its report fields and earlier versions, beside each reportable's current status, **so that** my command's products can show why a unit's reportable is down, when it will be back and what is being done, from the unit's own report.

**Problem**
A component command's products show that a unit's reportable is down, but not why. To find out, the watch officer relies on CSpOC or other second-hand reporting, or on status scraped from other commands' pages, which may be out of date or disagree with what the unit reported. A component command told us this on 30 September 2026, and said it would rather read the status from the source. Its staff pull unit status from many places, including chat, three times a week to brief their commander, and a new operations cell with a small staff updates its status page on Maven by hand from each status email. A reader who sees only a status level, or the colour their own products give it, may also not know what it means, since each command with tactical control sets its own status levels (see [A60](assumptions.md#reading-a-units-status), *readers know what each status level means*). The published reports already hold why a reportable is at its status, what that means for the mission, what the unit is doing about it and the ETRO, with every earlier version. Maven, where the combatant commands and their component commands build their products, already receives the published dataset, but we don't know whether it receives the published reports or only the published reportables with their current status (see [Item 83](backlog.md#item-83--do-the-published-reports-reach-maven), *Do the published reports reach Maven?*, in backlog.md). The units being presented to the component command also want to know it can read what it needs before they report through the product (see [A58](assumptions.md#reading-a-units-status), *presented units report once their component command can read them*).

**Output**
- The product sends the published reports to Maven, every version of every report with its report fields and the latest version marked, beside the published reportables, with the same fields as in Warp Core Secret. No field is added, renamed or removed.
- Each report reaches Maven with its own classification and its status change's, and Maven shows a reportable, its status changes and each report only to users allowed to see them, as on Warp Core Secret (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*, in spec.md).
- Going from a reportable's status to its report and earlier versions, in a component command's own products, is theirs to build (see *What subscribers build* in spec.md, and [A59](assumptions.md#reading-a-units-status), *a component command builds its own view of the reports*).

**User outcome**
The watch officer learns why a unit's reportable is down, and when it will be back, from the unit's report in their command's products, instead of from second-hand reporting or other commands' pages.

**Impact**
Component commands plan and task on the unit's own account of its status, the same one every other subscriber reads, so the published dataset becomes their source of unit status too.

**Validation signal**

**36.V1 · Outcome reached**
- **Given:** The baseline from Item 83: where the component command's products got unit status and its reasons before launch, from the pages its staff shared
- **When:** After launch, over the sample period, we ask its watch officers where they learned why each unit's reportable was down, and check its products' sources again
- **Then:** They learned it from the published reports, not from second-hand reporting or other commands' pages
- **If not:** Ask them what the published reports leave out, and add an epic to the roadmap for it, or rescore [Epic 37](#epic-37--see-which-part-of-a-system-is-broken), *See which part of a system is broken*

**36.V2 · A58**
- **Given:** The units being presented to the component command, named by the product owner, and their reports in the published dataset
- **When:** Over the sample period after launch, we count each unit's reports in the published dataset, and ask its reporters whether they sent its status any other way
- **Then:** Each unit reports its status through the product. Close A58 as confirmed
- **If not:** Close A58 as disproved, ask the units what else their component command needs before they switch, and rescore the epic

Tested by a discovery item in [backlog.md](backlog.md): Item 83 (Problem is real, A59, A60).

**Test cases**

**36.1 · Success**
- **Given:** Unit A has published a report for System 1 at NMC with every required report field
- **When:** A subscriber on Maven reads the published dataset
- **Then:** They see System 1 at NMC, and the report with its status reason, mission impact, actions taken, ETRO and submission time, the same as on Warp Core Secret

**36.2 · Success**
- **Given:** A report of Unit A has been corrected twice
- **When:** A subscriber on Maven reads it
- **Then:** All three versions are there in order, and the latest is marked as the one subscribers see

**36.3 · Success**
- **Given:** One of Unit A's reports for System 1 has been invalidated
- **When:** A subscriber on Maven reads the published dataset
- **Then:** The report is there, marked invalid, and System 1's current status comes from its remaining valid reports

**36.4 · Failure**
- **Given:** A user on Maven is not allowed to see System 3's classification, and System 3's reports have its classification
- **When:** They read the published dataset on Maven
- **Then:** System 3, its status changes and its reports are not shown

**36.5 · Failure**
- **Given:** A report for System 3 is classified lower than System 3, and a user on Maven is allowed to see only the report's classification
- **When:** They read the published dataset on Maven
- **Then:** They see its report fields but not System 3 or its status change

**36.6 · In progress**
- **Given:** Unit A has a draft for System 2 waiting
- **When:** A subscriber on Maven reads the published dataset
- **Then:** Nothing of the draft is there, and System 2's current status comes from its last published report

**36.7 · Empty**
- **Given:** Unit B has never reported
- **When:** A subscriber on Maven reads Unit B's reports
- **Then:** They find none, and no error

---

## Epic 24 — Tell the team that runs the product when something is wrong

**As a** unit reporter, **I want** to tell the team that runs the product about a problem from the page where I found it, **so that** it reaches the people who can fix it without my finding out who to call.

**Problem**
When the product goes wrong, for example a reportable is missing or recording a status change fails, the reporter has to tell someone who can fix it. The feedback tool on every unit page already lets them tell the product team, and reporters have used it. But it doesn't record which unit or page they were on. It notifies the product team only in the product, where a problem can wait until someone looks: when submitting broke, the reporters' problems waited several days, because only one person with access to Warp Core Secret checked it, two days a week. More of the product team is getting access (see [A39](assumptions.md#keeping-the-product-working), *the product team sees in-app notifications in time*). It also refuses at least one signed-in user, with the message "The values for these parameters are invalid: Group", which doesn't say what to change, and we don't know whether it refuses reporters too (see [A54](assumptions.md#keeping-the-product-working), *every reporter can send a problem*). And the reporter can't see whether their problem was fixed, except where What's new lists the fix. We believe the product team needs the unit and page (see [A40](assumptions.md#keeping-the-product-working), *the product team needs the unit and page of each problem*), and that reporters need to see what became of a problem (see [A41](assumptions.md#keeping-the-product-working), *reporters need to see what became of a problem*). After handoff, the people they knew at Rise8 are gone, and they may not know who the new product team is (see [A32](assumptions.md#keeping-the-product-working), *reporters know how to reach the product team*). They report status by phone or email instead, and the problem stays unfixed. We believe this, but haven't confirmed it with users.

**Output**
- Every unit page offers the feedback tool's "Report Issue". Every signed-in reporter can send a problem, whatever groups they hold in the shared identity service. The reporter describes the problem, and the product records it with the unit, the page, the reporter and the time, and notifies the product team.
- The reporter sees each problem they reported, and whether it is open, fixed or withdrawn. Each time a reporter opens their list of problems, the product records it with the reporter and the time.
- Reporting a problem never changes the unit's data, and needs no unit permission.

**User outcome**
The reporter reports a problem with the product from inside it, and keeps reporting status through it, instead of hunting for someone to call.

**Impact**
Problems reach the product team after handoff, instead of being lost or reaching people who have left. Getting them fixed is [Epic 26](#epic-26--get-the-problems-i-report-fixed-after-handoff), *Get the problems I report fixed after handoff*.

**Validation signal**

**24.V1 · Problem is real**
- **Given:** Rise8 and the program office, after handoff
- **When:** Over the sample period, we count the calls and messages about the product that reach them instead of the product team
- **Then:** Some do. The count is the baseline for 24.V2
- **If not:** Delete the epic

**24.V2 · Outcome reached**
- **Given:** The baseline from 24.V1
- **When:** After launch, over the sample period, we count the problems reported through the product and the calls and messages that reach Rise8 or the program office, and ask reporters how many status reports went by phone or email because the product went wrong
- **Then:** Problems arrive through the product, calls and messages fall below the baseline, and fewer reports go by phone or email
- **If not:** Ask reporters why they didn't use the form, and change the epic

**24.V3 · A32**
- **Given:** Reporters at each unit, after handoff
- **When:** We ask who runs the product and how to reach them
- **Then:** They name the product team and how to reach it. Close A32 as confirmed, and rescore the epic
- **If not:** Close A32 as disproved, and rescore the epic

**24.V4 · A39, *the product team sees in-app notifications in time***
- **Given:** The feedback tool's records, and the product team's own records of when it picked up each problem
- **When:** Alongside the epic's delivery, over the sample period, we compare the two, and once the team taking over is named, ask them whether they will watch the product's notifications
- **Then:** Every problem was picked up within the time the product owner accepts, and the team taking over will watch the notifications. Close A39 as confirmed
- **If not:** Close A39 as disproved, and add a delivery item that also notifies the product team outside the product, in a way the platform owners offer

Tested in [backlog.md](backlog.md) by probes: [Item 72](backlog.md#item-72--send-a-problem-whatever-groups-i-hold), *Send a problem whatever groups I hold* (A54, *every reporter can send a problem*), [Item 51](backlog.md#item-51--report-a-problem-with-the-unit-and-page-its-about), *Report a problem with the unit and page it's about* (A40, *the product team needs the unit and page of each problem*), and [Item 52](backlog.md#item-52--see-what-became-of-each-problem-i-reported), *See what became of each problem I reported* (A41, *reporters need to see what became of a problem*). Every case above except 24.V4 needs the product handed over. [Item 50](archive/done-items.md#done), *Report a problem from any unit page*, the feedback tool reporters already use, was the epic's first slice.

**Test cases**

**24.1 · Success**
- **Given:** The reporter is on Unit A's page, and System 4 is missing
- **When:** They report the problem "System 4 is missing"
- **Then:** The problem is recorded with Unit A, the page, the reporter and the time, and the product team is notified

**24.2 · Success**
- **Given:** The reporter's problem is open
- **When:** The product team marks it fixed
- **Then:** The reporter sees it as fixed

**24.3 · Failure**
- **Given:** The reporter has left the description empty
- **When:** They send the problem
- **Then:** Sending is refused and the description is asked for. Nothing is recorded

**24.4 · In progress**
- **Given:** The reporter's problem is open
- **When:** They open their problems
- **Then:** It shows as open, with when they reported it, and the product records that they opened the list, and when

**24.5 · Reverted**
- **Given:** The reporter's problem is open, and they find it was their own mistake
- **When:** They withdraw it
- **Then:** It shows as withdrawn, and the product team no longer sees it as open

**24.6 · Empty**
- **Given:** The reporter has never reported a problem
- **When:** They open their problems
- **Then:** The page says they have reported none

**24.7 · Success**
- **Given:** A signed-in reporter holds groups in the shared identity service that the feedback tool refuses today
- **When:** They send the problem "System 4 is missing" from Unit A's page
- **Then:** The problem is recorded and the product team is notified. No message says "The values for these parameters are invalid: Group"

---

## Epic 27 — See the drafts I left waiting

**As a** unit reporter, **I want** the drafts I left waiting shown where I can't miss them, **so that** I submit or dismiss each one soon after I call the command, not days or months later.

**Problem**
Once the reporter has called the command with tactical control, the timing standard is met, and the draft in the product has no deadline of its own (see [Epic 7](spec.md#epic-7--hold-a-status-change-until-its-confirmed), *Hold a status change until it's confirmed*). Drafts are listed newest first, which suits finding the one just recorded, in a list that can be collapsed. Each new draft pushes the older ones further down, so a draft left waiting sinks out of sight and the list keeps growing. In the product's data from March to July 2026, the typical draft was submitted within about 2 minutes of its status change, but some waited hours or days, and a report that waits may be one a command needed sooner (see [A53](assumptions.md#reporting-a-status-change), *the late reports are the ones commands need*). Meanwhile stakeholders who read the published dataset, such as HQ, see an old status and ask the unit for their own copy. We believe old drafts are buried rather than left on purpose, but haven't confirmed it with users.

**Output**
- The unit page shows the unit's stale drafts above its list of drafts, oldest first. The list itself stays newest first.
- While the list is collapsed, it still shows how many stale drafts the unit has.
- Only drafts the user may see are shown or counted (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*).

**User outcome**
The reporter submits or dismisses each draft soon after the call, instead of letting old drafts pile up under newer ones.

**Impact**
The published dataset shows each unit's current status, so stakeholders other than the command with tactical control can rely on it instead of asking the unit.

**Validation signal**

**27.V1 · Outcome reached**
- **Given:** The baseline from [Item 63](backlog.md#item-63--see-my-stale-drafts-above-the-list), *See my stale drafts above the list*: the reports submitted after their draft became stale, from the product's data before it went live
- **When:** After launch, over the sample period, we count from the product's data the reports submitted after their draft became stale, and ask the reporter of each why it waited
- **Then:** Fewer than in the baseline, and none waited because it was buried under newer drafts
- **If not:** Ask reporters why stale drafts still wait, and change the epic

**27.V2 · Outcome reached**
- **Given:** The baseline from Item 63: the stale drafts on the day it went live, from the product's data
- **When:** At the end of the sample period, we count the stale drafts in the product's data
- **Then:** Fewer drafts are stale than in the baseline
- **If not:** Ask reporters why they leave stale drafts, and change the epic

**27.V3 · A53, *the late reports are the ones commands need***
- **Given:** Watch officers at several commands, and the reports submitted after their draft became stale, from the product's data before and after it went live
- **When:** Once 27.V1 has its counts, we ask the watch officers of the command with tactical control of each late report whether they needed it sooner to plan, task or brief
- **Then:** Some were needed sooner. Close A53 as confirmed
- **If not:** Close A53 as disproved, and rescore this epic and [Epic 20](#epic-20--get-a-draft-from-a-systems-own-status), *Get a draft from a system's own status*, down, since the late reports they remove mattered little

Tested in [backlog.md](backlog.md) by Item 63, a probe that ships the output and takes the baselines (Problem is real). 27.V1 counts each late report rather than a share on time, because one late report may be the one a command needed (see A53).

**Test cases**

**27.1 · Success**
- **Given:** Unit A has a stale draft for System 1 and a newer draft for System 2
- **When:** The reporter opens Unit A's page
- **Then:** The System 1 draft is shown above the list as stale, and the list still shows System 2 first

**27.2 · Success**
- **Given:** Unit A has three stale drafts, and its list of drafts is collapsed
- **When:** The reporter opens Unit A's page
- **Then:** The collapsed list says three drafts are stale

**27.3 · In progress**
- **Given:** A draft for System 1 has not yet waited long enough to be stale
- **When:** The reporter opens Unit A's page
- **Then:** It is shown only in the list, not as stale

**27.4 · Failure**
- **Given:** Unit A has a stale draft for System 3, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When:** They open Unit A's page
- **Then:** The System 3 draft is neither shown nor counted

**27.5 · Success**
- **Given:** Unit A has a stale draft for System 1
- **When:** The reporter submits it
- **Then:** The report is published, and the draft is no longer shown or counted as stale

**27.6 · Reverted**
- **Given:** Unit A has a stale draft for System 1
- **When:** The reporter dismisses it
- **Then:** Nothing is published, and the draft is no longer shown or counted as stale

**27.7 · Empty**
- **Given:** Unit A has drafts, none of them stale
- **When:** The reporter opens Unit A's page
- **Then:** Nothing is shown above the list, and the collapsed list shows no stale count

---

## Epic 29 — Warn me before I classify a report lower than its reportable

**As a** unit reporter, **I want** to be warned when I set a report's classification lower than its reportable's, **so that** I don't hide its status change from subscribers by mistake.

**Problem**
A report may be classified lower than its reportable (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*). A subscriber allowed to see only the report's classification then sees the report text but not the published status change, so they read why something changed without knowing which reportable or its new status. Nobody has named a reason to do this on purpose, so we believe reporters do it by mistake, but haven't confirmed it with users.

**Output**
- When the reporter sets a report classification lower than its reportable's, the draft warns that subscribers allowed to see only that classification will see the report text but not the status change.
- The warning also shows when several drafts are submitted together with one classification (see [Epic 28](spec.md#epic-28--report-an-incidents-status-changes-together), *Report an incident's status changes together*), and names each draft whose reportable is classified higher.
- The reporter may still submit.
- Each published report keeps its own classification and its status change's, so the reports classified lower than their reportable can be counted.

**User outcome**
The reporter classifies a report lower than its reportable only when they mean to.

**Impact**
Subscribers get each report with its status change, instead of text about a reportable they cannot identify.

**Validation signal**

**29.V1 · Outcome reached**
- **Given:** The baseline from [Item 64](backlog.md#item-64--be-warned-before-i-classify-a-report-lower-than-its-reportable), *Be warned before I classify a report lower than its reportable*: the published reports classified lower than their reportable, from the product's data before it went live
- **When:** After launch, over the sample period, we count the published reports classified lower than their reportable, and ask the reporters of each whether they meant it
- **Then:** Fewer than the baseline, and each one was meant
- **If not:** Ask reporters why they submitted anyway, and ask the product owner whether Epic 9 should block it instead

Tested in [backlog.md](backlog.md) by Item 64, a probe that ships the output and takes the baseline (Problem is real).

**Test cases**

**29.1 · Success**
- **Given:** A draft for System 3
- **When:** The reporter sets a report classification lower than System 3's
- **Then:** The draft warns that subscribers allowed to see only that classification will see the report text but not the status change

**29.2 · Success**
- **Given:** A draft for System 3 shows the warning
- **When:** The reporter submits anyway
- **Then:** The report is published with its own classification, and its status change keeps System 3's

**29.3 · Failure**
- **Given:** System 3's classification cannot be loaded
- **When:** The reporter sets a report classification
- **Then:** The draft says the classification could not be checked. It does not show the classification as safe

**29.4 · Empty**
- **Given:** A draft for System 3
- **When:** The reporter sets a report classification the same as or higher than System 3's
- **Then:** No warning is shown

**29.5 · In progress**
- **Given:** The reporter has selected drafts for System 1 and System 3, and System 3 is classified higher than System 1
- **When:** They set one report classification at System 1's
- **Then:** The warning names System 3's draft only

**29.6 · Reverted**
- **Given:** A draft for System 3 shows the warning
- **When:** The reporter raises the report classification to System 3's
- **Then:** The warning goes away, and the draft keeps its other report fields

---

## Epic 21 — Say why I invalidated a report

**As a** unit reporter, **I want** to give a reason when I invalidate a report, **so that** subscribers know why without calling me.

**Problem**
An invalidated report shows only that it is invalid (see [Epic 11](spec.md#epic-11--invalidate-a-report-whose-status-change-was-wrong), *Invalidate a report whose status change was wrong*). Subscribers cannot tell why, or whether a replacement is coming, and may call the unit to ask in the middle of the incident. We believe this, but haven't confirmed it with users (see [A25](assumptions.md#reporting-a-status-change), *invalidating needs no reason*).

**Output**
- Invalidating a report asks for a reason, and cannot be confirmed without one.
- The reason is saved in the invalid version and published with it (see [Epic 1](spec.md#epic-1--report-once-reach-every-subscriber), *Report once, reach every subscriber*).

**User outcome**
The reporter explains an invalidation once, in the product, instead of answering calls about it.

**Impact**
Subscribers know at once whether to wait for a replacement report, and the reason stays on the record.

**Validation signal**

**21.V1 · Outcome reached**
- **Given:** The baseline from [Item 26](backlog.md#item-26--do-subscribers-call-about-invalidated-reports), *Do subscribers call about invalidated reports?*
- **When:** After launch, over the sample period, we count the same again
- **Then:** Calls and messages about invalidated reports fall below the baseline
- **If not:** Ask subscribers what the reason leaves out, and change the epic

Tested by a discovery item in [backlog.md](backlog.md): Item 26 (Problem is real). A25, *invalidating needs no reason*, and [A55](assumptions.md#reporting-a-status-change), *a field added on SECRET reaches TOP SECRET*, wait until its delivery starts.

**Test cases**

**21.1 · Success**
- **Given:** Unit A published System 1 at NMC, but it was System 2 that changed
- **When:** The reporter invalidates the report with the reason "Reported against the wrong system" and confirms
- **Then:** The invalid version is published with the reason

**21.2 · Failure**
- **Given:** The reporter has chosen to invalidate a report and left the reason empty
- **When:** They confirm
- **Then:** Invalidation is blocked and the reason is asked for. Nothing is published

**21.3 · In progress**
- **Given:** The reporter has typed a reason but not confirmed
- **When:** A subscriber reads the published dataset
- **Then:** The report still counts toward current status, and no reason is shown

**21.4 · Reverted**
- **Given:** The reporter has typed a reason
- **When:** They cancel
- **Then:** Nothing is saved or published, and the report still counts toward current status

**21.5 · Empty**
- **Given:** A report has never been invalidated
- **When:** A subscriber reads it
- **Then:** It has no invalidation reason

---

## Epic 35 — Keep reporting when a behind-the-scenes change goes wrong

**As a** unit reporter, **I want** a change to how the product works behind the scenes to reach a few chosen users first, and to be switched off at once if it goes wrong, **so that** a bad change never stops me reporting through the product.

**Problem**
The product team can already turn a change that reporters see on or off for chosen users. A change behind the scenes, such as a new version of the function that records a status change, or a new notification or other side effect, can't be switched off without rebuilding the product and releasing it again. It has happened once. The product team released notifications that told watch officers of new and corrected reports and asked them to acknowledge each one, to a group of users, and it stopped every unit reporter in the group from reporting. It took 7 days to fix, mostly because the product team didn't know it had taken reporting down, and each reporter who met it reported by phone or email meanwhile. The failure notifications and end-to-end tests built since then catch that kind of fault much sooner (see [Epic 30](spec.md#epic-30--get-a-failed-submission-fixed-without-reporting-it), *Get a failed submission fixed without reporting it*, and [Epic 34](spec.md#epic-34--get-changes-to-the-product-without-waiting-on-manual-testing), *Get changes to the product without waiting on manual testing*, in spec.md), so what a flag adds is the time from finding a fault to undoing it, and a group for a change that would otherwise reach everyone. The other two faults that stopped reporting in 2026, an update to the shared identity service and a hidden character that stopped reports crossing the diode, were not releases of the product, and a flag would not have held them back (see [Item 76](archive/done-items.md#done), *How often would a feature flag have kept a bad change from every reporter?*, in [archive/done-items.md](archive/done-items.md)).

**Output**
- A feature flag for each behind-the-scenes change the product team chooses to release to chosen users first. Before the change and any of its side effects begin, the product checks whether the user is in the flag's group. A user in it gets the change, and anyone else gets the behaviour they had before.
- If the product cannot tell whether a user is in the group, because it cannot look up the user, the flag or the group, it treats them as outside it and gives them the behaviour they had before, never an error. The product team agreed this on 22 September 2026: it is better to withhold a change than to break the product or show an error.
- The product team adds and removes users in a flag's group without a rebuild or release, and the product's next check uses the change. Emptying the group switches the change off for everyone. The product records each change to a group, with who made it and when.
- Only a change that makes no change to shared data or infrastructure that can't be undone goes behind a flag. A new field in the published dataset, which subscribers build on (see *Published dataset* in the spec.md glossary), or a change to how data is stored for everyone, still reaches everyone at once. A flag limits who meets a change, but not the load it puts on data, queues or services that every user shares (see [A56](assumptions.md#keeping-the-product-working), *a feature flag contains a bad change to its group*).
- Once a change reaches every reporter, the product team removes its flag and its check (see [A57](assumptions.md#keeping-the-product-working), *feature flags cost little to keep*).

**User outcome**
When a behind-the-scenes change goes wrong, the reporter keeps reporting through the product, because the change reached only a few users and was switched off without a release, instead of reporting by phone or email until a fix is released.

**Impact**
A bad change reaches a few users, briefly, instead of every unit until a new release, so status keeps reaching subscribers through the published dataset, and the product keeps changing safely before and after handoff.

**Validation signal**

**35.V1 · Outcome reached**
- **Given:** The baseline from Item 76, the product team's post-incident reports, and the record of each change to a flag's group (see cases 35.4 and 35.6)
- **When:** After launch, over the sample period, for each change released behind a flag that went wrong, we count the users who met it and the time from its first problem to switching it off, and ask the reporters who met it whether they sent any report by phone or email because of it
- **Then:** Each bad change reached fewer users, and was switched off sooner, than the releases in the baseline, and no report went by phone or email because of it
- **If not:** Find why the flag didn't contain it (see A56), and rescore or rewrite Epic 35

Tested by discovery items: none open. Item 76 is done, and the notifications release it found, which reached the reporters in its group and took 7 days to fix, is 35.V1's baseline. A56 and A57 are tested when its delivery starts, by its first slices: failure and load tests on the copy of the product on NIPR, and the hours a pilot records. [Item 75](archive/done-items.md#done), *Can a feature flag hold a behind-the-scenes change to chosen users?*, the product team's proof of concept on recording a status change, is done.

**Test cases**

**35.1 · Success**
- **Given:** Version 2 of recording a status change is released behind a flag whose group holds Reporter 1, and not Reporter 2
- **When:** Each records a status change for System 1 of Unit A
- **Then:** Reporter 1's is recorded by version 2, and Reporter 2's by version 1. Neither sees an error

**35.2 · Success**
- **Given:** A new notification on submitting a report is released behind a flag whose group holds Reporter 1, and not Reporter 2
- **When:** Each submits a draft for Unit A
- **Then:** Only Reporter 1's submission sends the notification. Both reports are published

**35.3 · Failure**
- **Given:** Version 2 is behind a flag, and the product cannot look up Reporter 1, the flag or its group (one case each)
- **When:** Reporter 1 records a status change
- **Then:** It is recorded by version 1, as for a user outside the group, and no error is shown

**35.4 · Reverted**
- **Given:** Reporter 1 has recorded status changes with version 2, and version 2 goes wrong
- **When:** The product team removes Reporter 1 from the flag's group
- **Then:** Reporter 1's next status change is recorded by version 1, with no rebuild or release. The status changes recorded with version 2 stay as they were, and the product records that the product team removed Reporter 1, and when

**35.5 · Empty**
- **Given:** Version 2 is behind a flag whose group holds nobody
- **When:** Reporters record status changes
- **Then:** Every one is recorded by version 1, as if version 2 had not been released

**35.6 · In progress**
- **Given:** Reporter 2 has the status change form open, and the product team adds Reporter 2 to the flag's group
- **When:** Reporter 2 sends the form
- **Then:** It is recorded by version 2, because the product checks the group when the status change is sent, not when the form was opened. The product records that the product team added Reporter 2, and when

---

## Epic 18 — Show me how to fix a wrong status change on a draft

**As a** unit reporter, **I want** to be told how to fix a draft whose reportable, status or time of incident is wrong, **so that** I fix it straight away without asking for help.

**Problem**
A draft's reportable, status and time of incident cannot be edited (see [Epic 7](spec.md#epic-7--hold-a-status-change-until-its-confirmed), *Hold a status change until it's confirmed*). A reporter who tries to change one finds it locked, and may not know that the fix is to dismiss the draft and record a new status change. We believe this, but haven't confirmed it with users.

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
- **Given:** The baseline from [Item 73](backlog.md#item-73--be-told-how-to-fix-a-locked-draft-field), *Be told how to fix a locked draft field*: the product team's requests for help with a locked field before it went live
- **When:** After launch, over the sample period, we count the times the guidance was followed by a dismissal, and the requests for help with a locked field
- **Then:** Reporters dismiss and re-record after the guidance, and requests for help fall below the baseline
- **If not:** Ask reporters what was unclear, and change the guidance

Tested in [backlog.md](backlog.md) by Item 73, a probe that ships the output and takes the baseline (Problem is real).

**Test cases**

**18.1 · Success**
- **Given:** A draft for a status change of System 1 to NMC
- **When:** The reporter tries to change its reportable, status or time of incident (one case each)
- **Then:** The draft says to dismiss it and record a new status change, and offers both. The guidance being shown is recorded with Unit A and the time

**18.2 · In progress**
- **Given:** The reporter has filled in some report fields on the draft
- **When:** They choose to dismiss it from the guidance
- **Then:** They are warned that the report fields won't carry over before the draft is dismissed

**18.3 · Reverted**
- **Given:** The guidance is showing
- **When:** The reporter closes it
- **Then:** The draft is unchanged

**18.4 · Failure**
- **Given:** The user has no unit permission for Unit A
- **When:** They view one of Unit A's drafts
- **Then:** No guidance or change controls are offered (see [Epic 6](spec.md#epic-6--change-only-the-units-i-have-permission-for), *Change only the units I have permission for*)

**18.5 · Empty**
- **Given:** The reporter changes only report fields on the draft
- **When:** They edit them
- **Then:** No guidance is shown

---

## Epic 20 — Get a draft from a system's own status

**As a** unit reporter, **I want** a status change that a system reports about itself to arrive as a draft, **so that** I confirm it instead of typing it in.

**Problem**
A status change reaches the product only once a reporter notices it and types it in, with every report field, while working the incident. Some systems may already report their own status, but we don't know which, where that data is kept, who owns it, or whether the product could reach it. If they do, the reporter types a change the product could have received, and the change waits for them, or never reaches the published dataset. We don't know whether any system reports its own status (see [A12](assumptions.md#reporting-a-status-change), *no system reports its own status*), whether its data holds any report field (see [A47](assumptions.md#reporting-a-status-change), *a system's own data can fill in report fields*), or whether the product team can connect a system without code (see [A34](assumptions.md#reporting-a-status-change), *systems can be connected without code*).

**Output**
- For a system that reports its own status, the product receives each status change and records it, with its reportable, status and time of incident, which drafts a report (see [Epic 7](spec.md#epic-7--hold-a-status-change-until-its-confirmed), *Hold a status change until it's confirmed*).
- Each report field that the system's own data holds is filled in on the draft, and the reporter may change it.
- The reporter fills in the other report fields and submits or dismisses the draft like any other. Nothing is published until the reporter submits.

**User outcome**
The reporter confirms the status changes and report fields that systems report, instead of typing them in.

**Impact**
A system's status changes reach the published dataset sooner, and fewer go unreported, so every subscriber sees a more up-to-date status.

**Validation signal**

**20.V1 · Outcome reached**
- **Given:** The baseline its *Problem is real* item takes once its delivery starts: how late each system's own status changes reach the published dataset, or whether they reach it at all
- **When:** After launch, over the sample period, we take the same measures for each connected system from its own data and the published dataset
- **Then:** For every connected system, the time falls and fewer of its changes go unreported
- **If not:** Ask its reporters what still holds its drafts back, and change the epic

Tested by a discovery item in [backlog.md](backlog.md): [Item 44](backlog.md#item-44--why-are-reports-submitted-days-to-months-after-the-incident), *Why are reports submitted days to months after the incident?* ([A50](assumptions.md#reporting-a-status-change), *the call comes first*, [A51](assumptions.md#reporting-a-status-change), *the time of incident is the real one*, [A52](assumptions.md#reporting-a-status-change), *late recording is local*). Its other questions wait until its delivery starts: whether its problem is real, where systems' own status is kept and who owns it, and A12, *no system reports its own status*, A47, *a system's own data can fill in report fields*, and A34, *systems can be connected without code*. [A53](assumptions.md#reporting-a-status-change), *the late reports are the ones commands need*, is measured by [Epic 27](#epic-27--see-the-drafts-i-left-waiting), *See the drafts I left waiting* (27.V3).

**Test cases**

**20.1 · Success**
- **Given:** System 1 of Unit A reports its own status, and goes from FMC to NMC
- **When:** The product receives the change
- **Then:** A draft for System 1 at NMC is made, with the time of incident System 1 reported. Nothing is published

**20.6 · Success**
- **Given:** System 1's own data holds a description of its fault, which the product owner has matched to the status reason
- **When:** The product receives a change from FMC to NMC, and the reporter opens its draft
- **Then:** The status reason is filled in with the fault description, and the reporter may change it. Every other report field is empty

**20.2 · Failure**
- **Given:** System 1 reports a status it does not allow
- **When:** The product receives it
- **Then:** No draft is made, and the product team is notified

**20.3 · In progress**
- **Given:** A draft from System 1 is waiting
- **When:** System 1 reports another change
- **Then:** A second draft is made. Each is submitted or dismissed on its own

**20.4 · Reverted**
- **Given:** A draft from System 1 is waiting, and the change was a false positive
- **When:** The reporter dismisses it
- **Then:** Nothing is published, and System 1's current status is unchanged

**20.5 · Empty**
- **Given:** System 2 does not report its own status
- **When:** Its status changes
- **Then:** No draft is made. The reporter records the change by hand (see [Epic 10](spec.md#epic-10--record-a-status-change), *Record a status change*)

---

## Epic 38 — Add my unit's reportables without the product team

**As a** unit reporter, **I want** someone the product owner names at my command or unit to add a reportable my unit gains, or change the status levels it allows, through a form in the product, **so that** it is in the product as soon as it is real without waiting on the product team.

**Problem**
Once units and reportables are kept as data (see [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), *Report a new reportable without waiting for a release*), the product team changes them with Warp Core's own data tools. People outside the product team can't be given those tools: they assume someone who knows the product's data, they let a mistake through, such as a reportable with no classification or the wrong one, which could show it to someone not cleared for it (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*, in spec.md), and they give edit rights on all the product's data to anyone who makes one change. So every change still waits on the product team, and the published dataset grows only as fast as it does. We believe the product owner will name people outside the product team, at the commands or the units, to keep units and reportables up to date, but haven't confirmed it (see [Item 86](backlog.md#item-86--who-should-keep-units-and-their-reportables-up-to-date), *Who should keep units and their reportables up to date?*), and a form safe enough for them may be very hard to build with low-code tools (see [A62](assumptions.md#keeping-the-product-working), *a safe form can be built with low-code tools*).

**Output**
- A form in the product through which a person the product owner names adds a reportable to a unit with its kind, status levels and classification, changes the status levels a reportable allows, and retires a reportable, with no code change or release. It writes the data from Epic 23, and the rest of the product reads it as before.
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
- **Given:** The people the product owner named, and the form's record of who made each change and when
- **When:** After launch, over the sample period, we count the changes made through the form by people outside the product team and those the product team still made for their units, and ask the named people what stopped them making any they didn't
- **Then:** The named people made the changes to their units, and the product team made none for those units
- **If not:** Ask the product owner whether anyone outside the product team should keep the data, and if not, delete the epic

Tested by a discovery item in [backlog.md](backlog.md): Item 86 (Problem is real). A62, *a safe form can be built with low-code tools*, is tested when the epic's delivery starts.

**Test cases**

**38.1 · Success**
- **Given:** The product owner has named Person 1 for Unit A, and Unit A gains System 4, which allows FMC and NMC
- **When:** Person 1 adds System 4 to Unit A as SYSCAP, with its status levels and classification, through the form, and the reporter then records a status change
- **Then:** System 4 is offered, with only FMC and NMC, and the form records that Person 1 added it and when

**38.2 · Success**
- **Given:** Person 1 is named for Unit A, and System 1 no longer allows PMC
- **When:** Person 1 removes PMC from System 1 through the form
- **Then:** PMC is no longer offered for System 1. Its earlier PMC reports are unchanged

**38.3 · Failure**
- **Given:** Person 1 enters a reportable without a kind, status levels or classification (one case each)
- **When:** They save it
- **Then:** Saving is refused and the missing value is named. Nothing new is offered to the reporter

**38.4 · Failure**
- **Given:** A user who is neither on the product team nor named by the product owner
- **When:** They open the form
- **Then:** No change is offered, and a change sent anyway is refused

**38.5 · Failure**
- **Given:** Person 1 is named for Unit A only
- **When:** They try to change Unit B's reportables through the form
- **Then:** Unit B is not offered, and a change sent anyway is refused

**38.6 · Failure**
- **Given:** Person 1 does not hold the marking for a classification
- **When:** They add a reportable
- **Then:** That classification is not offered, and a change sent with it anyway is refused

**38.7 · In progress**
- **Given:** The reporter has a draft for System 1 waiting
- **When:** Person 1 adds System 4 to Unit A through the form
- **Then:** The draft is unchanged, and System 4 is offered for the next status change

**38.8 · Reverted**
- **Given:** System 4 has published reports
- **When:** Person 1 retires it through the form
- **Then:** System 4 is no longer offered for new status changes. Its reports stay in Unit A's history and in the published dataset

**38.9 · Empty**
- **Given:** Unit B has no reportables, and Person 2 is named for Unit B
- **When:** Person 2 opens Unit B in the form
- **Then:** The form says Unit B has no reportables, and offers to add one
---

## Epic 13 — Know my report was published

**As a** unit reporter, **I want** to see that my report was published and when, **so that** I'm confident it reached the published dataset without calling anyone to check.

**Problem**
After submitting, the reporter cannot tell whether the report made it into the published dataset. Few reporters call a command to check, and few submit the same report again (see [Item 74](backlog.md#item-74--see-that-my-report-was-published), *See that my report was published*). We believe they take publishing on trust instead, so they can't be sure that subscribers see their report, but we haven't confirmed it with reporters.

**Output**
- Each submitted report shows its publishing state: "Publishing" until it appears in the published dataset, then "Published" with the publish time. Showing that a failed report is being retried is [Epic 14](#epic-14--get-my-report-published-even-when-publishing-fails), *Get my report published even when publishing fails*.
- The state covers the published dataset on SECRET only. Nothing comes back down the diode, so the report cannot show that it reached the TOP SECRET network.

**User outcome**
The reporter knows from the product, not on trust, that the report reached the published dataset, and follows up only when it stays unpublished.

**Impact**
Reporters can see that publishing once reached every subscriber, so they keep trusting the published dataset and have no reason to send the report another way to be sure.

**Validation signal**

**13.V1 · Outcome reached**
- **Given:** The baseline from Item 74: how sure reporters said they were, before it went live, that their reports reached the published dataset, and how they knew
- **When:** After launch, over the sample period, we ask the same reporters the same questions
- **Then:** More reporters say they are sure, and name the publishing state as how they know
- **If not:** Ask reporters what would make them sure, and change the epic, or ask the product owner whether it should stay

Tested in [backlog.md](backlog.md) by Item 74, a probe that ships the publishing state and takes the baseline (Problem is real). [Item 82](backlog.md#item-82--see-the-time-my-report-was-published), *See the time my report was published*, adds the publish time once the probe has confirmed the problem.

**Test cases**

**13.1 · Success**
- **Given:** Unit A's report has been published
- **When:** The reporter views it
- **Then:** It shows "Published"

**13.3 · In progress**
- **Given:** The reporter has submitted, and the report is not yet in the published dataset
- **When:** The reporter views the report
- **Then:** It shows "Publishing" until the dataset confirms it, then "Published"

**13.4 · Empty**
- **Given:** Unit A has not submitted any reports
- **When:** The reporter opens its reports
- **Then:** The page says there are no submitted reports

**13.5 · Failure**
- **Given:** Unit A's report was submitted, but never reached the published dataset
- **When:** The reporter views it
- **Then:** It shows "Publishing", never "Published"

**13.6 · Success**
- **Given:** Unit A's report has been published
- **When:** The reporter views it
- **Then:** It shows the time the report was published, beside "Published"

---

## Epic 19 — Link a status change to the change that caused it

**As a** unit reporter, **I want** to link a status change to the one that caused it, **so that** subscribers see one incident instead of unrelated reports.

**Problem**
One incident can change several reportables, for example when an OPSCAP reportable drops because a SYSCAP one did. Reporters record and submit those changes together (see [Epic 28](spec.md#epic-28--report-an-incidents-status-changes-together), *Report an incident's status changes together*), but each reaches subscribers as its own report, and the reporter explains the connection in each status reason or by phone. Subscribers haven't asked for reports to be grouped, and we don't know who would use the connection, or why. We believe some subscriber needs it, but haven't confirmed it (see [A24](assumptions.md#reporting-a-status-change), *a unit may have any number of reportables*).

**Output**
- When recording a status change, the reporter may choose another status change of the same unit as its cause. Only one whose report has been submitted can be chosen.
- Each report is still drafted, submitted and published on its own (see [Epic 1](spec.md#epic-1--report-once-reach-every-subscriber), *Report once, reach every subscriber*), and the link is published with it.

**User outcome**
The reporter links related changes once, instead of explaining the connection in each report or by phone.

**Impact**
Subscribers see which degradations share a cause, and act on the incident rather than on each report.

**Validation signal**

**19.V1 · Outcome reached**
- **Given:** The baseline from [Item 17](backlog.md#item-17--does-any-subscriber-need-to-see-which-reports-share-an-incident), *Does any subscriber need to see which reports share an incident?*
- **When:** After launch, over the sample period, we count the status reasons that refer to another reportable's change, and ask reporters again
- **Then:** Fewer status reasons explain a connection, and reporters no longer phone to explain one
- **If not:** Ask reporters why, and change the epic

Tested by a discovery item in [backlog.md](backlog.md): Item 17 (Problem is real). A24, *a unit may have any number of reportables*, and [A55](assumptions.md#reporting-a-status-change), *a field added on SECRET reaches TOP SECRET*, wait until its delivery starts.

**Test cases**

**19.1 · Success**
- **Given:** Unit A has submitted a report of System 1 at NMC, and its OPSCAP reportable drops to PMC because of it
- **When:** The reporter records the OPSCAP change with System 1's change as its cause, and submits its report
- **Then:** The OPSCAP report is published with a link to System 1's status change

**19.2 · Failure**
- **Given:** Unit A and Unit B both have submitted reports
- **When:** The reporter chooses a cause for a status change of Unit A
- **Then:** Only Unit A's status changes are offered

**19.3 · In progress**
- **Given:** System 1's status change is still a draft
- **When:** The reporter chooses a cause for the OPSCAP change
- **Then:** System 1's change is not offered until its report is submitted

**19.4 · Reverted**
- **Given:** The reporter has chosen System 1's change as the cause of the OPSCAP change, before submitting
- **When:** They remove the cause
- **Then:** The OPSCAP draft has no cause and keeps its report fields

**19.5 · Empty**
- **Given:** Unit A has no submitted reports
- **When:** The reporter records a status change
- **Then:** No cause is offered, and the change is recorded without one

---

## Epic 37 — See which part of a system is broken

**As a** watch officer, **I want** each report of a SYSCAP reportable to say which of its parts is broken, as a value my command's products can show and count, **so that** I know what is broken without asking the unit.

**Problem**
A SYSCAP reportable's status says the whole system is degraded. Which part is broken is in the status reason only if the reporter types it, in their own words, so a command's products cannot show it beside the status, or count how often the same part fails, and the watch officer asks the unit or CSpOC. A component command asked on 30 September 2026 to see which part is broken. We don't know whether status reasons already name it, or whether other readers need it as its own value (see [Item 84](backlog.md#item-84--do-the-published-reports-say-what-is-broken-and-when-it-will-be-back), *Do the published reports say what is broken and when it will be back?*, in backlog.md).

**Output**
- A SYSCAP reportable may have a list of its parts, kept in the product's configuration in Secret production with its status levels, and with the reportable's classification, because which part of a system is broken can be sensitive.
- A SYSCAP reportable's draft offers an optional report field, the broken parts, chosen only from its reportable's list. OPSCAP reportables don't offer it.
- It is filled in, submitted and corrected like any other report field (see [Epic 1](spec.md#epic-1--report-once-reach-every-subscriber), *Report once, reach every subscriber*, and [Epic 8](spec.md#epic-8--correct-a-report-i-got-wrong), *Correct a report I got wrong*, in spec.md), and published with each version as a new field of the published reports (see [A55](assumptions.md#reporting-a-status-change), *a field added on SECRET reaches TOP SECRET*).
- A user sees a reportable's parts only if they are allowed to see its classification (see [Epic 9](spec.md#epic-9--show-each-reportable-only-to-people-cleared-for-it), *Show each reportable only to people cleared for it*, in spec.md).

**User outcome**
The watch officer reads which part of a system is broken in their command's products, instead of asking the unit or CSpOC.

**Impact**
Commands judge how long a system will be down, and whether the same fault recurs, from what the unit reported.

**Validation signal**

**37.V1 · Outcome reached**
- **Given:** The baseline from Item 84: the share of published status reasons of SYSCAP reportables below FMC that name a part, and how often watch officers asked a unit or CSpOC which part was broken, before launch
- **When:** After launch, over the sample period, we count the reports of SYSCAP reportables below FMC whose broken parts are filled in, and ask the same watch officers again
- **Then:** More reports name the broken part than in the baseline, and watch officers ask less often
- **If not:** Ask reporters why they leave it empty, and ask the product owner whether it should be required

Tested by a discovery item in [backlog.md](backlog.md): Item 84 (Problem is real). A55 waits until its delivery starts.

**Test cases**

**37.1 · Success**
- **Given:** System 1 of Unit A is SYSCAP, with Part 1 and Part 2 on its list, and a draft sets it to NMC
- **When:** The reporter chooses Part 1 and submits
- **Then:** The report is published with Part 1 as its broken part

**37.2 · Failure**
- **Given:** A draft for System 1
- **When:** The reporter tries to choose a part that is not on System 1's list
- **Then:** It is not offered, and a value sent anyway is refused

**37.3 · Empty**
- **Given:** System 2 is SYSCAP and has no list of parts
- **When:** The reporter opens its draft
- **Then:** No broken part is offered, and the report can be submitted without one

**37.4 · Success**
- **Given:** A draft for Unit A's OPSCAP reportable
- **When:** The reporter opens it
- **Then:** No broken part is offered

**37.5 · In progress**
- **Given:** The reporter has chosen Part 1 on a draft for System 1 but not submitted
- **When:** A subscriber reads the published dataset
- **Then:** Nothing of the draft is there

**37.6 · Reverted**
- **Given:** A published report for System 1 names Part 1, and Part 1 was not broken
- **When:** The reporter corrects the report and clears its broken parts
- **Then:** A new version is published with no broken part, and the earlier version is kept

**37.7 · Failure**
- **Given:** A user is not allowed to see System 3's classification
- **When:** They read the published dataset
- **Then:** System 3's parts are not shown

---

## Epic 17 — See how long a draft has been waiting

**As a** unit reporter, **I want** each draft to show how long it has been since the time of incident, **so that** I can judge how much longer I can wait to confirm a change before I risk missing the timing standard.

**Problem**
While a draft waits (see [Epic 7](spec.md#epic-7--hold-a-status-change-until-its-confirmed), *Hold a status change until it's confirmed*), the reporter has to work out for themselves how long it has been since the incident. During a busy incident they can lose track, and call the command with tactical control too early or too late for the timing standard, which at its strictest is about 5 minutes. We believe this, but haven't confirmed it with users. It also rests on the draft existing before the call: if reporters record a status change only after calling the command (see [A50](assumptions.md#reporting-a-status-change), *the call comes first*), there is no draft to show the time on.

**Output**
- Each draft shows the time elapsed since its time of incident, and keeps it up to date while the reporter is on the page.

**User outcome**
The reporter calls the command with each confirmed change in time, without working out the elapsed time in their head.

**Impact**
More status changes reach the command with tactical control within the timing standard.

**Validation signal**

**17.V1 · Outcome reached**
- **Given:** Each reportable's timing standard, from the product owner, and the share of calls to the command that missed it over the sample period before launch, from the units' records
- **When:** After launch, over the sample period, we compare the time of each call, from the units' records, with the time of incident of its status change
- **Then:** A smaller share of calls misses its timing standard
- **If not:** Ask reporters why they still miss it, and change the epic

Tested by a discovery item in [backlog.md](backlog.md): [Item 44](backlog.md#item-44--why-are-reports-submitted-days-to-months-after-the-incident), *Why are reports submitted days to months after the incident?* (A50), whose answer deletes the epic if the call comes first. Whether its problem is real waits until its delivery starts.

**Test cases**

**17.1 · Success**
- **Given:** A draft has a time of incident in the past
- **When:** The reporter opens it
- **Then:** It shows the time elapsed since the time of incident

**17.2 · In progress**
- **Given:** The reporter has a draft open
- **When:** Time passes
- **Then:** The elapsed time goes up without a page reload

**17.3 · Failure**
- **Given:** The reporter's device clock is wrong
- **When:** The reporter opens a draft
- **Then:** The elapsed time is worked out from the product's clock, not the device's

**17.4 · Empty**
- **Given:** Unit A has no drafts
- **When:** The reporter opens Unit A's page
- **Then:** No elapsed time is shown

