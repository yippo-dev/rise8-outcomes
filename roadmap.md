# Roadmap

What we plan to build next for OPSCAP and SYSCAP status reporting, in the order we plan to build it, and why. This version is written for S9LA and the other government stakeholders who follow the work. The product team's working version, with every test case and the work behind each epic, is roadmap-detail.md, which holds an entry for every epic below under the same heading.

Everything here is work we have not delivered yet. What the product already does is in spec.md, whose glossary defines the terms we use. Each piece of work is an epic: one problem for one kind of user, and the change we would make to solve it. An epic keeps its number for life, so the number is the quickest way to find it in any of our documents, which is why the numbers below are not in sequence.

## How we rank the work

We give every epic three numbers and work out a score from them. The score sets the order. The numbers are our judgement, not measurements, and we change them as we learn, so the order changes too.

- **Value, from 1 to 5.** How much good the epic does, judged against the vision: a unit publishes its status once and it reaches everyone who needs it. We ask how many users it helps, how often, and how far it moves the product on each of the vision's four parts. *Publish once, reach everyone*: every reader gets the same report from the same data. *Up to date*: the data is only worth what it is current. *Self-sustaining*: the product grows and keeps working without Rise8 or S9LA having to step in. *Mission relevant*: commands and units find in it what they need. An epic that moves none of those directly scores low, however useful it is to someone.
- **Confidence: 50%, 80% or 100%.** How sure we are that the value and the complexity are right. 100% when users or the product owner have confirmed the problem and the platform owners have confirmed the approach. 80% when we have indirect evidence, such as the product's own data. 50% when it is only our belief so far.
- **Complexity, from 1 to 5.** How hard or risky it is to build and to keep working. Leadership is exploring handing the product to a team that would change it only with Warp Core's low-code tools, not by writing code. That is likely but not decided, so anything an epic needs beyond those tools counts against it here, because after a handoff nobody could maintain it. Who maintains the product in the long run is an open question for leadership, and the scores below are not yet judged against each answer.
- **Score.** Value × Confidence ÷ Complexity. A high score means the epic is worth a lot, we are fairly sure of it, and it is cheap. A low score means we doubt the problem, or it is expensive, or both. When scores tie, the higher value goes first, then the lower complexity.
- **Aiming high, with a place to stop.** If we ranked only what we know we can build cheaply, the roadmap would only ever look a few weeks ahead. So an epic that moves the vision, but that we don't yet know we can build, can still rank well. We keep its confidence at 50%, and we start it with a probe that has a clear place to stop: if the probe shows it can't be done, we stop there, and nothing the product already does has to be undone. Its complexity counts that first step, not the whole unknown.

Several epics have a question in front of them that could take them off this list. Where we can, we answer it by shipping a small slice that can be taken out again and watching what reporters do, which is usually quicker and more reliable than asking. We call that a probe. Where a slice can't be undone, for example because it adds a field to the data that commands build their dashboards on, we ask first.

## The order

1. Epic 33 — See the status of units released to allies · Value 3 · Confidence 100% · Complexity 1 · Score 3.00
2. Epic 26 — Get the problems I report fixed after handoff · Value 5 · Confidence 80% · Complexity 3 · Score 1.33
3. Epic 23 — Keep each unit's list of systems as data, not code · Value 5 · Confidence 50% · Complexity 2 · Score 1.25
4. Epic 14 — Get my report published even when publishing fails · Value 5 · Confidence 80% · Complexity 4 · Score 1.00
5. Epic 24 — Tell the team that runs the product when something is wrong · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
6. Epic 27 — See the drafts I left waiting · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
7. Epic 29 — Warn me before I classify a report lower than its reportable · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
8. Epic 21 — Say why I invalidated a report · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
9. Epic 32 — Get status from every unit my command needs · Value 5 · Confidence 50% · Complexity 3 · Score 0.83
10. Epic 35 — Keep reporting when a behind-the-scenes change goes wrong · Value 2 · Confidence 80% · Complexity 3 · Score 0.53
11. Epic 18 — Show me how to fix a wrong status change on a draft · Value 1 · Confidence 50% · Complexity 1 · Score 0.50
12. Epic 20 — Get a draft from a system's own status · Value 4 · Confidence 50% · Complexity 5 · Score 0.40
13. Epic 38 — Add my unit's reportables without the product team · Value 3 · Confidence 50% · Complexity 4 · Score 0.38
14. Epic 13 — Know my report was published · Value 2 · Confidence 50% · Complexity 3 · Score 0.33
15. Epic 19 — Link a status change to the change that caused it · Value 2 · Confidence 50% · Complexity 3 · Score 0.33
16. Epic 37 — See which part of a system is broken · Value 2 · Confidence 50% · Complexity 3 · Score 0.33
17. Epic 17 — See how long a draft has been waiting · Value 1 · Confidence 50% · Complexity 2 · Score 0.25

