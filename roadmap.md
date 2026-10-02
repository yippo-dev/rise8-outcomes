# Roadmap

The ten pieces of work we plan to build next for OPSCAP and SYSCAP status reporting, in the order we plan to build them, and why. This version is written for S9LA and the other government stakeholders who follow the work. The product team's working version, with every test case and the work behind each epic, is backlog.md, which holds an entry for every epic below under the same heading, ranks the rest of the epics after them, and holds the work behind each.

Everything here is work we have not delivered yet. What the product already does is in spec.md, whose glossary defines the terms we use. Each piece of work is an epic: one problem for one kind of user, and the change we would make to solve it. An epic keeps its number for life, so the number is the quickest way to find it in any of our documents, which is why the numbers below are not in sequence.

## How we rank the work

We give every epic three numbers and work out a score from them. The score sets the order, and the ten highest are below. The numbers are our judgement, not measurements, and we change them as we learn, so the order changes too.

- **Value, from 1 to 5.** How much good the epic does, judged against the vision: a unit publishes its status once and it reaches everyone who needs it. We ask how many users it helps, how often, and how far it moves the product on each of the vision's four parts. *Publish once, reach everyone*: every reader gets the same report from the same data. *Up to date*: the data is only worth what it is current. *Self-sustaining*: the product grows and keeps working without Rise8 or S9LA having to step in. *Mission relevant*: commands and units find in it what they need. An epic that moves none of those directly scores low, however useful it is to someone.
- **Confidence: 50%, 80% or 100%.** How sure we are that the value and the complexity are right. 100% when users or the product owner have confirmed the problem and the platform owners have confirmed the approach. 80% when we have indirect evidence, such as the product's own data. 50% when it is only our belief so far.
- **Complexity, from 1 to 5.** How hard or risky it is to build and to keep working. Leadership is exploring handing the product to a team that would change it only with Warp Core's low-code tools, not by writing code. That is likely but not decided, so anything an epic needs beyond those tools counts against it here, because after a handoff nobody could maintain it. Who maintains the product in the long run is an open question for leadership, and the scores below are not yet judged against each answer.
- **Score.** Value × Confidence ÷ Complexity. A high score means the epic is worth a lot, we are fairly sure of it, and it is cheap. A low score means we doubt the problem, or it is expensive, or both. When scores tie, the higher value goes first, then the lower complexity.
- **Aiming high, with a place to stop.** If we ranked only what we know we can build cheaply, the roadmap would only ever look a few weeks ahead. So an epic that moves the vision, but that we don't yet know we can build, can still rank well. We keep its confidence at 50%, and we start it with a probe that has a clear place to stop: if the probe shows it can't be done, we stop there, and nothing the product already does has to be undone. Its complexity counts that first step, not the whole unknown.

Several epics have a question in front of them that could take them off this list. Where we can, we answer it by shipping a small slice that can be taken out again and watching what reporters do, which is usually quicker and more reliable than asking. We call that a probe. Where a slice can't be undone, for example because it adds a field to the data that commands build their dashboards on, we ask first.

## The order

1. Epic 33 — See 2 NWS's status now it is released to allies · Value 3 · Confidence 100% · Complexity 1 · Score 3.00
2. Epic 40 — Open the OPSCAP dashboard at the tab I need · Value 2 · Confidence 80% · Complexity 1 · Score 1.60
3. Epic 26 — Get the problems I report fixed after handoff · Value 5 · Confidence 80% · Complexity 3 · Score 1.33
4. Epic 23 — Keep each unit's list of systems as data, not code · Value 5 · Confidence 50% · Complexity 2 · Score 1.25
5. Epic 32 — Get the status of MD3's units presented to my command · Value 5 · Confidence 50% · Complexity 2 · Score 1.25
6. Epic 14 — Get my report published even when publishing fails · Value 5 · Confidence 80% · Complexity 4 · Score 1.00
7. Epic 24 — Tell the team that runs the product when something is wrong · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
8. Epic 39 — Know my problem is being worked on · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
9. Epic 27 — See the drafts I left waiting · Value 2 · Confidence 50% · Complexity 1 · Score 1.00
10. Epic 29 — Warn me before I classify a report lower than its reportable · Value 2 · Confidence 50% · Complexity 1 · Score 1.00

---

## Epic 33 — See 2 NWS's status now it is released to allies

Value 3 · Confidence 100% · Complexity 1 · Score 3.00

