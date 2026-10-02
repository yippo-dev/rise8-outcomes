# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 29 September – 5 October 2026 · **Status:** DRAFT, not ready to send · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. A unit publishes its status once, and it reaches every command, stakeholder and system that needs it, without anyone asking the unit for another call, email or chat beyond the call its command needs within the timing standard. To get there, the data has to stay up to date, keep working and grow to more units without S9LA having to add each one, and matter enough to commands and units that they choose to use it.

## Progress

The three things that matter most to the vision this week. The detail, and everything else we did, is under *Progress in detail* below.

- **Publishing once already works, and it reaches further than we knew.** A unit reports once, in OSIT, and the same data reaches four other platforms and nine products. Its readers run from Combat Forces Command up to Space Force headquarters, US Space Command and, we think, the Missile Defense Agency. Each reader's own team built its product on the data, and none asked units to report differently. Next come the combatant commands, through Maven, which our data already reaches.
- **The data isn't up to date yet, and almost all the delay comes before a change is recorded.** A typical report reaches readers about 15 minutes after the incident. At a handful of units it takes hours or days, month after month. Once a change is recorded, the product publishes it within about two minutes. So the answer lies in what happens at those units before the product is involved, and finding it is our first plan. It is also why we recommend holding off on the alerts you asked for: an alert is only worth having once the data is up to date.
- **Commands that don't read our data yet could learn from it why a unit is down and when it will be back, which their sources today don't show.** We've met CENTCOM, INDOPACOM and SPACEFOR-NORTH, and the first notes written up show a command that gets units' status second-hand, from other commands' reporting, other people and operations pages. It sees only each unit's status, and updates its own status page by hand. It wants to click through to what's broken and when it will be fixed. Every report a unit publishes to our data already says that. We're checking whether those details reach Maven, where commands would read them. Units won't start using the product until they know it gives their command what it needs, so how soon more units report through it depends on meeting those needs.

## Plans

Our two main plans for next week. The rest, and what carries over from this week, is under *Plans in detail* below.

- **Find out why the slowest units record changes late.** We'll ask reporters at those units what happens between the incident and recording it, and get the times of every report, so we can count how many are an hour, a day or a week late. The answer decides what we build next, and we'll bring it to you first. This moves the data toward being up to date.
- **Finish mapping where the data goes, and choose which command to work with first.** We'll confirm whether each report's details reach Maven and whether the data reaches the Missile Defense Agency, and weigh CENTCOM, INDOPACOM and SPACEFOR-NORTH by how ready each is to work with us. This moves publishing once to reach everyone, and keeps the data relevant to the commands' missions.

## Helps

- **We need you to agree the vision, and to set how up to date the data must be.** What the data is ultimately for decides which units, which kinds of status and which readers matter most. How late is too late, and how few late reports is good enough, is yours to set. Commands that may read it are starting to tell us: one command's operations cell wants a change within a minute, and says a report days late puts the mission at risk. We'd like to agree both in this week's conversation.
- **We need you to choose how we answer CSpOC's request for links into our dashboard.** CSpOC is building its own dashboard, OPS 360, and asked for links that open ours at one section or tab. Yi recommends helping CSpOC build the view in OPS 360 from the published data, because publishing once only works if every reader can do that. Lambo, Sagar and JP recommend adding the links to our dashboard, because it's faster, and making clear we won't build custom views on it for anyone. The options are set out under *CSpOC's request for links into our dashboard* below.

A few smaller recommendations, and one ask for access, are under *Helps in detail* below. None of them holds up our work.

---

## Progress in detail

More on each point above, and everything else we did this week.

### Publishing once already works: the data reaches five platforms and eight groups of readers

On 30 September we mapped where the published data goes. It reaches further than we knew. A unit reports once, in OSIT on Warp Core, the Space Force's instance of Palantir's platform. From there the same data reaches four other platforms and nine products, and its readers run from Combat Forces Command up to Space Force headquarters, US Space Command and the Missile Defense Agency. No reader asked a unit to report differently. Each takes the data as OSIT publishes it, in the form CSpOC and NSDC have always used. The attached diagram shows the whole picture.

