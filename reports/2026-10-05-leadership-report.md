# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 29 September – 5 October 2026 · **Status:** DRAFT, not ready to send · **From:** Rise8 product team

---

## Open questions before sending (delete this section)

1. **This week's plans.** Each is marked "under way", "scheduled" or similar. On 5 October, replace each with what actually happened, and move anything unfinished into Plans. Keep only as many new plans as this week's that finished, in the order listed, and for anything carried over a second week, recheck its epic's value, confidence and complexity, its item's stake, doubt and effort, and its assumptions' severity and uncertainty.
2. **Laptops.** Did the laptop due this week arrive? Update the Progress and Problems lines to match.
3. **The name leadership used for the commands' products.** The draft says "their own products". If that name is unclassified and leadership knows it by that name, use it in the alerts bullet so they recognise their request.
4. **Tests or mapping next week?** Mapping where the data goes is planned ahead of trying the automated tests on the SECRET network, because it serves publishing once. Swap them if the test script is nearly done.
5. **Quick questions left out.** Whether one permission covers every change is answered: it does, so nothing changes, and it is left out of Progress. Add it there if you want leadership to see it, and add any quick questions we'll ask next week.
6. **Tone of the alerts bullet.** Check that it reads as answering leadership's request, not refusing it.
7. **Naming units.** The draft names units as examples, so leadership can point to the data. Check that the wording asks why they record late, and doesn't blame their reporters.
8. **One odd month.** 5 SWS Det 3 shows more than half of June's reports, which looks like a bulk load or duplicates. The typical times hold either way, but check it before quoting June's total.
9. **Building while we learn.** On 29 September we moved the engineers from waiting on answers to building small pieces that find the answers: showing reporters their old drafts above the list, warning before a report hides its status change from some readers, and letting reporters see what became of the problems they reported. They also finish recording which unit and page each problem came from. None of this is in Plans yet. Decide whether to add it there, keeping work in progress low. The old-drafts view now counts the old reports left waiting, so drop that from the plan to find out why the slowest units record late. We now plan as if the whole team has access to the SECRET network, and build on the unclassified copy first, so the Plans line saying that checking reported problems and preparing the handover wait for access no longer holds. We also found that the form for reporting a problem refuses at least one signed-in member of our team, with a message that doesn't say what to change. Later on 29 September we went further: we now build first and learn from what reporters do, and ask first only what building can't answer. Fixing the refused form is now itself the way we find out why it refuses, and whether it refuses reporters. We'll build the list of each reporter's problems alongside it and count how often reporters open it, rather than ask first. Two new small pieces replace questions: showing reporters when their report reached the data, and telling them how to fix a draft they got wrong. We dropped a dozen questions whose answers would change nothing we're about to build, including checks on parts of the product that are already built and working. Looking for systems that record their own status now waits until we know why reports are late, and asking the commands whether they needed the late reports waits until the old-drafts view has listed them. Plans below reflect this.
10. **The switch for behind-the-scenes changes.** The Progress bullet recommends not funding a pilot for now, which answers the team's decision brief with a no. Check the team agrees before sending, and decide whether to send the brief with this report, which doesn't mention it. The brief hoped a bad release would reach under 1% of users and be switched off in seconds. Those are our hopes, not targets leadership or the product owner has set, so they are left out. The bullet names the notifications release that broke reporting. Check that leadership knows it by that description, and that it reads as a lesson learned, not as blame.

11. **Sending failed reports again.** On 30 September we moved from waiting on Palantir to building it. The engineers start by trying again after 30 seconds, waiting longer each time, and tell our team after about 15 minutes. That is our starting point, not a limit anyone has set, so it is left out. Ask the product owner whether 15 minutes before our team hears is short enough, and decide whether to add the work to Plans, keeping work in progress low.

12. **The CSpOC dashboard request.** The section now uses the text the team agreed, naming Dustin, OPS 360, OSIT and who recommends which option. The rest of the report says "the product" for OSIT: use OSIT throughout if leadership knows it by that name. The gap between OSIT and the published data is given as "typically a minute or two", from the recorded-to-submitted times in *The data*. That is a typical time, not a share of reports, so don't say "99%" unless we've counted it. The earlier draft also said we're checking whether CSpOC needs anything about the systems beyond status, which we don't publish, and that the mapping in Plans will show whether other commands' teams know what the platform offers. The agreed text leaves both out. Add them back if they still hold.

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA, our government customer. A unit publishes its status once, and it reaches every command, stakeholder and system that needs it, without anyone asking the unit for another call, email or chat beyond the call its command needs within the timing standard. To get there, the data has to stay up to date, keep working and grow to more units without S9LA having to add each one, and matter enough to commands and units that they choose to use it.