---

## Epic 33 — See the status of units released to allies

Value 3 · Confidence 100% · Complexity 1 · Score 3.00

**The problem.** Every system two units report on, and every status change of those systems, was marked SECRET with the NOFORN caveat. The written reports behind those changes carry whatever marking their reporter gave them, so an allied watch officer who read our data could read a report's text but not what it was about: not which OPSCAP or SYSCAP reportable had changed, not its new status level, and not the time of the incident. An order has now released one of the two units to allies. Reporters can't change a unit's classification markings themselves, so the product team has to.

**What we would do.** Re-mark everything that unit reports on from NOFORN to REL TO FVEY, the caveat that releases data to the Five Eyes allies, since data can't be released with no caveat at all. Every status change the unit has ever recorded takes the new marking with it, so allies see the unit's current status straight away. The written reports behind those changes keep whatever marking their reporter gave them, so allies read a report's text only where the reporter marked it releasable. We would re-mark our test squad the same way. It is a pretend unit only the product team can see, and matching it to the released unit lets us reproduce any problem an ally runs into. The unit the order left out keeps NOFORN.

**Why it matters (Value 3 of 5).** Allies already read our data. After the change, this unit's reports mean something to them: they see which reportable changed, to what status and when, from the same data as every other reader, which is what publishing once is for. It is one unit's reports that become useful to them, so the value is middling rather than high.

**How sure we are (Confidence 100%).** The order names the unit, and the product owner has confirmed it covers every status change the unit has recorded. We have released other units to allies the same way before, and we know the platform's markings hide and show data as they should.

**How hard it is (Complexity 1 of 5).** A change to the classification settings of one unit and the test squad, which we can make now. No new feature. Once the lists of what each unit reports are data, under Epic 23, *Keep each unit's list of systems as data, not code*, an order like this is a data change, made by whoever maintains the product with the platform's own tools, or through the form described under Epic 38, *Add my unit's reportables without the product team*, by someone the product owner names.

**What we are assuming.** That reporters at the released unit will now mark their reports REL TO FVEY as well. If they keep marking them NOFORN, allies will see each status change but not the reason behind it, so we will count how many reports still carry NOFORN after the change.

**Next step.** Make the change. It is at the top of our backlog.

---

## Epic 26 — Get the problems I report fixed after handoff

Value 5 · Confidence 80% · Complexity 3 · Score 1.33

**The problem.** Leadership is exploring handing the product from Rise8 to another team. That team would not have built it and would not write code. When a reporter tells them something is wrong, they need to know what the product is made of, where to look for the cause, what they must never change, and who to pass a problem to when they can't fix it themselves. Without that, problems stay open and reporters go back to phone and email.

**What we would do.** Four things, all kept in Warp Core beside the product. A map that says, for everything a reporter sees on a unit's page, which part of the platform is behind it and what it does. A triage guide, linked from every problem notification, with the likely cause, where to look and the fix for each kind of problem in the bug reports and incidents so far, and each new kind reporters send. It is written for someone who knows Palantir Foundry, the platform Warp Core runs on. Most triage needs coding experience, so where a fix needs code, the guide says so and who to pass it to. The guide also holds a short list of what must never be changed: a submitted report, a field in the data commands read, or a unit's classification without an order. An escalation list naming who fixes what the team can't: the platform owners, the owners of the sign-in and permissions service, and whoever owns each part of the product built with code. And the new team's access, set up and checked before handoff. Then a handover period in which Rise8 and the new team fix reported problems together, recording each fix and whether the team could have made it alone, until they can.

**Why it matters (Value 5 of 5).** This is what makes the product self-sustaining. It covers every reporter, every problem, for as long as the product runs after handoff. Without it, the way reporters report problems from inside the product, Epic 24, *Tell the team that runs the product when something is wrong*, leads nowhere.

**How sure we are (Confidence 80%).** Leadership is exploring the handoff, and the problem has already happened once. In summer 2026 an update to the sign-in and permissions service stopped several units reporting for a day or two, until Rise8 recreated the groups and permissions the new version expected. A team without engineers could not have done that. What we are less sure of is whether the new team can learn to fix everything else without Rise8, which only the handover period will show, since most triage needs coding experience. The map and the guide pay off whoever maintains the product, Rise8 included after months away, so our confidence holds though the handoff isn't decided.