| Who reads it | Why they read it | Where |
|---|---|---|
| NSDC operations crews | To monitor the forces assigned to them for protect and defend, and judge whether those forces can carry out planned responses to threats in space | COMET 2.0, on Warp Core |
| CSpOC | To monitor the Combat Forces Command forces presented to them for space support | OPS 360, on Maven, which already reads our data. CSpOC is its only user so far |
| CSpOC | To see forces that aren't sensors, such as MILSATCOM, PNT and the Space Control Network, beside their sensor status | BLUESTAT, which links to our OPSCAP dashboard |
| US Space Command J4 | For their logistics common operating picture | LOGCOP, on Maven |
| US Space Command J3 | For an operations status dashboard of the forces Combat Forces Command presents | Being built on Maven |
| Space Force headquarters leadership, including S33 | For real-time tactical status of Combat Forces Command forces | Our OPSCAP dashboard, which replaced the retired Senior Leader Awareness Tool (SLAT) |
| Combat Forces Command leadership | For real-time status in the operations and intelligence briefings, two or three times a week | SMAC, Combat Forces Command's own tool, on Warp Core |
| Space Force headquarters S4 (sustainment) | To test whether funding decisions, such as a cut to weapon system sustainment, show up in units' operational status over time, beside maintenance, contractor and programme data | SSPEED, on the Warfighting Data Platform (WDP, formerly Advana), reached through Envision, the Air Force's instance of Palantir's platform |
| Missile Defense Agency (to confirm) | For the overall status of its forces, including sensors Combat Forces Command operates | THOR, on DAP-C, the agency's instance of Palantir's platform |

- **Next, the combatant commands.** Maven is the joint force's instance of the platform, used across the combatant commands, and our data already reaches it. We want to bring it to the combatant commands next, starting with CENTCOM, EUCOM and INDOPACOM, which the electronic warfare units joining OSIT are presented to. Once that's done, those units' status will reach those commands as soon as the units report.
- **Readers build their own products.** Each reader's own team built its product on the published data. Our view is that we collect as much of the units' status as we can and publish it to everyone cleared to have it, and readers build what they need. Our dashboard stays open to anyone it helps, but we recommend not customising it for one reader who has the data to build their own.
- **Publishing to a new platform is easy.** The way the product publishes makes it simple to send the data to any instance of Palantir's platform, and through Envision, the Air Force's instance, it already reaches WDP, which isn't Palantir's.

### Asking commands that could read the data what they need: CENTCOM, INDOPACOM and SPACEFOR-NORTH

We've started asking commands that don't read the data yet, but could, what of Combat Forces Command's units' status they need, so we can publish it once for everyone. We met CENTCOM and INDOPACOM first, and we'll add what they told us once our notes are written up. Most recently, on 30 September, we met SPACEFOR-NORTH, the Space Force component command for US Northern Command, which is receiving its first forces: electronic warfare units now joining OSIT.

- **The units want their command on board first.** The electronic warfare units won't take up a new way of reporting until they know it gives their component commands what they need. So meeting SPACEFOR-NORTH's needs decides how soon those units report through the product.
- **SPACEFOR-NORTH sees a status, and learns why second-hand.** Today it gets these units' status from CSpOC's reporting, from other people, and from data it pulls off NORTHCOM's operations page, and sees only a unit's status, which its pages show as a colour, such as red. It would rather read the status straight from the units, in its dashboard on Maven.
- **Much of what it wants is already in every report.** It wants to click from a red status through to what's broken, when it'll be fixed and what's being done. Every report a unit publishes already says why the status changed, what it means for the mission, what the unit is doing about it and when it expects to be back, with every earlier version. What we don't know is whether those details reach Maven, or only each unit's current status does. We'll check that first. If they're already there, SPACEFOR-NORTH's own team can build the click-through. If they aren't, sending them is ours to do.
- **Two things aren't published today, and we'll ask before adding them.** SPACEFOR-NORTH also wants to see which part of a system is broken, as its own entry rather than in the unit's words, and the system's maintenance history. Once readers build on something we publish, we can't take it back, so we'll first check whether reports already name the broken part, and what other readers need. SPACEFOR-NORTH is writing down, with the incoming units, what it needs reported, and will send it to us.
- **Reporting is a burden, and SPACEFOR-NORTH wants it automated.** A former commander told us they "wasted a ton of time" putting these reports together. SPACEFOR-NORTH wants the new units' reporting automated from the start, while it's still new. That backs the idea of starting reports from a system's own status. It still ranks below finding out why reports are late.
- **A follow-up with SPACEFOR-NORTH's staff showed how much work second-hand status costs them.** One staff officer pulls status from many places, including chat, three times a week to brief the commander. SPACEFOR-NORTH's new operations cell, a small staff, gets each status change by email and updates its status page on Maven by hand, which it says it can't keep up as its units and duties grow. It wants that page to update itself. Each unit's current status already reaches Maven, so we'll check whether the cell can build its page on it now, before we build anything.
- **Readers may not read the status levels the same way.** We publish each unit's status level, never a colour: which colour a reader shows for a level is the reader's to decide. SPACEFOR-NORTH's staff asked what a white status means on their pages. Each command sets the status levels for the units under it, so a reader elsewhere may not know what a level means. We'll ask its watch officers which level each colour on their pages stands for, and what it means, and if their answers differ from the units', we'll look at publishing what each level means beside it.
- **More asks we'll hold until we see their examples.** The operations cell wants, at the most basic level, operational and system status, personnel, and planned maintenance windows. We publish the first two today, but not the last two. SPACEFOR-NORTH will send us example dashboards before saying what data it needs, and we'll decide then. We confirmed that any reader cleared for the data, in any combatant command, can read it, with its history.