## Progress

### Your two requests

- **We won't build alerts that tell a command when a report comes in, and here is why.** Commands such as CSpOC and NSDC read our data in their own products, not in ours, so an alert we built would never reach their watch officers. Their own development teams can build alerts on our data whenever they want them. There's a deeper problem too. The command already gets a phone call from the unit soon after the incident, as the reporting rules require, and many written reports reach the data days or weeks later, so an alert today would tell a watch officer about something they heard of long ago. Alerting on late reports would also single out the units' reporters instead of finding out why reports are late, and could push them back to reporting by phone alone. We aren't setting your request aside. We're working on what makes any alert worth having: data that is up to date. At this week's meetings with the commands, we're showing their teams where new reports arrive, so they can build alerts if they want them.
- **We'll keep pulling in system status automatically, and filling in the report from it, on our list, but we'll test it before we build it.** If a system already records its own status, the product could start a report the moment the status changes, with some of its details already filled in, instead of waiting for a reporter to notice and type it. That would make the data more up to date. It only helps if some systems already record their own status, and if waiting on the reporter is the reason reports are late. We don't know either yet, so it ranks below finding out why reports are late. Its first step is small: once we know why reports are late, we'll look in the data already on the SECRET network for systems that record their own status.

### Other answers

- **Changes to what a unit reports are rare, but we're keeping the work to handle them.** A unit's list of what it reports changes less than once a quarter, usually all at once when it moves under a new command, and each change has taken us a few days. We aren't dropping it, because until the product has a change, that unit's status is missing from the data every command reads, and once the product is handed over, nobody may be able to make the change at all. We'll ask which of these changes must reach the data, and by when, and what commands and units did while one was missing.

- **We won't build a way to keep reporting while the sign-in and permission service is down, because it has never been down.** The one time units couldn't report because of it was this summer, when an update to that service changed how permissions are set up. Several units couldn't report for a day or two, until we set their permissions up again the new way. After we hand the product over, someone else will have to do that, so we'll ask for a named person to own it before handover.

- **We won't build a guard against our changes breaking the commands' products, because it has never happened.** We keep the product's own data apart from the data commands read, so we can change the product without changing what they build on, and we add to that data rather than change it. One risk is left. When we add something new to the data on the SECRET network before the TOP SECRET network has it, reports may stop reaching the TOP SECRET network until it does. That isn't a risk to the mission today. We publish two things: each unit's current status, and the full history of its reports. When the history stopped reaching the TOP SECRET network, the one command reading there kept every unit's current status, which is all it reads, because the current status holds nothing typed by hand. A command there may rely on the history in future, and we may take on a customer that works on the TOP SECRET network, so we'll ask Palantir how to add to the data safely before we next do.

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

That gap is intentional and typically a minute or two, but it's real, so a CSpOC operator could see a unit's status in one colour in OSIT and another in the published data, and start to distrust the published data that every other reader relies on.

### This week's plans

We committed to the five things that matter most to the vision this week, and moved the rest to next week.

