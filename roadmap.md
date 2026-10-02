# Roadmap

What we plan to build next for OPSCAP and SYSCAP status reporting, in the order we plan to build it, and why. This version is written for S9LA and the other government stakeholders who follow the work. The product team's working version, with every test case and every reference into the backlog, is [roadmap-detail.md](roadmap-detail.md), and each entry below links to its full detail there.

Everything here is work we have not delivered yet. What the product already does is in [spec.md](spec.md), whose glossary defines the terms we use. Each piece of work is an epic: one problem for one kind of user, and the change we would make to solve it. An epic keeps its number for life, so the number is the quickest way to find it in any of our documents, which is why the numbers below are not in sequence.

## How we rank the work

We give every epic three numbers and work out a score from them. The score sets the order. The numbers are our judgement, not measurements, and we change them as we learn, so the order changes too.

- **Value, from 1 to 5.** How much good the epic does, judged against the vision: a unit publishes its status once and it reaches everyone who needs it. We ask how many users it helps, how often, and how far it moves the product on each of the vision's four parts. *Publish once, reach everyone*: every reader gets the same report from the same data. *Up to date*: the data is only worth what it is current. *Self-sustaining*: the product grows and keeps working without Rise8 or S9LA having to step in. *Mission relevant*: commands and units find in it what they need. An epic that moves none of those directly scores low, however useful it is to someone.
- **Confidence: 50%, 80% or 100%.** How sure we are that the value and the complexity are right. 100% when users or the product owner have confirmed the problem and the platform owners have confirmed the approach. 80% when we have indirect evidence, such as the product's own data. 50% when it is only our belief so far.
- **Complexity, from 1 to 5.** How hard or risky it is to build and to keep working. Leadership is handing the product to a team that will change it only with Warp Core's low-code tools, not by writing code, so anything an epic needs beyond those tools counts against it here. After handoff, nobody could maintain it.
- **Score.** Value × Confidence ÷ Complexity, to two decimal places. A high score means the epic is worth a lot, we are fairly sure of it, and it is cheap. A low score means we doubt the problem, or it is expensive, or both. When scores tie, the higher value goes first, then the lower complexity.

Several epics have a question in front of them that could take them off this list. Where we can, we answer it by shipping a small slice that can be taken out again and watching what reporters do, which is usually quicker and more reliable than asking. We call that a probe. Where a slice can't be undone, for example because it adds a field to the data that commands build their dashboards on, we ask first.

## The order