### Your two requests

- **We recommend not building alerts that tell a command when a report comes in, and here is why.** Commands such as CSpOC and NSDC read our data in their own products, not in ours, so an alert we built would never reach their watch officers. Their own development teams can build alerts on our data whenever they want them. There's a deeper problem too. The command already gets a phone call from the unit soon after the incident, as the reporting rules require, and many written reports reach the data days or weeks later, so an alert today would tell a watch officer about something they heard of long ago. Alerting on late reports would also single out the units' reporters instead of finding out why reports are late, and could push them back to reporting by phone alone. We aren't setting your request aside. We're working on what makes any alert worth having: data that is up to date.
- **We'll keep pulling in system status automatically, and filling in the report from it, on our list, but we'll test it before we build it.** If a system already records its own status, the product could start a report the moment the status changes, with some of its details already filled in, instead of waiting for a reporter to notice and type it. That would make the data more up to date. It only helps if some systems already record their own status, and if waiting on the reporter is the reason reports are late. We don't know either yet, so it ranks below finding out why reports are late. Nor do we know yet where to start or how much work it is. Which systems record their own status, where that data is kept, who owns it, and whether the product can reach it are all open, and each system may need its own connection that someone has to keep working after handover. Once we know why reports are late, we'll work out where to start.

### Other things we looked into

- **Changes to what a unit reports are rare, but we're keeping the work to handle them.** A unit's list of what it reports changes less than once a quarter, usually all at once when it moves under a new command, and each change has taken us a few days. We aren't dropping it, because until the product has a change, that unit's status is missing from the data every command reads, and once the product is handed over, nobody may be able to make the change at all. We'll ask which of these changes must reach the data, and by when, and what commands and units did while one was missing.

- **While planning our work, we thought of a way to keep reporting while the sign-in and permission service is down, and we recommend not building it, because it has never been down.** Nobody asked for it: it came up as we looked for risks to reporting. The one time units couldn't report because of it was this summer, when an update to that service changed how permissions are set up. Several units couldn't report for a day or two, until we set their permissions up again the new way. After we hand the product over, someone else will have to do that, so we'll ask for a named person to own it before handover.

- **We recommend not building a guard against our changes breaking the commands' products, because it has never happened.** We keep the product's own data apart from the data commands read, so we can change the product without changing what they build on, and we add to that data rather than change it. One risk is left. When we add something new to the data on the SECRET network before the TOP SECRET network has it, reports may stop reaching the TOP SECRET network until it does. That isn't a risk to the mission today. We publish two things: each unit's current status, and the full history of its reports. When the history stopped reaching the TOP SECRET network, the one command reading there kept every unit's current status, which is all it reads, because the current status holds nothing typed by hand. A command there may rely on the history in future, and we may take on a customer that works on the TOP SECRET network, so we'll ask Palantir how to add to the data safely before we next do.

- **Reporters rarely call to check that a report went through, but we recommend still showing them that it did.** Few reports were submitted twice, and reporters and watch officers told us reporters seldom call a command to check. So showing a report's state won't save many calls. We think reporters take it on trust that a report reached the data, with nothing to show it. Showing "Publishing", then "Published", is small, adds nothing to the data commands read, and can be taken down again. Before it goes live we'll ask reporters how sure they are that their reports reach the data, and ask again once it has run for a while. If they're already sure and can say how they know, we'll take it down.