**How hard it is (Complexity 3 of 5).** No new feature code. The triage guide can start now, from the bug reports and incidents that have come in so far. But most triage needs coding experience, so the guide takes a team that doesn't write code only so far, and passes the rest on. Access and escalation need agreement from several owners outside the team, and we don't know how long the handover period needs to be.

**What we are assuming.** That every part of the product built with code, such as the live permission check, the link to the sign-in and permissions service, the dashboards and the automated tests, will have an owner after handoff. Who that is, is a decision for S9LA's leadership, set out in our options brief on who maintains the product. It could be Rise8 on a small retainer, the platform developers who already build CSpOC's and NSDC's products, another contractor, or a named owner for each part. Without one, a fault in such a part has nobody to fix it. We are also assuming the new team will be cleared for everything every unit reports, and that, at minimum, it knows Palantir Foundry, because the triage guide is written for someone who does. If it doesn't, it can't follow the guide, and the handover period would have to teach the platform. Nobody can check either until the product owner names the team.

**Next step.** Rise8 writes the map and starts the triage guide now, from the bug reports and incidents that have come in so far, then starts the handover period. Neither the map nor the guide waits on a decision. Before handoff, we need S9LA's leadership to decide who owns the parts built with code, so the escalation list names the right owners, and the name of the team taking over, so we can check its clearances and its Foundry experience.

---

## Epic 23 — Keep each unit's list of systems as data, not code

Value 5 · Confidence 50% · Complexity 2 · Score 1.25

**The problem.** What a unit reports changes over time. It takes on a new system, retires one, or moves under a new command, and each command has its own set of status levels. These changes come less than once a quarter, usually as a batch, and each has taken the product team a few days, because the list of what each unit reports lives partly in the product's code, so every change needs an engineer and a release. Until it is made, the reporter reports the new system the old way and it is missing from the data commands read. Whoever maintains the product, a change that needs code waits longest, and if the product were handed to a team that doesn't write code, it could wait until an engineer is found.

**What we would do.** Move the list of each unit, what it reports, the status levels each item allows and its classification out of the product's code and into data in Warp Core, which the product reads. Most of that is configuration, and nothing changes for the reporter. But a unit reports from its own page, so a unit added only as data would have nowhere to report from. So we want the product to generate a new unit's page from its data too. We don't know yet whether the platform's low-code tools can do that, but we want to try. Afterwards the product team changes a unit's list with the platform's own data tools, with no engineer, though each change still goes out in a release. A retired item is no longer offered to reporters, but its history stays. The real status levels are classified and are entered only in the live Secret system.

**Why it matters (Value 5 of 5).** On its own, little: these changes come less than once a quarter. Its value is in what it makes possible, toward a product that is *self-sustaining* and *mission relevant*. Every unit we add under Epic 32, *Get status from every unit my command needs*, reports through it, starting with the electronic warfare units CFC is presenting to component commands, which are joining now. Those units are its first real test. A team that doesn't write code could keep the lists up to date, if the product is handed over. An order to re-mark a unit's classification, like Epic 33, *See the status of units released to allies*, becomes a data edit. And a form for people outside the product team, Epic 38, *Add my unit's reportables without the product team*, needs the lists to be data first. Meanwhile, every reportable the product is missing, and every requirement it misses, leaves a gap in the data commands read.

**How sure we are (Confidence 50%).** The component commands confirm that whole units must be added, starting with the electronic warfare units joining now, each with what it reports and a page to report from. The product team knows how often these changes come, because it has made every one so far. We have not confirmed which of them must reach the product quickly, or what a missing item costs the unit and its commands in the meantime, and nobody has yet made every kind of change with the platform's data tools alone. And we don't know whether the platform can generate a unit's page from its data, or how hard that is, until we try it.

**How hard it is (Complexity 2 of 5).** Moving the lists out of code into data that the rest of the product reads is simple. Generating a new unit's page from its data is what makes it more than configuration, and nobody has tried it on the platform yet. Adding a restricted item needs someone cleared for it. We keep it at 2 because we try the page first, on a test unit, and that is a clear place to stop: if it can't be done, we stop there, and every unit already in the product keeps its page.

**What we are assuming.** That every change to the lists, including re-marking an item's classification, can be made with the platform's own data tools and no code. We will check by making one change of each kind on our test squad, and if one still needs code, we move that into data too. That the platform's low-code tools can generate a unit's page from its data. If they can't, each new unit needs a page built for it, so adding a unit waits on our team. We will find out by building it for a test unit. And that a team taking over, if there is one, can use those tools, which we will check with them before any handoff.