**The problem.** Every system 10 SOPS and 2 NWS report on, and every status change of those systems, was marked SECRET with the NOFORN caveat. The written reports behind those changes carry whatever marking their reporter gave them, so an allied watch officer who read our data could read a report's text but not what it was about: not which OPSCAP or SYSCAP reportable had changed, not its new status level, and not the time of the incident. An order has now released 2 NWS to allies. Reporters can't change a unit's classification markings themselves, so the product team has to.

**What we would do.** Re-mark everything 2 NWS reports on from NOFORN to REL TO FVEY, the caveat that releases data to the Five Eyes allies, since data can't be released with no caveat at all. Every status change 2 NWS has ever recorded takes the new marking with it, so allies see its current status straight away. The written reports behind those changes keep whatever marking their reporter gave them, so allies read a report's text only where the reporter marked it releasable. We would re-mark our test squad the same way. It is a pretend unit only the product team can see, and matching it to 2 NWS lets us reproduce any problem an ally runs into. 10 SOPS, which the order leaves out, keeps NOFORN.

**Why it matters (Value 3 of 5).** Allies already read our data. After the change, 2 NWS's reports mean something to them: they see which reportable changed, to what status and when, from the same data as every other reader, which is what publishing once is for. It is one squadron's reports that become useful to them, so the value is middling rather than high.

**How sure we are (Confidence 100%).** The order names 2 NWS, and the product owner has confirmed it covers every status change 2 NWS has recorded. We have released other units to allies the same way before, and we know the platform's markings hide and show data as they should. 2 NWS has confirmed it is safe to release.

**How hard it is (Complexity 1 of 5).** A change to the data alone, not to the product's code or screens, so nothing in how units report changes. No new feature. We make it with a tool built for this one change on the platform, and we have already run it on the copy of the product we test on, on the SECRET network. If it goes wrong, we can put the markings back in about five minutes. Once the lists of what each unit reports are data, under Epic 23, *Keep each unit's list of systems as data, not code*, an order like this needs no special tool, and can be made by whoever maintains the product with the platform's own tools, or through the form described under Epic 38, *Add my unit's reportables without the product team*, by someone the product owner names.

**What we are assuming.** That reporters at 2 NWS will now mark their reports REL TO FVEY as well. If they keep marking them NOFORN, allies will see each status change but not the reason behind it, so we will count how many reports still carry NOFORN after the change.

**Next step.** Release the change on 6 October 2026 at 10:00 Mountain Time, and watch the product for four hours afterwards. Then ask allied watch officers whether they now read 2 NWS's status in their own products.

---

## Epic 40 — Open the OPSCAP dashboard at the tab I need

Value 2 · Confidence 80% · Complexity 1 · Score 1.60

**The problem.** CSpOC's watch officers read units' status in their own products, and one of them, BLUESTAT, links to our OPSCAP dashboard. The dashboard has one link, which opens its main page, so each time a watch officer follows it they have to click through its tabs to the detail they need. Dustin at CSpOC, who is building CSpOC's own dashboard, OPS 360, asked for links that open ours at one section or tab.

**What we would do.** Let a link name the tab and subtab the dashboard opens at. The dashboard's address changes as a user moves between tabs, so they can save it, share it or put it in their own product, and come back to the same view. A link that names a tab the dashboard doesn't have, or is mistyped, opens the main page, never an error. Nothing else changes: the dashboard shows the same data, writes nothing, and shows each user only what they are cleared to see. Leadership agreed that, alongside the links, we help CSpOC build its own view in OPS 360 from the published data, and that the dashboard stays as we built it: we don't build custom views on it for anyone.

**Why it matters (Value 2 of 5).** It helps CSpOC's watch officers reach the detail behind a unit's status sooner, which makes the data a little more relevant to their mission. It doesn't move any reader to read the data in its own product, and a reader who relies on our dashboard may ask us to shape it to its mission, which works against publishing once to everyone. So the value is low, and the line we draw on custom views matters.

**How sure we are (Confidence 80%).** CSpOC asked for the links, so we know the problem is real. What we don't know is how many watch officers will use them, rather than a view of their own in OPS 360.

**How hard it is (Complexity 1 of 5).** It changes only which of the dashboard's existing tabs opens. There is no new data, nothing written and no change to who sees what. If it goes wrong, we restore the dashboard's previous version in under 10 minutes.

