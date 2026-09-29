# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 29 September – 5 October 2026 · **Status:** DRAFT, not ready to send · **From:** Rise8 product team

---

## Open questions before sending (delete this section)

1. **This week's plans.** Each is marked "under way", "scheduled" or similar. On 5 October, replace each with what actually happened, and move anything unfinished into Plans. Keep only as many new plans as this week's that finished, in the order listed, and for anything carried over a second week, recheck its epic's value, confidence and complexity, its item's stake, doubt and effort, and its assumptions' severity and uncertainty.
2. **Laptops.** Did the laptop due this week arrive? Update the Progress and Problems lines to match.
3. **The name leadership used for the commands' products.** The draft says "their own products". If that name is unclassified and leadership knows it by that name, use it in the alerts bullet so they recognise their request.
4. **Tests or mapping next week?** Mapping where the data goes is planned ahead of trying the automated tests on the SECRET network, because it serves publishing once. Swap them if the test script is nearly done.
5. **Quick questions left out.** How often units' lists of what they report change, how often the identity service is down, and whether one permission covers every change are each one question and rank high on our list, but matter less to the vision. Add any we'll ask next week.
6. **Tone of the alerts bullet.** Check that it reads as answering leadership's request, not refusing it.
7. **Naming the slow units.** The late recording sits with a handful of units. The draft doesn't name them, so it can't read as singling out their reporters. Name them only if leadership asks during this week's conversation.
8. **One odd month.** One unit shows more than half of June's reports, which looks like a bulk load or duplicates. The typical times hold either way, but check it before quoting June's total.

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA, our government customer. A unit publishes its status once, and it reaches every command, stakeholder and system that needs it, without anyone asking the unit for another call, email or chat beyond the call its command needs within the timing standard. To get there, the data has to stay up to date, keep working and grow to more units without S9LA having to add each one, and matter enough to commands and units that they choose to use it.

## Progress

### Your two requests

- **We won't build alerts that tell a command when a report comes in, and here is why.** Commands such as CSpOC and NSDC read our data in their own products, not in ours, so an alert we built would never reach their watch officers. Their own development teams can build alerts on our data whenever they want them. There's a deeper problem too. The command already gets a phone call from the unit soon after the incident, as the reporting rules require, and many written reports reach the data days or weeks later, so an alert today would tell a watch officer about something they heard of long ago. Alerting on late reports would also single out the units' reporters instead of finding out why reports are late, and could push them back to reporting by phone alone. We aren't setting your request aside. We're working on what makes any alert worth having: data that is up to date. At this week's meetings with the commands, we're showing their teams where new reports arrive, so they can build alerts if they want them.
- **We'll keep pulling in system status automatically, and filling in the report from it, on our list, but we'll test it before we build it.** If a system already records its own status, the product could start a report the moment the status changes, with some of its details already filled in, instead of waiting for a reporter to notice and type it. That would make the data more up to date. It only helps if some systems already record their own status, and if waiting on the reporter is the reason reports are late. We don't know either yet, so it ranks below finding out why reports are late. Its first step is small, and it's in next week's plans: we'll look in the data already on the SECRET network for it.

### This week's plans

We committed to the five things that matter most to the vision this week, and moved the rest to next week.

- **Releasing the two units' status to our allied partners.** Under way, with one change of approach. The data can't be released with no caveats, so we're marking both units releasable to our Five Eyes partners (REL TO FVEY) instead. We've done this before for other units whose reports allies couldn't read, and these are the last two units allies couldn't see. Once they're done, every unit is marked the same way. We'll ask the allied partners whether they now see both units' status once it's done. At the same time we're marking our test squad REL TO FVEY too. It isn't a real unit. It lives in the live product on the SECRET network and only our team can use it, so we can test there and reproduce reported problems without confusing real units or sending real reports to a command. Marked like every real unit, it lets us reproduce what our allied partners see. We'll check with the allied partners that they don't mistake it for a real unit.
- **Finding out why some reports reach the data late.** Half done. We know where the time goes, but not yet why. We measured every unit from March to July, in three steps: from the incident until the reporter records the change in the product, from recording it until the report is submitted, and from submission until it is published.
  - **Almost all the wait comes before the change is recorded.** Typically a unit records a change about 10 minutes after the incident. At a handful of units, month after month, it takes hours and sometimes days.
  - **After that, the product is fast.** Once a change is recorded, the report is typically submitted about a minute and a half later, and published at once. Old reports forgotten in the product were our leading guess, and they are not the main cause.
  - **This falls short of the vision.** A typical report reaches readers about 15 minutes after the incident, and at the slowest units hours or days later. The data holds what commands need to decide, but by the time it arrives it may no longer be true, so it isn't up to date yet.
  - **The real wait may be longer.** Many changes are recorded at the very second of the incident. That suggests reporters sometimes give the moment they type as the incident time, which would hide part of the wait. We also have typical times only, not how many reports are an hour, a day or a week late.
- **Meeting several commands to learn which units they need.** Scheduled. We're asking which units they need status from that don't publish yet, and how they get it today. We're also showing their development teams where new reports arrive in the data, and asking whether they want to build alerts on it.
- **Asking Palantir whether a failed publish can be detected and retried.** Asked, and waiting on their answer.
- **Getting more of the team onto the SECRET network.** One laptop was due, and we still need two more (see Problems).

## Plans

These are next week's plans, and they're only what the vision needs most. Whatever of this week's plans isn't finished carries over, and we'll start one of these only as one of this week's is done. Checking how quickly reported problems are seen, and preparing the handover, still wait until more of us have access.

### Reaching everyone

- **Finish mapping where the published data goes.** For each system and product that reads it, we'll ask its owners whether they, or the people using it, still ask units for their own copy by phone or email. That tells us whether publishing once really spares units the extra calls and emails.

### Keeping the data up to date

- **Find out why the slowest units record changes late.** We'll ask reporters at those units what happens between the incident and recording it. Do they phone their command first and record later, wait until the problem is fixed, or have no one free to type it? Do they give the real time of the incident? We'll also measure how many reports are recorded an hour, a day and a week after the incident, not just the typical time, and count the old reports left waiting in the product. The answer decides what we build: a faster way to record a change, changes recorded from systems themselves, or help for particular units with how they report. We'll bring what we find to you before we build any of it.
- **Look for systems that already record their own status.** We'll ask the product owner which systems report their own status, and search the data on the SECRET network, with Palantir's help, for any that is already recorded there. For each one we find, we'll note which parts of a report it could fill in, then compare its record with what the unit reported, to see how late, or how often missing, those reports are. If no system records its own status, we'll drop the idea.

### Keeping the product working

- **Try our automated tests on the SECRET network.** They run only on the unclassified network today. We'll start with a small script that checks whether a browser can be opened there. If it can, the tests can catch a change that breaks reporting where units actually report, before and after handoff.

## Problems

### Direction

- **We need you to set how up to date the data must be.** We're aiming to have every change in the data soon after it happens, and we'll measure it as the share of reports recorded more than an hour after the incident. How far that share must fall, and by when, is yours to set, and we'd like to agree it in this week's conversation.
- **We need S9LA's leadership to agree the vision and say what the enterprise dataset is for.** What mission it ultimately serves decides which units, which kinds of status and which readers matter most, and so what we build next. Until then we rank our work against the vision as proposed.

### Access

- **Access to the SECRET network is still our bottleneck.** Only one person on the team can reach it, on Tuesdays and Thursdays. Much of our work, from reading the late reports to searching for systems that record their own status, goes only as fast as that access allows. One laptop was due this week, and we still need two more. Help getting them would let us move on more of this at once.