**Next step.** Build it: move the lists out of code and into data, then try generating a new unit's page from its data. While we build, we want to know what a missing item costs today, so we will ask the reporters and watch officers of the units whose lists changed most recently what it cost them, and ask the product owner which changes must reach the product quickly. That gives us something to compare against once the lists are data.

---

## Epic 14 — Get my report published even when publishing fails

Value 5 · Confidence 80% · Complexity 4 · Score 1.00

**The problem.** When a reporter submits a report, the product saves it and then pushes it to the published data that commands read. If that push fails, nobody is told and nothing tries again, so a command may never see the change. It has happened: for a time, reports stopped reaching the TOP SECRET network. Our activity dashboard caught that, because it watches for a whole network going quiet, but it can't see one report that failed.

**What we would do.** When a push fails for a reason that clears on its own, such as a timeout, the product tries again by itself, waiting a little longer each time, and never publishes the same version twice. When the tries run out, or the fault is one that trying again can't clear, the product team is told, with the report, the error and the steps to fix it in Warp Core's own tools, so a non-engineer can follow them. One fault that fails many reports sends one message listing them, with a reminder while it lasts, not a message per report. The product records every attempt, so we can see what fails and how often. Reports for the same system go out in the order they were submitted, so a retried report never overwrites a newer one. The reporter sees "Not published yet" and that the product is retrying.

**Why it matters (Value 5 of 5).** Every report to every command passes through this step, and a failed one means no command sees the change. It goes to the heart of publishing once and keeping the data up to date.

**How sure we are (Confidence 80%).** Publishing has failed, and the product team judges it can catch a failure and retry inside the product. But nobody has yet watched how publishing fails on Warp Core Secret, and we don't know whether the team after handoff can fix a publishing fault without code.

**How hard it is (Complexity 4 of 5).** The team expects catching and retrying to be straightforward, which keeps this from a 5. Even so, it needs notifications a non-engineer can act on, one message per fault, and each report published exactly once and in order, on a platform whose failures we haven't watched yet.

**Next step.** We are building the retry now, as a probe: catch the failure where the report is pushed, retry there, and record every attempt. We build it on the NIPR copy of the product first. Doing this shows us how publishing fails more cheaply than asking the platform's owners, and it can be taken out again if the platform gives us no way to catch a failure. The ordering, the grouped notifications and the reporter's view follow once it works.

---

## Epic 24 — Tell the team that runs the product when something is wrong

Value 2 · Confidence 50% · Complexity 1 · Score 1.00

**The problem.** Every unit page already has a feedback tool, and reporters have used it to report problems. But it doesn't record which unit or page the reporter was on, so the team has to ask. It notifies the team only inside the product, where a problem waits until someone looks: when submitting broke, reporters' problems waited several days, because one person checked, two days a week. It refuses at least one signed-in user with an error about a "Group" that doesn't say what to change, and we don't know whether it refuses reporters too. And the reporter can't see what became of their problem. After handoff, reporters may not know who the new team is or how to reach them.

**What we would do.** Make sure every signed-in reporter can send a problem, whatever groups they hold. Record the unit, the page, the reporter and the time with each problem. Show each reporter the problems they have sent and whether each is open, fixed or withdrawn.

**Why it matters (Value 2 of 5).** A little, toward a product that sustains itself. The tool already exists, so what is left saves the team a question and the reporter a follow-up. It is also how a failure in recording a status change reaches the team, since that step isn't monitored.

**How sure we are (Confidence 50%).** Whether the missing pieces are needed is our belief. Each ships as a small probe that counts its own use, so we learn as we go rather than ask first.

**How hard it is (Complexity 1 of 5).** The form is built. The rest is within Warp Core's low-code tools, unless the refusal turns out to come from the sign-in and permissions service.

**Next step.** Fix the refusal first and find its cause. Then record the unit and page, and count how often the team actually uses them. Then the reporter's list, counting how often reporters open it. Anything nobody uses, we take out again.

---

## Epic 27 — See the drafts I left waiting

Value 2 · Confidence 50% · Complexity 1 · Score 1.00

**The problem.** Once a reporter has phoned the command with a status change, the timing rules are met and the draft report in the product has no deadline of its own. Drafts are listed newest first, in a list that can be collapsed, so each new draft pushes older ones down until they are out of sight. In the product's data from March to July 2026, the typical draft was submitted within about two minutes of its status change, but some waited hours or days. Meanwhile readers such as HQ see an old status and ask the unit for their own copy.

**What we would do.** Show a unit's stale drafts, those older than a limit the product owner sets, above the list, oldest first, and show how many there are even when the list is collapsed.

**Why it matters (Value 2 of 5).** It helps keep the data up to date, but only for the drafts that wait. Nearly all the delay we measured comes before the change is recorded at all, which this doesn't touch.