**What we are assuming.** That CSpOC's own team can build the view its watch officers need in OPS 360 from the published data and the platform's existing views for reading reports, and keep it up, because CSpOC rarely changes which systems and statuses it wants. CSpOC's team worries such a view would be hard to keep up. If it can't, our dashboard stays where CSpOC reads the detail, and every new reader may ask the same of us. We will check by working alongside OPS 360's developer as they build it.

**Next step.** Release the links on 6 October 2026 at 10:00 Mountain Time. Before and after, we open every tab's link as an allied reader would and check it opens where it should. Alongside, we start working with OPS 360's developer on CSpOC's own view. Then we ask CSpOC's watch officers how they reach the detail they need, and if they read it in OPS 360 instead, we ask the product owner whether the links should stay.

---

## Epic 26 — Get the problems I report fixed after handoff

Value 5 · Confidence 80% · Complexity 3 · Score 1.33

**The problem.** Leadership is exploring handing the product from Rise8 to another team. That team would not have built it and would not write code. When a reporter tells them something is wrong, they need to know what the product is made of, where to look for the cause, what they must never change, and who to pass a problem to when they can't fix it themselves. Without that, problems stay open and reporters go back to phone and email.

**What we would do.** Four things, all kept in Warp Core beside the product. A map that says, for everything a reporter sees on a unit's page, which part of the platform is behind it and what it does. A triage guide, linked from every problem notification, with the likely cause, where to look and the fix for each kind of problem in the bug reports and incidents so far, and each new kind reporters send. It is written for someone who knows Palantir Foundry, the platform Warp Core runs on. Most triage needs coding experience, so where a fix needs code, the guide says so and who to pass it to. The guide also holds a short list of what must never be changed: a submitted report, a field in the data commands read, or a unit's classification without an order. An escalation list naming who fixes what the team can't: the platform owners, the owners of the sign-in and permissions service, and whoever owns each part of the product built with code. And the new team's access, set up and checked before handoff. Then a handover period in which Rise8 and the new team fix reported problems together, recording each fix and whether the team could have made it alone, until they can.

**Why it matters (Value 5 of 5).** This is what makes the product self-sustaining. It covers every reporter, every problem, for as long as the product runs after handoff. Without it, the way reporters report problems from inside the product, Epic 24, *Tell the team that runs the product when something is wrong*, leads nowhere.

**How sure we are (Confidence 80%).** Leadership is exploring the handoff, and the problem has already happened once. In summer 2026 an update to the sign-in and permissions service stopped several units reporting for a day or two, until Rise8 recreated the groups and permissions the new version expected. A team without engineers could not have done that. What we are less sure of is whether the new team can learn to fix everything else without Rise8, which only the handover period will show, since most triage needs coding experience. The map and the guide pay off whoever maintains the product, Rise8 included after months away, so our confidence holds though the handoff isn't decided.

**How hard it is (Complexity 3 of 5).** No new feature code. The triage guide can start now, from the bug reports and incidents that have come in so far. But most triage needs coding experience, so the guide takes a team that doesn't write code only so far, and passes the rest on. Access and escalation need agreement from several owners outside the team, and we don't know how long the handover period needs to be.

**What we are assuming.** That every part of the product built with code, such as the live permission check, the link to the sign-in and permissions service, the dashboards and the automated tests, will have an owner after handoff. Who that is, is a decision for S9LA's leadership, set out in our options brief on who maintains the product. It could be the engineers S9LA contracts, Rise8 or another firm, maintaining it alongside their other projects, the platform developers who already build CSpOC's and NSDC's products, or a named owner for each part. Without one, a fault in such a part has nobody to fix it. We are also assuming the new team will be cleared for everything every unit reports, and that, at minimum, it knows Palantir Foundry, because the triage guide is written for someone who does. If it doesn't, it can't follow the guide, and the handover period would have to teach the platform. Nobody can check either until the product owner names the team.

**Next step.** Rise8 writes the map and starts the triage guide now, from the bug reports and incidents that have come in so far, then starts the handover period. Neither the map nor the guide waits on a decision. Before handoff, we need S9LA's leadership to decide who owns the parts built with code, so the escalation list names the right owners, and the name of the team taking over, so we can check its clearances and its Foundry experience.

---

## Epic 23 — Keep each unit's list of systems as data, not code

Value 5 · Confidence 50% · Complexity 2 · Score 1.25