- **We tried a switch that gives a behind-the-scenes change to a few people first, and we recommend not funding a pilot of it for now.** We can already turn a change people see on or off for chosen people. A change behind the scenes, such as a new way of recording a status change or a new notification, can only be undone by rebuilding and releasing the product again. We built a trial switch on recording a status change and tested it by hand: adding a person gave them the new behaviour at once, and removing them took it away at once. We agreed that when the product can't tell whether someone should get the change, it gives them what they had before rather than an error, because withholding a change is better than breaking the product. We then went through this year's three faults that stopped units reporting. Only one came from a change we released: the notifications that told watch officers of new and corrected reports, which we released to a group of people, stopped every reporter in that group from reporting. It took us 7 days to fix, mostly because we didn't know we had broken it. Since then we've been told at once when a submission fails, and we test the main reporting steps automatically before a change reaches reporters, which covers the part that took longest. The switch would have saved only the time from finding the fault to undoing it. The other two, the update to the sign-in and permission service, and a hidden character typed into a report that stopped the history of reports reaching the TOP SECRET network for 2 months, while each unit's current status kept arriving, weren't changes we released, so a switch wouldn't have helped. Most of the changes we plan are ones people see, which we can already switch, or changes to the data commands read, which a switch can't hold back. So we'd keep the idea on our list, low down, and not spend on it now. It's your call: if you'd rather fund a pilot, it would first test whether a change tried on one person can still overload something everyone shares, such as a shared database, and record the hours the switch really takes to build and keep.

### CSpOC's request for links into our dashboard

Dustin at CSpOC, building their own dashboard product, OPS 360, asked for links that open our OPSCAP dashboard straight to one section or tab. We originally built that dashboard to show the published data before the commands had products of their own. Today each of our applications, the reporting product and our OPSCAP dashboard, has a single link, and it opens at the main page only.

We looked at three ways to help CSpOC. Yi recommends the first, because it serves the vision best: publishing once only works if every reader can read the data in its own product without us building for each of them. Lambo, Sagar and JP recommend the second, because it's a faster solve. It's your call.