**How sure we are (Confidence 50%).** The product owner confirms old drafts sink out of sight, and the data shows most drafts don't wait. How many do, and whether they wait because they are buried rather than left on purpose, is our belief until we try it.

**How hard it is (Complexity 1 of 5).** A view and a count, built with low-code tools, which can be taken down again.

**Next step.** Ship it as a probe and count stale drafts before and after. Then ask watch officers at the commands whether the reports that waited were ones they needed sooner. If few drafts were stale to begin with, we drop the epic.

---

## Epic 29 — Warn me before I classify a report lower than its reportable

Value 2 · Confidence 50% · Complexity 1 · Score 1.00

**The problem.** A reporter can mark a report at a lower classification than the system it is about. A reader cleared only for the report's level then sees the text of the report but not which system it concerns or its new status. Nobody has named a reason to do this on purpose, so we think it is a mistake.

**What we would do.** Warn the reporter on the draft that readers cleared only for that level will see the text but not the status change, and let them submit anyway.

**Why it matters (Value 2 of 5).** A little, toward every reader getting the whole report. It affects only reports marked lower than their system, which we believe are rare mistakes.

**How sure we are (Confidence 50%).** Nobody knows why a reporter would do this deliberately, and we haven't asked.

**How hard it is (Complexity 1 of 5).** One comparison of two classifications and a warning, within the low-code tools, which can be taken down again.

**Next step.** Ship the warning as a probe and count the reports marked lower than their system before and after. If none were mistakes, we drop the epic.

---

## Epic 21 — Say why I invalidated a report

Value 2 · Confidence 50% · Complexity 1 · Score 1.00

**The problem.** When a reporter invalidates a report because its system, status or time was wrong, readers see only that it is invalid. They can't tell why, or whether a corrected report is coming, so they may phone the unit in the middle of an incident.

**What we would do.** Ask for a reason when a report is invalidated, require it, and publish it with the invalidated version.

**Why it matters (Value 2 of 5).** A little. Invalidations should be rare, and the value is the calls it saves.

**How sure we are (Confidence 50%).** We haven't confirmed the problem with readers. Invalidation is live, so we can count the calls now. We can't test this one by shipping it, because the reason would be a new field in the data commands build on, and once they build on a field we can't take it back.

**How hard it is (Complexity 1 of 5).** One required field on a version the product already saves and publishes.

**What we are assuming.** That a field added on the SECRET network crosses safely to the TOP SECRET network before that network has the change. The one time reports stopped crossing, the only command reading there kept each unit's current status, which is all it uses. Even so, we will ask Palantir how to add a field safely before we add one.

**Next step.** Count the calls and messages readers get about invalidated reports.

---

## Epic 32 — Get status from every unit my command needs

Value 5 · Confidence 50% · Complexity 3 · Score 0.83

**The problem.** Only the units that use the product publish their status. For every other unit a command depends on, its watch officers still get status by phone, chat or email, and each of those units is asked by every command that needs it. The component commands that the electronic warfare units now joining the product are presented to get those units' status second-hand today, from other commands' reporting, other people and operations pages. Today the product team adds each new unit by hand, which doesn't grow with the number of units and won't outlast Rise8.

Those component commands build their dashboards on Maven, the joint force's instance of Palantir's platform, where the combatant commands build theirs too. Their dashboards show that a unit's system is down, but not why, so their staff learn the reason second-hand. One component command told us this on 30 September 2026. Its staff pull status from many places, including chat, three times a week to brief their commander, and a new operations cell with a small staff updates its status page on Maven by hand from each status email, which it says it can't keep up as its units grow. Every report a unit publishes already says why the status changed, what it means for the mission, what the unit is doing about it and when it expects to be back, with every earlier version. Our data already reaches Maven, and Palantir tells us the way the product publishes makes sending the full reports there simple, but nobody has checked that they arrive.

**What we would do.** Let the product team add a unit with what it reports and the command that has tactical control of it, as data, with the platform's own tools and no change to the code, though it still goes out in a release. The unit's reporters report from a page the product generates from the unit's data, under Epic 23, and get permission through the sign-in and permissions service, as every reporter does. A unit that stops reporting is retired and keeps its history. And make sure the full published reports reach Maven, every version with its fields and the latest marked, beside the current status that already arrives, with no field added or changed. Because of what Palantir tells us, this should be a check rather than new work. Each report keeps its classification on Maven, so a user sees only what they are cleared for. Building the click-through from a status to its report, in the command's own dashboard, is the command's to do, as it is for every other reader.