**The problem.** What a unit reports changes over time. It takes on a new system, retires one, or moves under a new command, and each command has its own set of status levels. These changes come less than once a quarter, usually as a batch, and each has taken the product team a few days, because the list of what each unit reports lives partly in the product's code, so every change needs an engineer and a release. Until it is made, the reporter reports the new system the old way and it is missing from the data commands read. Whoever maintains the product, a change that needs code waits longest, and if the product were handed to a team that doesn't write code, it could wait until an engineer is found.

**What we would do.** Move the list of each unit, what it reports, the status levels each item allows and its classification out of the product's code and into data in Warp Core, which the product reads. Most of that is configuration, and nothing changes for the reporter. But a unit reports from its own page, so a unit added only as data would have nowhere to report from. So we want the product to generate a new unit's page from its data too. We don't know yet whether the platform's low-code tools can do that, but we want to try. Afterwards the product team changes a unit's list with the platform's own data tools, with no engineer, though each change still goes out in a release. A retired item is no longer offered to reporters, but its history stays. The real status levels are classified and are entered only in the live Secret system.

**Why it matters (Value 5 of 5).** On its own, little: these changes come less than once a quarter. Its value is in what it makes possible, toward a product that is *self-sustaining* and *mission relevant*. Every unit we add under Epic 32, *Get the status of MD3's units presented to my command*, reports through it, starting with Mission Delta 3's (MD3's) units, the electronic warfare units CFC is presenting to component commands, which are joining now. Those units are its first real test. A team that doesn't write code could keep the lists up to date, if the product is handed over. An order to re-mark a unit's classification, like Epic 33, *See 2 NWS's status now it is released to allies*, becomes a data edit. And a form for people outside the product team, Epic 38, *Add my unit's reportables without the product team*, needs the lists to be data first. Meanwhile, every reportable the product is missing, and every requirement it misses, leaves a gap in the data commands read.

**How sure we are (Confidence 50%).** The component commands confirm that whole units must be added, starting with MD3's units, each with what it reports and a page to report from. The product team knows how often these changes come, because it has made every one so far. We have not confirmed which of them must reach the product quickly, or what a missing item costs the unit and its commands in the meantime, and nobody has yet made every kind of change with the platform's data tools alone. And we don't know whether the platform can generate a unit's page from its data, or how hard that is, until we try it.

**How hard it is (Complexity 2 of 5).** Moving the lists out of code into data that the rest of the product reads is simple. Generating a new unit's page from its data is what makes it more than configuration, and nobody has tried it on the platform yet. Adding a restricted item needs someone cleared for it. We keep it at 2 because we try the page first, on a test unit, and that is a clear place to stop: if it can't be done, we stop there, and every unit already in the product keeps its page.

**What we are assuming.** That every change to the lists, including re-marking an item's classification, can be made with the platform's own data tools and no code. We will check by making one change of each kind on our test squad, and if one still needs code, we move that into data too. That the platform's low-code tools can generate a unit's page from its data. If they can't, each new unit needs a page built for it, so adding a unit waits on our team. We will find out by building it for a test unit. And that a team taking over, if there is one, can use those tools, which we will check with them before any handoff.

**Next step.** Build it: move the lists out of code and into data, then try generating a new unit's page from its data. While we build, we want to know what a missing item costs today, so we will ask the reporters and watch officers of the units whose lists changed most recently what it cost them, and ask the product owner which changes must reach the product quickly. That gives us something to compare against once the lists are data.

---

## Epic 32 — Get the status of MD3's units presented to my command

Value 5 · Confidence 50% · Complexity 2 · Score 1.25

**The problem.** Mission Delta 3's (MD3's) units, CFC's electronic warfare units, are being presented to component commands and are joining the product now. Until they publish, the component commands they are presented to get their status second-hand, from other commands' reporting, other people and other commands' pages, and each unit is asked for its status by every command that needs it. Today the product team adds each new unit by hand, which won't keep pace with MD3's units joining and won't outlast Rise8.

Those component commands build their dashboards on Maven, the joint force's instance of Palantir's platform, where the combatant commands build theirs too. Their dashboards show that a unit's system is down, but not why, so their staff learn the reason second-hand. SPACEFOR-NORTH, one of them, told us this on 30 September 2026. Its staff pull status from many places, including chat, three times a week to brief their commander, and a new operations cell with a small staff updates its status page on Maven by hand from each status email, which it says it can't keep up as its units grow. Every report a unit publishes already says why the status changed, what it means for the mission, what the unit is doing about it and when it expects to be back, with every earlier version. Our data already reaches Maven, and Palantir tells us the way the product publishes makes sending the full reports there simple, but nobody has checked that they arrive.