- **Releasing a unit's status to our allied partners.** Under way, with two changes. We learned that only one of the two units allies couldn't see is to be released. The other stays not releasable to foreign nationals (NOFORN), so allies will still see nothing from it. And the data can't be released with no caveats, so we're marking the released unit releasable to our Five Eyes partners (REL TO FVEY) instead. We've done this before for other units whose reports allies couldn't read. Once it's done, every unit is marked the same way except the one that stays NOFORN. We'll ask the allied partners whether they now see the released unit's status once it's done. At the same time we're marking our test squad REL TO FVEY too. It isn't a real unit. It lives in the live product on the SECRET network and only our team can use it, so we can test there and reproduce reported problems without confusing real units or sending real reports to a command. Marked like the released unit, it lets us reproduce what our allied partners see. We'll check with the allied partners that they don't mistake it for a real unit.
- **Finding out why some reports reach the data late.** Half done. We know where the time goes, but not yet why. We measured every unit from March to July, in three steps: from the incident until the reporter records the change in the product, from recording it until the report is submitted, and from submission until it is published.
  - **Almost all the wait comes before the change is recorded.** Typically a unit records a change about 10 minutes after the incident. At a handful of units, month after month, it takes hours and sometimes days: 53 SOPS typically takes about 2 hours, 19 SDS (Suitland) about 3 hours, and 5 SWS Det 2 about 5 days. Others record within minutes, such as 10 SWS, 13 SWS and 15 SPSS, all under 6 minutes (see *The data* below).
  - **After that, the product is fast.** Once a change is recorded, the report is typically submitted about a minute and a half later, and published at once. Old reports forgotten in the product were our leading guess, and they are not the main cause.
  - **This falls short of the vision.** A typical report reaches readers about 15 minutes after the incident, and at the slowest units hours or days later. The data holds what commands need to decide, but by the time it arrives it may no longer be true, so it isn't up to date yet.
  - **The real wait may be longer.** Many changes are recorded at the very second of the incident. That suggests reporters sometimes give the moment they type as the incident time, which would hide part of the wait. We also have typical times only, not how many reports are an hour, a day or a week late.
- **Meeting the commands to learn which units they need.** Done, and we won't build a way to bring more units onto the product. CSpOC and NSDC told us they already get every unit they need from Combat Forces Command, whose units are the ones using the product, and S9LA, which sits under Combat Forces Command, has no authority to bring in units from outside it. We're also showing the commands' development teams where new reports arrive in the data, and asking whether they want to build alerts on it.
- **Finding out whether a report that fails to reach the data can be caught and sent again.** Palantir hasn't answered yet, and our engineers judged it quicker to build it than to wait, so we're building it now. When a report fails to reach the data, the product will try again on the reporter's behalf, and tell our team if it keeps failing, so the reporter never has to submit it twice. Every attempt it records on the SECRET network shows how publishing fails there, which answers the question we asked Palantir.
- **Getting more of the team onto the SECRET network.** One laptop was due, and we still need two more (see Problems).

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

## Plans

These are next week's plans, and they're only what the vision needs most. Whatever of this week's plans isn't finished carries over, and we'll start one of these only as one of this week's is done. Checking how quickly reported problems are seen, and preparing the handover, still wait until more of us have access.

### Reaching everyone

- **Finish mapping where the published data goes.** For each system and product that reads it, we'll ask its owners whether they, or the people using it, still ask units for their own copy by phone or email. That tells us whether publishing once really spares units the extra calls and emails.

### Keeping the data up to date

- **Find out why the slowest units record changes late.** We'll ask reporters at those units what happens between the incident and recording it. Do they phone their command first and record later, wait until the problem is fixed, or have no one free to type it? Do they give the real time of the incident? We'll also get the times of every report, not just each unit's typical time, so we can measure how many reports are recorded an hour, a day and a week after the incident, and see how long each report took from start to finish, and count the old reports left waiting in the product. The answer decides what we build: a faster way to record a change, changes recorded from systems themselves, or help for particular units with how they report. We'll bring what we find to you before we build any of it.

### Keeping the product working

- **Try our automated tests on the SECRET network.** They run only on the unclassified network today. We'll start with a small script that checks whether a browser can be opened there. If it can, the tests can catch a change that breaks reporting where units actually report, before and after handoff.

## Problems

### Direction

- **We need you to set how up to date the data must be.** We're aiming to have every change in the data soon after it happens. We'll count each report recorded more than an hour after its incident, and find out why each one was late, rather than report a share on time, which could hide the one report a command needed. How late is too late, and how few late reports is good enough, is yours to set, and we'd like to agree it in this week's conversation.
- **We need S9LA's leadership to agree the vision and say what the enterprise dataset is for.** What mission it ultimately serves decides which units, which kinds of status and which readers matter most, and so what we build next. Until then we rank our work against the vision as proposed.

### Access

- **Access to the SECRET network is still our bottleneck.** Only one person on the team can reach it, on Tuesdays and Thursdays. Much of our work, from reading the late reports to searching for systems that record their own status, goes only as fast as that access allows. One laptop was due this week, and we still need two more. Help getting them would let us move on more of this at once.