**Why it matters (Value 5 of 5).** Every command, for every unit it needs that doesn't publish yet, and each of those units, which then reports once instead of to everyone who asks. Once the electronic warfare units report and their reports reach Maven, the component commands they are presented to read each unit's status, and why, from the unit's own account. This is how the data grows into the enterprise's source of unit status, reaches the combatant commands, and keeps growing without Rise8.

**How sure we are (Confidence 50%).** Our talks with the component commands that the electronic warfare units are presented to are promising: they need those units' status, and get it second-hand today. Two groups of staff at one of them confirmed they learn why a unit is down second-hand. What we don't know yet is exactly which units, and which of their statuses, each command needs, and most other commands are still to meet. And how hard it is to add a unit rests on Epic 23 generating the unit's page, which we won't know until we try it.

**How hard it is (Complexity 3 of 5).** It rests on Epic 23 working, page and all, which raises it from 2. Once the lists are data under Epic 23, *Keep each unit's list of systems as data, not code*, adding a unit is a data change, plus recording its command, setting up its reporters' permissions, and the unit's own page, which we want Epic 23 to generate from the unit's data. We don't know whether a product team without Rise8 can onboard a unit without help. Palantir tells us the way the product publishes makes sending its data to another instance of its platform simple, and this adds no field. Maven and Warp Core are both Palantir Foundry, so each report's classification controls who sees it on Maven as it does on Warp Core.

**What we are assuming.** That the units CFC is presenting to the component command will start reporting through the product once their command can read what it needs; they have told us they won't switch before then. That the command has a team with the time to build its own view of the reports, which its small new operations cell makes us less sure of. And that readers there know what each status level means. Its staff asked us what a white status on their pages means, so we will ask its watch officers what they take each colour to mean.

**Next step.** Make sure the full reports reach Maven, which should be a check rather than new work, and add the first electronic warfare units once Epic 23, *Keep each unit's list of systems as data, not code*, has moved units' lists into data. Meanwhile, keep gathering which units, and which of their statuses, the component commands need, starting with those the electronic warfare units are presented to, and ask other commands beyond CSpOC and NSDC as we meet them. We are keeping this epic. Their answers decide which units we add first, and tell us how commands get those units' status today, so we can show the difference once the units publish. Alongside, review the command's pages from the links its staff send us, to see where they learn why a unit is down today, and ask its staff who would build their view of the reports and what each colour on their pages means.

---

## Epic 35 — Keep reporting when a behind-the-scenes change goes wrong

Value 2 · Confidence 80% · Complexity 3 · Score 0.53

**The problem.** A change reporters can see can already be switched on or off for chosen people. A change behind the scenes, such as a new version of the step that records a status change or a new notification, can only be undone by rebuilding and releasing the product. In 2026 one such release, notifications to watch officers, stopped every reporter in the group it went to from reporting for seven days, mostly because nobody knew. Since then, failure notifications and automated end-to-end tests catch that kind of fault much sooner.

**What we would do.** Put each behind-the-scenes change behind a switch, a feature flag, that gives the change only to a chosen group of users. Everyone else keeps what they had, and so does anyone the product can't check. The team adds or removes users without a release, empties the group to switch the change off, and removes the flag once the change has reached everyone. A change to shared data, such as a new field in the data commands read, can't go behind a flag.

**Why it matters (Value 2 of 5).** A little, toward a product that keeps working. With today's safeguards a flag would have saved only the time from finding the fault to undoing it. Most of the changes we plan are ones reporters see, which we can already switch, or new fields, which a flag can't hold back. The two behind-the-scenes changes on this roadmap, retrying a failed publish and starting a draft from a system's own status, run with no user to check.

**How sure we are (Confidence 80%).** We counted it from our records of the year's faults and our planned changes rather than asking reporters. Our proof of concept showed that adding or removing a user switches the change for them at once. It did not show that a flag contains a change that overloads something every user shares, or what flags cost to keep.

**How hard it is (Complexity 3 of 5).** A shared check, a call in each flagged change, and tests for users in and out of the group, failed look-ups, shared systems and switching off. Each flag adds clean-up work, and a check built with code needs an owner after handoff.

**Next step.** Nothing, until S9LA's leadership decides whether to fund a limited pilot. We recommend against one for now. If leadership chooses a pilot, it would first test whether a change tried on one user can still overload something shared, and record the hours flags really take.

---

## Epic 18 — Show me how to fix a wrong status change on a draft

Value 1 · Confidence 50% · Complexity 1 · Score 0.50

**The problem.** Once a status change is recorded, its system, status and time are locked on the draft. A reporter who gets one wrong finds the field locked and may not know that the fix is to dismiss the draft and record the change again.