**What we would do.** Let the product team add each of MD3's units with what it reports and the command that has tactical control of it, as data, with the platform's own tools and no change to the code, though it still goes out in a release. The unit's reporters report from the unit's own page. We want the product to generate it from the unit's data, under Epic 23, and if it can't, we build the page by hand, as we do for every unit today. Reporters get permission through the sign-in and permissions service, as every reporter does. A unit that stops reporting is retired and keeps its history. And make sure the full published reports reach Maven, every version with its fields and the latest marked, beside the current status that already arrives, with no field added or changed. Because of what Palantir tells us, this should be a check rather than new work. Each report keeps its classification on Maven, so a user sees only what they are cleared for. Building the click-through from a status to its report, in the command's own dashboard, is the command's to do, as it is for every other reader.

**Why it matters (Value 5 of 5).** MD3's units and the component commands they are presented to, on every status change. Each unit reports once instead of to everyone who asks, and the component commands read each unit's status, and why, from the unit's own account. They are the first units to be added as data, once Epic 23 is ready for them, and the first commands reading our reports on Maven, so they show how the data can grow into the enterprise's source of unit status, reach the combatant commands, and keep growing without Rise8.

**How sure we are (Confidence 50%).** Our talks with the component commands that MD3's units are presented to are promising: they need those units' status, and get it second-hand today. Two groups of staff at SPACEFOR-NORTH confirmed they learn why a unit is down second-hand. What we don't know yet is exactly which of MD3's units, and which of their statuses, each component command needs.

**How hard it is (Complexity 2 of 5).** Once the lists are data under Epic 23, *Keep each unit's list of systems as data, not code*, adding each of MD3's units is a data change, plus recording its command, setting up its reporters' permissions, and the unit's own page. We want Epic 23 to generate that page from the unit's data, and we will wait for its first try to tell us whether it can. If it can't, we build each unit's page by hand, as we do today, so this epic goes ahead whether or not that works. We don't know whether a product team without Rise8 can onboard a unit without help. Palantir tells us the way the product publishes makes sending its data to another instance of its platform simple, and this adds no field. Maven and Warp Core are both Palantir Foundry, so each report's classification controls who sees it on Maven as it does on Warp Core.

**What we are assuming.** That MD3's units will start reporting through the product once their component command can read what it needs; they have told us they won't switch before then. That the command has a team with the time to build its own view of the reports, which its small new operations cell makes us less sure of. And that readers there know what each status level means. Its staff asked us what a white status on their pages means, so we will ask its watch officers what they take each colour to mean.

**Next step.** Make sure the full reports reach Maven, which should be a check rather than new work, and add MD3's units once Epic 23, *Keep each unit's list of systems as data, not code*, has moved units' lists into data and tried generating a unit's page, building the page by hand if that fails. Meanwhile, keep asking each component command MD3's units are presented to which of those units, and which of their statuses, it needs. Their answers decide which units we add first, and tell us how the commands get those units' status today, so we can show the difference once the units publish. Alongside, review SPACEFOR-NORTH's pages from the links its staff send us, to see where they learn why a unit is down today, and ask its staff who would build their view of the reports and what each colour on their pages means.

---

## Epic 14 — Get my report published even when publishing fails

Value 5 · Confidence 80% · Complexity 4 · Score 1.00

**The problem.** When a reporter submits a report, the product saves it and then pushes it to the published data that commands read. If that push fails, nobody is told and nothing tries again, so a command may never see the change. It has happened: for a time, reports stopped reaching the TOP SECRET network. Our activity dashboard caught that, because it watches for a whole network going quiet, but it can't see one report that failed.

**What we would do.** When a push fails for a reason that clears on its own, such as a timeout, the product tries again by itself, waiting a little longer each time, and never publishes the same version twice. It tries only a few times, because publishing stays on one platform and a passing fault should clear quickly. When the tries run out, or the fault is one that trying again can't clear, the product stops trying and the product team is told, with the report, the error and the steps to fix it in Warp Core's own tools, so a non-engineer can follow them. One fault that fails many reports sends one message listing them, with a reminder until they are published, not a message per report. The product records every attempt, so we can see what fails and how often. Reports for the same system go out in the order they were submitted, so a retried report never overwrites a newer one. The reporter sees "Not published yet" and that the product is retrying.