1. [Epic 33 — See the status of units released to allies](#epic-33--see-the-status-of-units-released-to-allies) · Value 3 · Confidence 100% · Complexity 1 · Score 3.00
2. [Epic 26 — Get the problems I report fixed after handoff](#epic-26--get-the-problems-i-report-fixed-after-handoff) · Value 5 · Confidence 80% · Complexity 3 · Score 1.33
3. [Epic 14 — Get my report published even when publishing fails](#epic-14--get-my-report-published-even-when-publishing-fails) · Value 5 · Confidence 80% · Complexity 4 · Score 1.00
4. [Epic 23 — Report a new reportable without waiting for a release](#epic-23--report-a-new-reportable-without-waiting-for-a-release) · Value 4 · Confidence 50% · Complexity 2 · Score 1.00
5. [Epic 36 — Read why a unit is down, from the source](#epic-36--read-why-a-unit-is-down-from-the-source) · Value 4 · Confidence 50% · Complexity 2 · Score 1.00
6. [Epic 24 — Tell the team that runs the product when something is wrong](#epic-24--tell-the-team-that-runs-the-product-when-something-is-wrong) · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
7. [Epic 27 — See the drafts I left waiting](#epic-27--see-the-drafts-i-left-waiting) · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
8. [Epic 29 — Warn me before I classify a report lower than its reportable](#epic-29--warn-me-before-i-classify-a-report-lower-than-its-reportable) · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
9. [Epic 21 — Say why I invalidated a report](#epic-21--say-why-i-invalidated-a-report) · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
10. [Epic 32 — Get status from every unit my command needs](#epic-32--get-status-from-every-unit-my-command-needs) · Value 5 · Confidence 50% · Complexity 3 · Score 0.83
11. [Epic 35 — Keep reporting when a behind-the-scenes change goes wrong](#epic-35--keep-reporting-when-a-behind-the-scenes-change-goes-wrong) · Value 2 · Confidence 80% · Complexity 3 · Score 0.53
12. [Epic 18 — Show me how to fix a wrong status change on a draft](#epic-18--show-me-how-to-fix-a-wrong-status-change-on-a-draft) · Value 1 · Confidence 50% · Complexity 1 · Score 0.50
13. [Epic 20 — Get a draft from a system's own status](#epic-20--get-a-draft-from-a-systems-own-status) · Value 4 · Confidence 50% · Complexity 5 · Score 0.40
14. [Epic 13 — Know my report was published](#epic-13--know-my-report-was-published) · Value 2 · Confidence 50% · Complexity 3 · Score 0.33
15. [Epic 19 — Link a status change to the change that caused it](#epic-19--link-a-status-change-to-the-change-that-caused-it) · Value 2 · Confidence 50% · Complexity 3 · Score 0.33
16. [Epic 37 — See which part of a system is broken](#epic-37--see-which-part-of-a-system-is-broken) · Value 2 · Confidence 50% · Complexity 3 · Score 0.33
17. [Epic 17 — See how long a draft has been waiting](#epic-17--see-how-long-a-draft-has-been-waiting) · Value 1 · Confidence 50% · Complexity 2 · Score 0.25

---

## Epic 33 — See the status of units released to allies

Value 3 · Confidence 100% · Complexity 1 · Score 3.00 · [Full detail](roadmap-detail.md#epic-33--see-the-status-of-units-released-to-allies)

**The problem.** Everything two units report was marked SECRET with the NOFORN caveat, so allied watch officers who read our data could see nothing of either unit. An order has now released one of the two to allies. Reporters can't change a unit's classification markings themselves, so the product team has to.

**What we would do.** Re-mark everything that unit reports on from NOFORN to REL TO FVEY, the caveat that releases data to the Five Eyes allies, since data can't be released with no caveat at all. Every status change the unit has ever recorded takes the new marking with it, so allies see the unit's current status straight away. The written reports behind those changes keep whatever marking their reporter gave them, so allies read a report's text only where the reporter marked it releasable. We would re-mark our test squad the same way. It is a pretend unit only the product team can see, and matching it to the released unit lets us reproduce any problem an ally runs into. The unit the order left out keeps NOFORN.

**Why it matters (Value 3 of 5).** Allies start reading this unit's status from the same data as every other reader, which is what publishing once is for. It reaches one unit, so the value is middling rather than high.

**How sure we are (Confidence 100%).** The order names the unit, and the product owner has confirmed it covers every status change the unit has recorded. We have released other units to allies the same way before, and we know the platform's markings hide and show data as they should.

**How hard it is (Complexity 1 of 5).** A change to the classification settings of one unit and the test squad, which we can make now. No new feature. After handoff, an order like this would be carried out through the form described under [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release).

**What we are assuming.** That reporters at the released unit will now mark their reports REL TO FVEY as well. If they keep marking them NOFORN, allies will see each status change but not the reason behind it, so we will count how many reports still carry NOFORN after the change. We are also assuming allies will recognise the test squad as not a real unit, which we will ask them.

**Next step.** Make the change. It is at the top of our backlog.

---

## Epic 26 — Get the problems I report fixed after handoff

Value 5 · Confidence 80% · Complexity 3 · Score 1.33 · [Full detail](roadmap-detail.md#epic-26--get-the-problems-i-report-fixed-after-handoff)

**The problem.** Rise8 is handing the product to another team. That team did not build it and will not write code. When a reporter tells them something is wrong, they need to know what the product is made of, where to look for the cause, what they must never change, and who to pass a problem to when they can't fix it themselves. Without that, problems stay open and reporters go back to phone and email.

**What we would do.** Four things, all kept in Warp Core beside the product. A map that says, for everything a reporter sees on a unit's page, which part of the platform is behind it and what it does. A triage guide, linked from every problem notification, with the likely cause, where to look and the fix for each kind of problem reporters have sent, and a short list of what must never be changed: a submitted report, a field in the data commands read, or a unit's classification without an order. An escalation list naming who fixes what the team can't: the platform owners, the owners of the sign-in and permissions service, and whoever owns each part of the product built with code. And the new team's access, set up and checked before handoff. Then a handover period in which Rise8 and the new team fix reported problems together, recording each fix and whether the team could have made it alone, until they can.

**Why it matters (Value 5 of 5).** This is what makes the product self-sustaining. It covers every reporter, every problem, for as long as the product runs after handoff. Without it, the way reporters report problems from inside the product, [Epic 24](#epic-24--tell-the-team-that-runs-the-product-when-something-is-wrong), leads nowhere.

**How sure we are (Confidence 80%).** Leadership has asked for the handoff, and the problem has already happened once. In summer 2026 an update to the sign-in and permissions service stopped several units reporting for a day or two, until Rise8 recreated the groups and permissions the new version expected. A team without engineers could not have done that. What we are less sure of is whether the new team can learn to fix everything else without Rise8, which only the handover period will show.

**How hard it is (Complexity 3 of 5).** No new feature code. But the triage guide can only be written from real problems as reporters send them, access and escalation need agreement from several owners outside the team, and we don't know how long the handover period needs to be.

**What we are assuming.** That every part of the product built with code will have an owner after handoff. Rise8 recommends keeping the shared services and the parts built with code, leaving the new team what is built with low-code tools, but the product owner has not yet agreed, and that is a decision we need. We are also assuming the new team will be cleared for everything every unit reports, which nobody can check until the product owner names the team.

**Next step.** Rise8 writes the map first, then the triage guide from the problems reported so far, then starts the handover period. Alongside, we need the product owner's decision on who owns the parts built with code, and the name of the team taking over.

---

## Epic 14 — Get my report published even when publishing fails

Value 5 · Confidence 80% · Complexity 4 · Score 1.00 · [Full detail](roadmap-detail.md#epic-14--get-my-report-published-even-when-publishing-fails)

**The problem.** When a reporter submits a report, the product saves it and then pushes it to the published data that commands read. If that push fails, nobody is told and nothing tries again, so a command may never see the change. It has happened: for a time, reports stopped reaching the TOP SECRET network. Our activity dashboard caught that, because it watches for a whole network going quiet, but it can't see one report that failed.

**What we would do.** When a push fails for a reason that clears on its own, such as a timeout, the product tries again by itself, waiting a little longer each time, and never publishes the same version twice. When the tries run out, or the fault is one that trying again can't clear, the product team is told, with the report, the error and the steps to fix it in Warp Core's own tools, so a non-engineer can follow them. One fault that fails many reports sends one message listing them, with a reminder while it lasts, not a message per report. The product records every attempt, so we can see what fails and how often. Reports for the same system go out in the order they were submitted, so a retried report never overwrites a newer one. The reporter sees "Not published yet" and that the product is retrying.

**Why it matters (Value 5 of 5).** Every report to every command passes through this step, and a failed one means no command sees the change. It goes to the heart of publishing once and keeping the data up to date.

**How sure we are (Confidence 80%).** Publishing has failed, and the product team judges it can catch a failure and retry inside the product. But nobody has yet watched how publishing fails on Warp Core Secret, and we don't know whether the team after handoff can fix a publishing fault without code.

**How hard it is (Complexity 4 of 5).** The team expects catching and retrying to be straightforward, which keeps this from a 5. Even so, it needs notifications a non-engineer can act on, one message per fault, and each report published exactly once and in order, on a platform whose failures we haven't watched yet.

**Next step.** We are building the retry now, as a probe: catch the failure where the report is pushed, retry there, and record every attempt. We build it on the NIPR copy of the product first. Doing this shows us how publishing fails more cheaply than asking the platform's owners, and it can be taken out again if the platform gives us no way to catch a failure. The ordering, the grouped notifications and the reporter's view follow once it works.

---

## Epic 23 — Report a new reportable without waiting for a release

Value 4 · Confidence 50% · Complexity 2 · Score 1.00 · [Full detail](roadmap-detail.md#epic-23--report-a-new-reportable-without-waiting-for-a-release)

**The problem.** What a unit reports changes over time. It takes on a new system, retires one, or moves under a new command, and each command has its own set of status levels. The product owner gets such a request less than once a quarter, usually as a batch, and each has taken the product team a few days. Until it is made, the reporter reports the new system the old way and it is missing from the data commands read. If the list of what each unit reports lives in the product's code, only an engineer can change it, and after handoff that wait could last until an engineer is found.

**What we would do.** Keep each unit, what it reports, the status levels each item allows and its classification as data in Warp Core, not in code, with a form that the product team, or someone the product owner names, uses to add, change and retire them. No code change, no release. A retired item is no longer offered to reporters, but its history stays. The real status levels are classified and are entered only in the live Secret system.

**Why it matters (Value 4 of 5).** Changes are rare, so the reach is small, but every gap keeps something out of the data, and after handoff it could stay out. Whole units are joining too: the electronic warfare units CFC is presenting to component commands are being added now, each with its own list. The same form is how we would add a new unit under [Epic 32](#epic-32--get-status-from-every-unit-my-command-needs).

**How sure we are (Confidence 50%).** The product owner has confirmed how often these changes come. We have not confirmed which of them must reach the product quickly, what a missing item costs the unit and its commands in the meantime, or whether the team taking over can use the form.

**How hard it is (Complexity 2 of 5).** Data and a form, which the rest of the product then reads. Adding a restricted item needs someone cleared for it.

**Next step.** Ask the product owner, and the reporters and watch officers of the units whose lists changed most recently, what a missing item cost them. Moving these lists out of code can't easily be undone, so we ask before we build. If nothing must reach the product faster than an engineer could manage, we score this down or drop it.

---

## Epic 36 — Read why a unit is down, from the source

Value 4 · Confidence 50% · Complexity 2 · Score 1.00 · [Full detail](roadmap-detail.md#epic-36--read-why-a-unit-is-down-from-the-source)

**The problem.** A component command's dashboards show that a unit's system is down, but not why. Its staff learn the reason second-hand: from CSpOC's reporting, from other people, or from status copied off other commands' pages. One component command told us this on 30 September 2026. Its staff pull status from many places, including chat, three times a week to brief their commander, and a new operations cell with a small staff updates its status page on Maven by hand from each status email, which it says it can't keep up as its units grow. Every report a unit publishes already says why the status changed, what it means for the mission, what the unit is doing about it and when it expects to be back, with every earlier version. Our data already reaches Maven, the joint force's instance of Palantir's platform, where combatant commands and their component commands build their dashboards. What we don't know is whether the full reports reach it, or only each system's current status.

**What we would do.** Send the full published reports to Maven, every version with its fields and the latest marked, beside the current status that already arrives, with no field added or changed. Each report keeps its classification on Maven, so a user sees only what they are cleared for. Building the click-through from a status to its report, in the command's own dashboard, is the command's to do, as it is for every other reader.

**Why it matters (Value 4 of 5).** Every reader that builds on Maven gets the unit's own account of its status, including each component command as CFC presents units to it. It carries publishing once out to the combatant commands and makes the data relevant to their missions.

**How sure we are (Confidence 50%).** Two groups of staff at one component command confirmed the problem. But whether the reports already reach Maven is unknown, and if they do, there is nothing for us to build: the command's team can build its view today, and we would drop this epic.

**How hard it is (Complexity 2 of 5).** S9LA tells us the way the product publishes makes sending its data to another instance of the platform simple, and this adds no field. The one thing we haven't checked is that each report's classification controls who sees it on Maven as it does on Warp Core.

**What we are assuming.** That the units CFC is presenting to the component command will start reporting through the product once their command can read what it needs; they have told us they won't switch before then. That the command has a team with the time to build its own view, which its small new operations cell makes us less sure of. And that readers there know what each status level means. Its staff asked us what a white status on their pages means, so we will ask its watch officers what they take each colour to mean.

**Next step.** Check what reaches Maven today, review the command's pages from the links its staff send us, and put our questions at the session already planned with them on the SECRET network.

---

## Epic 24 — Tell the team that runs the product when something is wrong

Value 2 · Confidence 50% · Complexity 1 · Score 1.00 · [Full detail](roadmap-detail.md#epic-24--tell-the-team-that-runs-the-product-when-something-is-wrong)

**The problem.** Every unit page already has a feedback tool, and reporters have used it to report problems. But it doesn't record which unit or page the reporter was on, so the team has to ask. It notifies the team only inside the product, where a problem waits until someone looks: when submitting broke, reporters' problems waited several days, because one person checked, two days a week. It refuses at least one signed-in user with an error about a "Group" that doesn't say what to change, and we don't know whether it refuses reporters too. And the reporter can't see what became of their problem. After handoff, reporters may not know who the new team is or how to reach them.

**What we would do.** Make sure every signed-in reporter can send a problem, whatever groups they hold. Record the unit, the page, the reporter and the time with each problem. Show each reporter the problems they have sent and whether each is open, fixed or withdrawn.

**Why it matters (Value 2 of 5).** A little, toward a product that sustains itself. The tool already exists, so what is left saves the team a question and the reporter a follow-up. It is also how a failure in recording a status change reaches the team, since that step isn't monitored.

**How sure we are (Confidence 50%).** Whether the missing pieces are needed is our belief. Each ships as a small probe that counts its own use, so we learn as we go rather than ask first.

**How hard it is (Complexity 1 of 5).** The form is built. The rest is within Warp Core's low-code tools, unless the refusal turns out to come from the sign-in and permissions service.

**Next step.** Fix the refusal first and find its cause. Then record the unit and page, and count how often the team actually uses them. Then the reporter's list, counting how often reporters open it. Anything nobody uses, we take out again.

---

## Epic 27 — See the drafts I left waiting

Value 2 · Confidence 50% · Complexity 1 · Score 1.00 · [Full detail](roadmap-detail.md#epic-27--see-the-drafts-i-left-waiting)

**The problem.** Once a reporter has phoned the command with a status change, the timing rules are met and the draft report in the product has no deadline of its own. Drafts are listed newest first, in a list that can be collapsed, so each new draft pushes older ones down until they are out of sight. In the product's data from March to July 2026, the typical draft was submitted within about two minutes of its status change, but some waited hours or days. Meanwhile readers such as HQ see an old status and ask the unit for their own copy.

**What we would do.** Show a unit's stale drafts, those older than a limit the product owner sets, above the list, oldest first, and show how many there are even when the list is collapsed.

**Why it matters (Value 2 of 5).** It helps keep the data up to date, but only for the drafts that wait. Nearly all the delay we measured comes before the change is recorded at all, which this doesn't touch.

**How sure we are (Confidence 50%).** The product owner confirms old drafts sink out of sight, and the data shows most drafts don't wait. How many do, and whether they wait because they are buried rather than left on purpose, is our belief until we try it.

**How hard it is (Complexity 1 of 5).** A view and a count, built with low-code tools, which can be taken down again.

**Next step.** Ship it as a probe and count stale drafts before and after. Then ask watch officers at the commands whether the reports that waited were ones they needed sooner. If few drafts were stale to begin with, we drop the epic.

---

## Epic 29 — Warn me before I classify a report lower than its reportable

Value 2 · Confidence 50% · Complexity 1 · Score 1.00 · [Full detail](roadmap-detail.md#epic-29--warn-me-before-i-classify-a-report-lower-than-its-reportable)

**The problem.** A reporter can mark a report at a lower classification than the system it is about. A reader cleared only for the report's level then sees the text of the report but not which system it concerns or its new status. Nobody has named a reason to do this on purpose, so we think it is a mistake.

**What we would do.** Warn the reporter on the draft that readers cleared only for that level will see the text but not the status change, and let them submit anyway.

**Why it matters (Value 2 of 5).** A little, toward every reader getting the whole report. It affects only reports marked lower than their system, which we believe are rare mistakes.

**How sure we are (Confidence 50%).** Nobody knows why a reporter would do this deliberately, and we haven't asked.

**How hard it is (Complexity 1 of 5).** One comparison of two classifications and a warning, within the low-code tools, which can be taken down again.

**Next step.** Ship the warning as a probe and count the reports marked lower than their system before and after. If none were mistakes, we drop the epic.

---

## Epic 21 — Say why I invalidated a report

Value 2 · Confidence 50% · Complexity 1 · Score 1.00 · [Full detail](roadmap-detail.md#epic-21--say-why-i-invalidated-a-report)

**The problem.** When a reporter invalidates a report because its system, status or time was wrong, readers see only that it is invalid. They can't tell why, or whether a corrected report is coming, so they may phone the unit in the middle of an incident.

**What we would do.** Ask for a reason when a report is invalidated, require it, and publish it with the invalidated version.

**Why it matters (Value 2 of 5).** A little. Invalidations should be rare, and the value is the calls it saves.

**How sure we are (Confidence 50%).** We haven't confirmed the problem with readers. Invalidation is live, so we can count the calls now. We can't test this one by shipping it, because the reason would be a new field in the data commands build on, and once they build on a field we can't take it back.

**How hard it is (Complexity 1 of 5).** One required field on a version the product already saves and publishes.

**What we are assuming.** That a field added on the SECRET network crosses safely to the TOP SECRET network before that network has the change. The one time reports stopped crossing, the only command reading there kept each unit's current status, which is all it uses. Even so, we will ask Palantir how to add a field safely before we add one.

**Next step.** Count the calls and messages readers get about invalidated reports.

---

## Epic 32 — Get status from every unit my command needs

Value 5 · Confidence 50% · Complexity 3 · Score 0.83 · [Full detail](roadmap-detail.md#epic-32--get-status-from-every-unit-my-command-needs)

**The problem.** Only the units that use the product publish their status. For every other unit a command depends on, its watch officers still get status by phone, chat or email, and each of those units is asked by every command that needs it. Today the product team adds each new unit by hand, which doesn't grow with the number of units and won't outlast Rise8.

**What we would do.** Let the product team, or someone the product owner names, add a unit with what it reports and the command that has tactical control of it, through the form described under [Epic 23](#epic-23--report-a-new-reportable-without-waiting-for-a-release), with no release. The unit's reporters get permission through the sign-in and permissions service, as every reporter does. A unit that stops reporting is retired and keeps its history.

**Why it matters (Value 5 of 5).** Every command, for every unit it needs that doesn't publish yet, and each of those units, which then reports once instead of to everyone who asks. This is how the data grows into the enterprise's source of unit status, and keeps growing without Rise8.

**How sure we are (Confidence 50%).** It is our belief that commands need status from units that don't publish yet. Most commands are still to meet.

**How hard it is (Complexity 3 of 5).** It needs the form from Epic 23 first, and we don't know whether someone outside Rise8 can onboard a unit without help.

**Next step.** Ask the commands beyond CSpOC and NSDC which units they need status from that don't publish yet, as we meet them. If none, we drop the epic.

---

## Epic 35 — Keep reporting when a behind-the-scenes change goes wrong

Value 2 · Confidence 80% · Complexity 3 · Score 0.53 · [Full detail](roadmap-detail.md#epic-35--keep-reporting-when-a-behind-the-scenes-change-goes-wrong)

**The problem.** A change reporters can see can already be switched on or off for chosen people. A change behind the scenes, such as a new version of the step that records a status change or a new notification, can only be undone by rebuilding and releasing the product. In 2026 one such release, notifications to watch officers, stopped every reporter in the group it went to from reporting for seven days, mostly because nobody knew. Since then, failure notifications and automated end-to-end tests catch that kind of fault much sooner.

**What we would do.** Put each behind-the-scenes change behind a switch, a feature flag, that gives the change only to a chosen group of users. Everyone else keeps what they had, and so does anyone the product can't check. The team adds or removes users without a release, empties the group to switch the change off, and removes the flag once the change has reached everyone. A change to shared data, such as a new field in the data commands read, can't go behind a flag.

**Why it matters (Value 2 of 5).** A little, toward a product that keeps working. With today's safeguards a flag would have saved only the time from finding the fault to undoing it. Most of the changes we plan are ones reporters see, which we can already switch, or new fields, which a flag can't hold back. The two behind-the-scenes changes on this roadmap, retrying a failed publish and starting a draft from a system's own status, run with no user to check.

**How sure we are (Confidence 80%).** We counted it from our records of the year's faults and our planned changes rather than asking reporters. Our proof of concept showed that adding or removing a user switches the change for them at once. It did not show that a flag contains a change that overloads something every user shares, or what flags cost to keep.

**How hard it is (Complexity 3 of 5).** A shared check, a call in each flagged change, and tests for users in and out of the group, failed look-ups, shared systems and switching off. Each flag adds clean-up work, and a check built with code needs an owner after handoff.

**Next step.** Nothing, until S9LA's leadership decides whether to fund a limited pilot. We recommend against one for now. If leadership chooses a pilot, it would first test whether a change tried on one user can still overload something shared, and record the hours flags really take.

---

## Epic 18 — Show me how to fix a wrong status change on a draft

Value 1 · Confidence 50% · Complexity 1 · Score 0.50 · [Full detail](roadmap-detail.md#epic-18--show-me-how-to-fix-a-wrong-status-change-on-a-draft)

**The problem.** Once a status change is recorded, its system, status and time are locked on the draft. A reporter who gets one wrong finds the field locked and may not know that the fix is to dismiss the draft and record the change again.

**What we would do.** When a reporter tries to change a locked field, tell them to dismiss the draft and record a new change, offer both, and warn that what they have typed won't carry over.

**Why it matters (Value 1 of 5).** None of the vision directly. It helps only reporters who get a change wrong before submitting, and those mistakes get fixed today, just more slowly.

**How sure we are (Confidence 50%).** We haven't confirmed that reporters get stuck.

**How hard it is (Complexity 1 of 5).** Guidance and a warning on top of actions the product already has.

**Next step.** Ship the guidance as a probe and count requests for help with a locked field before and after.

---

## Epic 20 — Get a draft from a system's own status

Value 4 · Confidence 50% · Complexity 5 · Score 0.40 · [Full detail](roadmap-detail.md#epic-20--get-a-draft-from-a-systems-own-status)

**The problem.** A status change reaches the product only when a reporter notices it and types it in, with every field, while working the incident. Some systems may already record their own status, but we don't know which, where that data is kept, who owns it, or whether the product can reach it. If they do, reporters are typing changes the product could have received, and the change waits on them.

**What we would do.** For a system that reports its own status, receive each change and start the draft from it, with whatever fields its data can fill in. The reporter checks it, fills in the rest and submits or dismisses it as usual. Nothing is published until the reporter submits.

**Why it matters (Value 4 of 5).** This is the biggest lever we know of on keeping the data up to date. In the product's data from March to July 2026, nearly all of the delay between an incident and its report came before the reporter recorded the change. Readers want it too. On 30 September 2026 a component command receiving its first units asked for their reporting to be automated from the start, a former commander called assembling these reports a waste of time, and the command's operations cell said a system believed to be working when it isn't puts the mission at risk, and that a report days after the change is not acceptable. It only helps for systems that report their own status, and it is worth most if their late changes are ones commands needed sooner.

**How sure we are (Confidence 50%).** We don't know whether any system reports its own status, where that data is or who owns it, what it holds, or whether it can be connected without code. So we don't yet know where to start.

**How hard it is (Complexity 5 of 5).** A connection for each system, on data and interfaces we haven't seen, that the team must keep working after handoff. We can't size it until we know where to start.

**What we are assuming.** That reporters record a change only after phoning the command, so the delay is the call. That the time of incident reporters enter is when the status really changed, not when they typed it; if it isn't, our data understates how late reports are. That a few units cause most of the long delays. And that the late reports include ones commands needed sooner.

**Next step.** Find out why reports are late before building anything. We will pull the recording delay of every report from the product's data and ask reporters at the slowest units what happens between the incident and recording it. If the cause is something this epic doesn't fix, we rescore or rewrite it. Then find which systems report their own status.

---

## Epic 13 — Know my report was published

Value 2 · Confidence 50% · Complexity 3 · Score 0.33 · [Full detail](roadmap-detail.md#epic-13--know-my-report-was-published)

**The problem.** After submitting, a reporter can't tell whether the report reached the data commands read. Few reporters phone a command to check, and few submit the same report twice. We think they take it on trust.

**What we would do.** Show each submitted report as "Publishing" until it appears in the published data, then "Published" with the time. This covers the SECRET network only: nothing comes back down from the TOP SECRET network, so the product can't show that a report arrived there.

**Why it matters (Value 2 of 5).** A little. It saves few calls or duplicate reports. What it gives reporters is certainty, from the product rather than on trust, that commands can see their report.

**How sure we are (Confidence 50%).** Only our belief that reporters want to be sure.

**How hard it is (Complexity 3 of 5).** Reading back whether a report has been published is simple, adds nothing to the data, and can be taken down. Reading back the time it was published is much harder, so we would build that only once the problem is confirmed. Showing a failed report being retried belongs to [Epic 14](#epic-14--get-my-report-published-even-when-publishing-fails).

**Next step.** Ship "Publishing" and "Published" as a probe, and ask reporters how sure they are that their reports reach commands, before and after. If they are already sure and can say how they know, we take it down.

---

## Epic 19 — Link a status change to the change that caused it

Value 2 · Confidence 50% · Complexity 3 · Score 0.33 · [Full detail](roadmap-detail.md#epic-19--link-a-status-change-to-the-change-that-caused-it)

**The problem.** One incident can change several things a unit reports, for instance when a unit's overall capability drops because one system failed. Reporters already record and submit those changes together, but each reaches readers as its own report, and the reporter explains the connection in each report's reason or by phone. No reader has asked for the reports to be grouped.

**What we would do.** Let the reporter choose, when recording a change, another of the unit's submitted changes as its cause, and publish the link with the report.

**Why it matters (Value 2 of 5).** A little. It would serve a reader who wants to see which reports share an incident, perhaps for later analysis. Watch officers need each system's latest status, not the incident.

**How sure we are (Confidence 50%).** We don't know who would use the link or why. We also haven't confirmed that a unit's OPSCAP and SYSCAP items are independent of each other, which this design assumes.

**How hard it is (Complexity 3 of 5).** A new field in the data commands build on, and a design that changes if the items turn out to be nested.

**Next step.** Ask watch officers and other readers whether they need to see which reports share an incident, and count how many published reasons already refer to another system's change. If nobody does, we drop the epic.

---

## Epic 37 — See which part of a system is broken

Value 2 · Confidence 50% · Complexity 3 · Score 0.33 · [Full detail](roadmap-detail.md#epic-37--see-which-part-of-a-system-is-broken)

**The problem.** A system's status says the whole system is degraded. Which part is broken appears only if the reporter types it in the reason, in their own words, so a command's dashboard can't show it beside the status or count how often the same part fails, and the watch officer asks the unit or CSpOC. A component command asked for this on 30 September 2026.

**What we would do.** Give each system an agreed list of its parts, kept in the live Secret system because the list itself may be sensitive, and let the reporter pick the broken parts from it as an optional field on the report. The field is published with each version, and only to users cleared for the system.

**Why it matters (Value 2 of 5).** A little, toward mission relevance. It applies to system reports only, one reader has asked, and the reason may already name the part.

**How sure we are (Confidence 50%).** One reader's request. We don't know whether reasons already name the part, or whether other readers need it as a value their dashboards can count.

**How hard it is (Complexity 3 of 5).** A list of parts for each system, the field, and a new field in the data commands build on, which can't be taken back and must also cross to the TOP SECRET network.

**Next step.** Count how many published reasons already name a part, wait for the command's written requirements, and ask watch officers at two commands. Because a published field can't be taken back, we ask before we build.

---

## Epic 17 — See how long a draft has been waiting

Value 1 · Confidence 50% · Complexity 2 · Score 0.25 · [Full detail](roadmap-detail.md#epic-17--see-how-long-a-draft-has-been-waiting)

**The problem.** While a draft waits, the reporter has to work out for themselves how long it has been since the incident. In a busy incident they can lose track and phone the command too early or too late for the timing rules, which at their strictest allow about five minutes.

**What we would do.** Show on each draft how long it has been since the time of incident, ticking up while the page is open.

**Why it matters (Value 1 of 5).** None of the vision directly. It helps the reporter time a phone call, which doesn't make the data any more up to date or far-reaching. And if reporters record a change only after that call, as we believe, there is no draft to show the time on, so it helps nobody.

**How sure we are (Confidence 50%).** Unconfirmed, and reports are submitted long after the required waiting period ends, so showing the time left in it would help nobody.

**How hard it is (Complexity 2 of 5).** One elapsed time per draft, but keeping it ticking without a page reload may need a custom component beyond the low-code tools.

**Next step.** The same question we are asking reporters for [Epic 20](#epic-20--get-a-draft-from-a-systems-own-status), why reports are late, settles this one. If the call comes before the draft, we drop it.