**What we would do.** When a reporter tries to change a locked field, tell them to dismiss the draft and record a new change, offer both, and warn that what they have typed won't carry over.

**Why it matters (Value 1 of 5).** None of the vision directly. It helps only reporters who get a change wrong before submitting, and those mistakes get fixed today, just more slowly.

**How sure we are (Confidence 50%).** We haven't confirmed that reporters get stuck.

**How hard it is (Complexity 1 of 5).** Guidance and a warning on top of actions the product already has.

**Next step.** Ship the guidance as a probe and count requests for help with a locked field before and after.

---

## Epic 20 — Get a draft from a system's own status

Value 4 · Confidence 50% · Complexity 5 · Score 0.40

**The problem.** A status change reaches the product only when a reporter notices it and types it in, with every field, while working the incident. Some systems may already record their own status, but we don't know which, where that data is kept, who owns it, or whether the product can reach it. If they do, reporters are typing changes the product could have received, and the change waits on them.

**What we would do.** For a system that reports its own status, receive each change and start the draft from it, with whatever fields its data can fill in. The reporter checks it, fills in the rest and submits or dismisses it as usual. Nothing is published until the reporter submits.

**Why it matters (Value 4 of 5).** This is the biggest lever we know of on keeping the data up to date. In the product's data from March to July 2026, nearly all of the delay between an incident and its report came before the reporter recorded the change. Readers want it too. On 30 September 2026 a component command receiving its first units asked for their reporting to be automated from the start, a former commander called assembling these reports a waste of time, and the command's operations cell said a system believed to be working when it isn't puts the mission at risk, and that a report days after the change is not acceptable. It only helps for systems that report their own status, and it is worth most if their late changes are ones commands needed sooner.

**How sure we are (Confidence 50%).** We don't know whether any system reports its own status, where that data is or who owns it, what it holds, or whether it can be connected without code. So we don't yet know where to start.

**How hard it is (Complexity 5 of 5).** A connection for each system, on data and interfaces we haven't seen, that the team must keep working after handoff. We can't size it until we know where to start.

**What we are assuming.** That reporters record a change only after phoning the command, so the delay is the call. That the time of incident reporters enter is when the status really changed, not when they typed it; if it isn't, our data understates how late reports are. That a few units cause most of the long delays. And that the late reports include ones commands needed sooner.

**Next step.** Find out why reports are late before building anything. We will pull the recording delay of every report from the product's data and ask reporters at the slowest units what happens between the incident and recording it. If the cause is something this epic doesn't fix, we rescore or rewrite it. Then find which systems report their own status.

---

## Epic 38 — Add my unit's reportables without the product team

Value 3 · Confidence 50% · Complexity 4 · Score 0.38

**The problem.** Once the lists of what each unit reports are data, under Epic 23, *Keep each unit's list of systems as data, not code*, the product team can change them with the platform's own data tools. People outside the product team can't be given those tools: they assume someone who knows the product's data, they would let a mistake through, such as an item with the wrong classification, which could show it to someone not cleared for it, and they would open all of the product's data to anyone who makes one change. So every change still waits on the product team, and the data grows only as fast as it does.

**What we would do.** A form in the product through which a person the product owner names, at a command or a unit, adds an item to a unit's list with its kind, status levels and classification, changes the levels an item allows, or retires one, with no code change, though each change still goes out in a release. The form refuses an item with anything missing, offers only the classifications the person is cleared for, lets each named person change only their own units, and records who made each change and when.

**Why it matters (Value 3 of 5).** It takes the product team out of the gate on what units report, so the data can grow without it, which is the part of the vision that says the product sustains itself. But the changes are rare, and it helps only if someone outside the product team is named to make them, which is leadership's choice between the options for who maintains the product.

**How sure we are (Confidence 50%).** It is only our belief that anyone outside the product team would keep the lists up to date. The people we meet at commands build views, they don't maintain inputs. And our engineers judge that a form safe enough for them could be very hard to build.

**How hard it is (Complexity 4 of 5).** A form with guards on every field, limited to named people and their units, that must apply the platform's classification markings correctly. Our engineers expect that to be very hard with the platform's low-code tools, and it rests on a decision leadership hasn't made yet. It also waits for Epic 23's data.

**What we are assuming.** That a form safe enough for people outside the product team can be built with the platform's low-code tools. If it can't, it would need code, and then an owner for that code after any handoff, and we would rescore this. We will know once we start building it.

**Next step.** Ask the product owner, as part of deciding who maintains the product, whether anyone outside the product team will keep the lists up to date. If nobody will, we drop this epic.

---

## Epic 13 — Know my report was published