**Why it matters (Value 5 of 5).** Every report to every command passes through this step, and a failed one means no command sees the change. It goes to the heart of publishing once and keeping the data up to date.

**How sure we are (Confidence 80%).** Publishing has failed, and the product team judges it can catch a failure and retry inside the product. But nobody has yet watched how publishing fails on Warp Core Secret, and we don't know whether the team after handoff can fix a publishing fault without code.

**How hard it is (Complexity 4 of 5).** The team expects catching and retrying to be straightforward, which keeps this from a 5. Even so, it needs notifications a non-engineer can act on, one message per fault, and each report published exactly once and in order, on a platform whose failures we haven't watched yet.

**Next step.** We are building the retry now, as a probe: catch the failure where the report is pushed, retry there, and record every attempt. We build it on the NIPR copy of the product first. Doing this shows us how publishing fails more cheaply than asking the platform's owners, and it can be taken out again if the platform gives us no way to catch a failure. The ordering, the grouped notifications and the reporter's view follow once it works.

---

## Epic 24 — Tell the team that runs the product when something is wrong

Value 2 · Confidence 50% · Complexity 1 · Score 1.00

**The problem.** Every unit page already has a feedback tool, and reporters have used it to report problems. It records who sent each problem and when, but not which unit or page they were on, so the team has to ask. It notifies the team only inside the product, where a problem waits until someone looks: when submitting broke, reporters' problems waited several days, because one person checked, two days a week. After handoff, reporters may not know who the new team is or how to reach them.

**What we would do.** Record the unit and the page with each problem, beside who sent it and when, which the tool records already.

**Why it matters (Value 2 of 5).** A little, toward a product that sustains itself. The tool already exists, so what is left saves the team a question. Most of the value is in problems reaching the team at all, quickly and after handoff, which we check as we go. It is also how a failure in recording a status change reaches the team, since that step isn't monitored. Showing reporters what became of their problems is its own piece of work, Epic 39, *Know my problem is being worked on*.

**How sure we are (Confidence 50%).** Whether the team needs the unit and page is our belief. It ships as a small probe that counts its own use, so we learn as we go rather than ask first.

**How hard it is (Complexity 1 of 5).** The form is built, and every signed-in reporter can send a problem through it. What is left is two fields, within Warp Core's low-code tools.

**What we are assuming.** That the team sees each problem soon enough from its notification inside the product. If not, problems wait unseen, so we compare when each problem was sent with when the team picked it up, and if they wait too long we would also notify the team another way. And that after handoff, reporters know who runs the product and how to reach them. If not, problems go to people who have left, so we will ask reporters at each unit once the product is handed over.

**Next step.** Record the unit and page, and count how often the team actually uses them. If it doesn't, we take them out again.

---

## Epic 39 — Know my problem is being worked on

Value 2 · Confidence 50% · Complexity 1 · Score 1.00

**The problem.** Once a reporter sends a problem through the feedback tool, they can't see it again. The product's list of what's new tells every user what was released and fixed, but it isn't written for them, and says nothing of a problem still open. So a reporter can't tell whether anyone is working on their problem. We believe they then ask the team, or stop using the part of the product that broke and report its status by phone or email instead. No reporter has told us this yet.

**What we would do.** Give each problem a state: open when it is sent, fixed when the team marks it so, or withdrawn when the reporter finds it was their own mistake. Show each reporter the problems they have sent and the state of each, and count how often reporters open that list.

**Why it matters (Value 2 of 5).** A little, toward publishing once and reaching everyone. It doesn't get problems reported or fixed. It builds the reporter's confidence that their problem is being worked on, so they keep reporting through the product, where every reader sees the report, rather than by phone or email, where nobody else does. The work to keep problems fixed after handoff, Epic 26, *Get the problems I report fixed after handoff*, also records each fix against the state this adds.

**How sure we are (Confidence 50%).** Whether reporters need it is our belief, and the list of what's new already says what was fixed.

**How hard it is (Complexity 1 of 5).** A state on each problem and a list for its reporter, on the form that is already built, within Warp Core's low-code tools.

**What we are assuming.** That reporters who reported a problem need to see what became of it. If they don't, we build something nobody uses, so we ship the list as a probe and count how often reporters open it.

**Next step.** Count from the team's records the follow-up questions reporters have asked about problems they sent. Then ship the list and count both again. If reporters don't open it, and follow-up questions don't fall, we take it down and recommend dropping the epic.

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