**Option 1: help CSpOC build the view in their own product, from the published data (Yi's recommendation).**

CSpOC's team already reads the published data. What they didn't know about are the views Palantir's platform already has for looking at reports, which may be enough to link to, or may not meet their needs for a dashboard. Working alongside their developer on the SECRET network, we'd find out which, and build what's missing in their product.

The CSpOC team worries that a view of their own would be hard to keep up, and we understand why, but we don't think it would be. CSpOC already decides which systems and which statuses it wants from the units under its tactical control, and those choices change rarely. We already keep up with them in what we publish, so their view would need changing only when CSpOC changes its own requirements, and each change would be small.

This is more work for us now than a link, but it's also how we learn whether we've given readers what they need to use the data themselves rather than rely on us. As more readers come to the data, that is what lets it reach all of them without S9LA or Rise8 in the middle.

**Option 2: add routing links to our dashboard, and draw a clear line (Lambo, Sagar and JP's recommendation).**

This is the lightest lift, and it gives CSpOC what they asked for now. The dashboard is already embedded in a few places across Combat Forces Command, so a link into it wouldn't be new. The risk is what follows.

Once a new customer reads status on our dashboard, it may ask us to shape it to its mission, and more customers are coming to the data than we expected: J3, J4, S4, CSpOC, NSDC, and the leadership of the Space Force and of Combat Forces Command. We can't build a dashboard for each of them and finish the vision in a timely manner.

If we take this option, we'd set expectations that the dashboard stays as it is, built for our own purposes, and that we won't build custom views on it for anyone.

**Option 3: add routing links to OSIT.**

We don't favour this. CSpOC and NSDC can already open OSIT, because they're allowed to submit reports in it, but it's where units report, not where commands read. It shows a status change as soon as a reporter records it, while the published data shows it once the report is submitted.

That gap is intentional and typically a minute or two, but it's real, so a CSpOC operator could see a unit at one status level in OSIT and another in the published data, and start to distrust the published data that every other reader relies on.

### This week's plans

We committed to the five things that matter most to the vision this week, and moved the rest to next week.

- **Releasing a unit's status to our allied partners.** Under way, with two changes. We learned that only one of the two units whose status allies couldn't see is to be released. The other stays not releasable to foreign nationals (NOFORN), so allies will still read its reports without knowing which system changed, to what status or when. And the data can't be released with no caveats, so we're marking the released unit releasable to our Five Eyes partners (REL TO FVEY) instead. We've done this before for other units whose status allies couldn't see. Once it's done, every unit is marked the same way except the one that stays NOFORN. We'll ask the allied partners whether they now see the released unit's status once it's done. At the same time we're marking our test squad REL TO FVEY too. It isn't a real unit. It lives in the live product on the SECRET network and only our team can use it, so we can test there and reproduce reported problems without confusing real units or sending real reports to a command. Marked like the released unit, it lets us reproduce what our allied partners see. We'll check with the allied partners that they don't mistake it for a real unit.
- **Finding out why some reports reach the data late.** Half done. We know where the time goes, but not yet why. We measured every unit from March to July, in three steps: from the incident until the reporter records the change in the product, from recording it until the report is submitted, and from submission until it is published.
  - **Almost all the wait comes before the change is recorded.** Typically a unit records a change about 10 minutes after the incident. At a handful of units, month after month, it takes hours and sometimes days: 53 SOPS typically takes about 2 hours, 19 SDS (Suitland) about 3 hours, and 5 SWS Det 2 about 5 days. Others record within minutes, such as 10 SWS, 13 SWS and 15 SPSS, all under 6 minutes (see *The data* below).
  - **After that, the product is fast.** Once a change is recorded, the report is typically submitted about a minute and a half later, and published at once. Old reports forgotten in the product were our leading guess, and they are not the main cause.
  - **This falls short of the vision.** A typical report reaches readers about 15 minutes after the incident, and at the slowest units hours or days later. The data holds what commands need to decide, but by the time it arrives it may no longer be true, so it isn't up to date yet.
  - **The real wait may be longer.** Many changes are recorded at the very second of the incident. That suggests reporters sometimes give the moment they type as the incident time, which would hide part of the wait. We also have typical times only, not how many reports are an hour, a day or a week late.
- **Meeting new commands to learn what more of Combat Forces Command's units' status to publish.** Under way, with many more conversations to come. Beyond CSpOC and NSDC, we're asking commands that could start reading the data what they need from Combat Forces Command's units, so we can publish it once and every reader can read it in its own product. So far we've met CENTCOM, INDOPACOM and, most recently, SPACEFOR-NORTH (see *Asking commands that could read the data what they need* above). No command matters more than another yet. We'll start ranking which to work with first, by how ready each is to work with us and how likely we are to succeed together.
- **Finding out whether a report that fails to reach the data can be caught and sent again.** Palantir hasn't answered yet, and our engineers judged it quicker to build it than to wait, so we're building it now. When a report fails to reach the data, the product will try again on the reporter's behalf, and tell our team if it keeps failing, so the reporter never has to submit it twice. Every attempt it records on the SECRET network shows how publishing fails there, which answers the question we asked Palantir. The product tries again after 30 seconds, waiting longer each time, and tells our team after about 15 minutes of failing, then keeps trying every 15 minutes. Until then, readers still see the unit's last status. Our product owner had no concerns with 15 minutes, and we recommend it, but how long a status change may go unseen is yours to set.
- **Getting more of the team onto the SECRET network.** A second laptop arrives on Friday, so one of us can reach the network at any time, and another on Tuesdays and Thursdays. We still need one more (see *Helps in detail*).

### The data: how long reports take, March to July

Each figure is a typical (median) time: the middle unit's figure that month, where each unit's figure is its own middle report. Publishing took no measurable time in any unit or month, so it isn't shown.

| Month | Units reporting | Reports | Incident to recorded | Recorded to submitted | Incident to published |
|---|---|---|---|---|---|
| March | 24 | 1,205 | 7 min | 1 min | 11 min |
| April | 21 | 1,289 | 8 min | 1 min | 15 min |
| May | 22 | 1,405 | 12 min | 2 min | 16 min |
| June | 20 | 2,858 | 8 min | under 1 min | 12 min |
| July | 21 | 1,461 | 16 min | 1 min | 23 min |
| **All five months** | 25 | 8,218 | **10 min** | **2 min** | **15 min** |

**Why the steps don't add up to the total.** Each column is the middle value of its own set of times, and the report in the middle of one step is rarely the one in the middle of the next. Most reports are slow in one step or the other, so each step's typical time looks quick, while the total counts every report's slow step. The total can also include later corrections, which are published as new versions against the same incident, if the data counts them. So read each column on its own. The steps show where the time goes, and the total shows how late readers get a report. We're asking for the times of every report, so we can add up the steps for the same reports and count how many take more than an hour, a day or a week.

July was the slowest month to record a change. June's report count is inflated by one unit, 5 SWS Det 3, which shows 1,557 reports that month, and we're checking whether they are duplicates.

Examples of units at each end, with the typical time to record a change across the months they reported:

| Unit | Months reporting | Reports | Incident to recorded, typical | Slowest month |
|---|---|---|---|---|
| 5 SWS Det 2 | 2 | 6 | 5 days | 10 days (March) |
| 19 SDS (Suitland) | 3 | 7 | 3 hours | 3 hours (May) |
| 53 SOPS | 4 | 22 | 2 hours | 2.5 hours (March) |
| 2 SWS | 4 | 131 | 1 hour | 2.4 hours (May) |
| Fylingdales | 5 | 148 | 40 min | 4.5 hours (May) |
| 12 SWS | 5 | 391 | 34 min | 2.8 days (May) |
| 10 SWS | 5 | 642 | 5 min | 6 min (May) |
| 13 SWS | 5 | 456 | 5 min | 8 min (March) |
| 15 SPSS | 5 | 160 | 3 min | 5 min (June) |

The slowest units send few reports, so they barely move the typical time, but each of their reports reaches readers hours or days after the change. That is why a typical time, or a share of reports on time, could mislead us. We only have typical times, so we can't yet say what share of reports is late. We can say that at least 200 of the 8,218 reports, about 1 in 40, were recorded more than an hour after the incident. That comes from the units whose typical time was over an hour in a month, where at least half the reports took that long. Even if nearly every report arrived on time, the few that didn't may be exactly the changes a command needed to decide on. We don't know yet whether they are, so we'll ask the commands.


## Plans in detail

These are next week's plans, and they're only what the vision needs most. Whatever of this week's plans isn't finished carries over, and we'll start one of these only as one of this week's is done. Checking how quickly reported problems are seen, and preparing the handover, still wait until more of us have access.

### Reaching everyone

- **Finish mapping where the published data goes.** Most of the map is done (see *Progress in detail*). We'll confirm whether the data reaches the Missile Defense Agency's platform and THOR, and whether each report's details reach Maven or only each unit's current status. SPACEFOR-NORTH has told us where it gets unit status today, and we'll review its dashboard and the pages it draws on once it sends the links, and show its team the product on the SECRET network, where we'll also ask which status level each colour on their pages stands for, and what it means, and whether their operations cell can build its page on the data already on Maven. We'll ask the Space Force component command for Europe the same. From what CENTCOM, INDOPACOM and SPACEFOR-NORTH tell us, we'll form a view of which command to work with first: how ready each is to work with us, and how likely we are to succeed together. For each product that reads the data, we'll ask its owners whether they, or the people using it, still ask units for their own copy by phone or email. That tells us whether publishing once really spares units the extra calls and emails.

### Keeping the data up to date

- **Find out why the slowest units record changes late.** We'll ask reporters at those units what happens between the incident and recording it. Do they phone their command first and record later, wait until the problem is fixed, or have no one free to type it? Do they give the real time of the incident? We'll also get the times of every report, not just each unit's typical time, so we can measure how many reports are recorded an hour, a day and a week after the incident, and see how long each report took from start to finish, and count the old reports left waiting in the product. The answer decides what we build: a faster way to record a change, changes recorded from systems themselves, or help for particular units with how they report. We'll bring what we find to you before we build any of it.

### Keeping the product working

- **Try our automated tests on the SECRET network.** They run only on the unclassified network today. We'll start with a small script that checks whether a browser can be opened there. If it can, the tests can catch a change that breaks reporting where units actually report, before and after handoff.


## Helps in detail

### For you to confirm when you have time

None of these holds up our work. If you'd rather we build or fund any of them, we'll rank it against the rest of our work.

- **We recommend not building alerts that tell a command when a report comes in.** Commands read our data in their own products, and many reports arrive long after the unit's phone call. Our reasons are under *Your two requests* above.
- **We recommend not funding a pilot of the switch for behind-the-scenes changes, for now.** Of this year's three faults that stopped units reporting, it would have shortened only one, and only the time from finding the fault to undoing it. If you'd rather fund it, the pilot would first test whether a change tried on one person can still overload something everyone shares. The details are under *Other things we looked into* above.
- **We recommend not building a way to keep reporting while the sign-in and permission service is down,** which we thought of ourselves, because it has never been down.
- **We recommend not building a guard against our changes breaking the commands' products,** because it has never happened.
- **We recommend still showing reporters that their report reached the data,** although they rarely call to check, so they know rather than trust it. It's small, and we'll take it down if reporters tell us they're already sure. The details are under *Other things we looked into* above.
- **We recommend that our team hears about a report that keeps failing to reach the data after about 15 minutes.** Until then the product keeps trying again, and readers see the unit's last status. Our product owner had no concerns. If you'd rather a shorter or longer limit, we'll change it. The details are under *This week's plans* above.

### Access

- **We need help getting one more laptop onto the SECRET network.** From Friday, one of us can reach it at any time and another on Tuesdays and Thursdays, which is enough for next week's plans. A third laptop would let more of our work move at once.

---

## Open questions before sending (delete this section)

1. **This week's plans.** Each is marked "under way", "scheduled" or similar. On 5 October, replace each with what actually happened, and move anything unfinished into Plans. Keep only as many new plans as this week's that finished, in the order listed, and for anything carried over a second week, recheck its epic's value, confidence and complexity, its item's stake, doubt and effort, and its assumptions' severity and uncertainty.
2. **Laptops.** The draft assumes the laptop due on Friday, 2 October, arrives. If it doesn't, put the laptop ask back at the top of Helps, as two more laptops, and update the line in this week's plans.
3. **The name leadership used for the commands' products.** The draft says "their own products". If that name is unclassified and leadership knows it by that name, use it in the alerts bullet so they recognise their request.
4. **Tests or mapping next week?** Mapping where the data goes is planned ahead of trying the automated tests on the SECRET network, because it serves publishing once. Swap them if the test script is nearly done.
5. **Quick questions left out.** Whether one permission covers every change is answered: it does, so nothing changes, and it is left out of Progress. Add it there if you want leadership to see it, and add any quick questions we'll ask next week.
6. **Tone of the alerts bullet.** Check that it reads as answering leadership's request, not refusing it.
7. **Naming units.** The draft names units as examples, so leadership can point to the data. Check that the wording asks why they record late, and doesn't blame their reporters.
8. **One odd month.** 5 SWS Det 3 shows more than half of June's reports, which looks like a bulk load or duplicates. The typical times hold either way, but check it before quoting June's total.
9. **Building while we learn.** On 29 September we moved the engineers from waiting on answers to building small pieces that find the answers: showing reporters their old drafts above the list, warning before a report hides its status change from some readers, and letting reporters see what became of the problems they reported. They also finish recording which unit and page each problem came from. None of this is in Plans yet. Decide whether to add it there, keeping work in progress low. The old-drafts view now counts the old reports left waiting, so drop that from the plan to find out why the slowest units record late. We now plan as if the whole team has access to the SECRET network, and build on the unclassified copy first, so the Plans line saying that checking reported problems and preparing the handover wait for access no longer holds. We also found that the form for reporting a problem refuses at least one signed-in member of our team, with a message that doesn't say what to change. Later on 29 September we went further: we now build first and learn from what reporters do, and ask first only what building can't answer. Fixing the refused form is now itself the way we find out why it refuses, and whether it refuses reporters. We'll build the list of each reporter's problems alongside it and count how often reporters open it, rather than ask first. Two new small pieces replace questions: showing reporters when their report reached the data, and telling them how to fix a draft they got wrong. We dropped a dozen questions whose answers would change nothing we're about to build, including checks on parts of the product that are already built and working. Working out where to start on systems that record their own status now waits until we know why reports are late, and asking the commands whether they needed the late reports waits until the old-drafts view has listed them. Plans above reflect this.
10. **The switch for behind-the-scenes changes.** The Progress bullet recommends not funding a pilot for now, which answers the team's decision brief with a no. Check the team agrees before sending, and decide whether to send the brief with this report, which doesn't mention it. The brief hoped a bad release would reach under 1% of users and be switched off in seconds. Those are our hopes, not targets leadership or the product owner has set, so they are left out. The bullet names the notifications release that broke reporting. Check that leadership knows it by that description, and that it reads as a lesson learned, not as blame.

11. **Sending failed reports again.** On 30 September we moved from waiting on Palantir to building it. The engineers start by trying again after 30 seconds, waiting longer each time, and tell our team after about 15 minutes. The product owner had no concerns with 15 minutes, so it is now in *This week's plans* and listed for leadership to confirm under *Helps in detail*, so the okay is explicit, not implicit. Decide whether to add the work to Plans, keeping work in progress low.

12. **The CSpOC dashboard request.** The section now uses the text the team agreed, naming Dustin, OPS 360, OSIT and who recommends which option. The rest of the report says "the product" for OSIT: use OSIT throughout if leadership knows it by that name. The gap between OSIT and the published data is given as "typically a minute or two", from the recorded-to-submitted times in *The data*. That is a typical time, not a share of reports, so don't say "99%" unless we've counted it. The earlier draft also said we're checking whether CSpOC needs anything about the systems beyond status, which we don't publish, and that the mapping in Plans will show whether other commands' teams know what the platform offers. The agreed text leaves both out. Add them back if they still hold.

13. **Where the data reaches.** The new Progress section comes from the 30 September call with JP, Lambo and Sagar, so check it with them before sending. JP was "pretty sure" the data reaches DAP-C, and Lambo wasn't aware it did. Sagar and JP both have access and can check, and until they do, THOR stays marked "to confirm". COMET 2.0, SSPEED, SMAC and BLUESTAT are spelled from the call's notes, and the transcript spelled them several ways. The diagram is in reports/ as 2026-10-05-data-reach (PDF, PNG and SVG), and git ignores it, so it never reaches GitHub. Check its marking before attaching it. We left the named contacts out: Adam Fortner and Dustin Stringer at CSpOC, Anthony Lauria at Space Systems Command, who manages the Palantir developers behind COMET 2.0 and OPS 360, David King and Adam Colvin for SMAC, and Major Dong for DAP-C. It leads both Progress lists, ahead of your two requests. Move it down if leadership should see their requests answered first.

14. **The SPACEFOR-NORTH meeting.** The new Progress section comes from the 30 September notes. It leaves out the people named: Capt. Chignola at SPACEFOR-NORTH, Maj. McLemore, and JP, the mission engineer who will show SPACEFOR-NORTH the product on the SECRET network. It says "the electronic warfare units" rather than Mission Delta 3: name the delta if leadership knows it by that name. The notes call the quoted commander "BH/CC". Check what that stands for, and whether they're happy to be quoted, before sending. CENTCOM and INDOPACOM were met before SPACEFOR-NORTH. Their notes aren't in the draft yet: CENTCOM's are still being gathered. Check that the names CENTCOM and INDOPACOM are the ones leadership knows, and not their Space Force component commands. More reader interviews are coming. Add each to this section as a bullet, or give each its own heading if they're long, and keep the mapping plan the one plan they feed, so work in progress stays low. The follow-up with SPACEFOR-NORTH's staff is added as three bullets and a line in the Helps bullet on how up to date the data must be. It leaves out Capt. Arney, Capt. Richard, Maj. Mac and JP. The notes call Capt. Richard's cell "TSPOC?", and the draft calls it SPACEFOR-NORTH's new operations cell: check its name and that it belongs to SPACEFOR-NORTH. Capt. Arney briefs three times a week because that is "the rhythm from PACOM": check which command they serve, since SPACEFOR-NORTH serves NORTHCOM. The draft says "chat" for ChatSurfer, and leaves out the cell's "4 or 5 minutes" in future, which the notes don't explain. Check the follow-up's date: the draft doesn't give one. The top Progress point names no one command, and rests on SPACEFOR-NORTH's notes alone: once CENTCOM's and INDOPACOM's are in, check it still holds.

15. **What goes up top.** Progress, Plans and Helps at the top hold only what we judged matters most to the vision, for a reader with a few minutes: three points, two plans and three asks. Everything else is in the detail sections below them. Check the ranking, keep each list this short, and when this week's plans are updated, change the top lines to match.