Value 2 · Confidence 50% · Complexity 3 · Score 0.33

**The problem.** After submitting, a reporter can't tell whether the report reached the data commands read. Few reporters phone a command to check, and few submit the same report twice. We think they take it on trust.

**What we would do.** Show each submitted report as "Publishing" until it appears in the published data, then "Published" with the time. This covers the SECRET network only: nothing comes back down from the TOP SECRET network, so the product can't show that a report arrived there.

**Why it matters (Value 2 of 5).** A little. It saves few calls or duplicate reports. What it gives reporters is certainty, from the product rather than on trust, that commands can see their report.

**How sure we are (Confidence 50%).** Only our belief that reporters want to be sure.

**How hard it is (Complexity 3 of 5).** Reading back whether a report has been published is simple, adds nothing to the data, and can be taken down. Reading back the time it was published is much harder, so we would build that only once the problem is confirmed. Showing a failed report being retried belongs to Epic 14, *Get my report published even when publishing fails*.

**Next step.** Ship "Publishing" and "Published" as a probe, and ask reporters how sure they are that their reports reach commands, before and after. If they are already sure and can say how they know, we take it down.

---

## Epic 19 — Link a status change to the change that caused it

Value 2 · Confidence 50% · Complexity 3 · Score 0.33

**The problem.** One incident can change several things a unit reports, for instance when a unit's overall capability drops because one system failed. Reporters already record and submit those changes together, but each reaches readers as its own report, and the reporter explains the connection in each report's reason or by phone. No reader has asked for the reports to be grouped.

**What we would do.** Let the reporter choose, when recording a change, another of the unit's submitted changes as its cause, and publish the link with the report.

**Why it matters (Value 2 of 5).** A little. It would serve a reader who wants to see which reports share an incident, perhaps for later analysis. Watch officers need each system's latest status, not the incident.

**How sure we are (Confidence 50%).** We don't know who would use the link or why. We also haven't confirmed that a unit's OPSCAP and SYSCAP items are independent of each other, which this design assumes.

**How hard it is (Complexity 3 of 5).** A new field in the data commands build on, and a design that changes if the items turn out to be nested.

**Next step.** Ask watch officers and other readers whether they need to see which reports share an incident, and count how many published reasons already refer to another system's change. If nobody does, we drop the epic.

---

## Epic 37 — See which part of a system is broken

Value 2 · Confidence 50% · Complexity 3 · Score 0.33

**The problem.** A system's status says the whole system is degraded. Which part is broken appears only if the reporter types it in the reason, in their own words, so a command's dashboard can't show it beside the status or count how often the same part fails, and the watch officer asks the unit or CSpOC. A component command asked for this on 30 September 2026.

**What we would do.** Give each system an agreed list of its parts, kept in the live Secret system because the list itself may be sensitive, and let the reporter pick the broken parts from it as an optional field on the report. The field is published with each version, and only to users cleared for the system.

**Why it matters (Value 2 of 5).** A little, toward mission relevance. It applies to system reports only, one reader has asked, and the reason may already name the part.

**How sure we are (Confidence 50%).** One reader's request. We don't know whether reasons already name the part, or whether other readers need it as a value their dashboards can count.

**How hard it is (Complexity 3 of 5).** A list of parts for each system, the field, and a new field in the data commands build on, which can't be taken back and must also cross to the TOP SECRET network.

**Next step.** Count how many published reasons already name a part, wait for the command's written requirements, and ask watch officers at two commands. Because a published field can't be taken back, we ask before we build.

---

## Epic 17 — See how long a draft has been waiting

Value 1 · Confidence 50% · Complexity 2 · Score 0.25

**The problem.** While a draft waits, the reporter has to work out for themselves how long it has been since the incident. In a busy incident they can lose track and phone the command too early or too late for the timing rules, which at their strictest allow about five minutes.

**What we would do.** Show on each draft how long it has been since the time of incident, ticking up while the page is open.

**Why it matters (Value 1 of 5).** None of the vision directly. It helps the reporter time a phone call, which doesn't make the data any more up to date or far-reaching. And if reporters record a change only after that call, as we believe, there is no draft to show the time on, so it helps nobody.

**How sure we are (Confidence 50%).** Unconfirmed, and reports are submitted long after the required waiting period ends, so showing the time left in it would help nobody.

**How hard it is (Complexity 2 of 5).** One elapsed time per draft, but keeping it ticking without a page reload may need a custom component beyond the low-code tools.

**Next step.** The same question we are asking reporters for Epic 20, *Get a draft from a system's own status*, why reports are late, settles this one. If the call comes before the draft, we drop it.
