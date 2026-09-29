# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 22–28 September 2026 · **Status:** DRAFT · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA, our government customer. A unit publishes its status once, and it reaches every command, stakeholder and system that needs it. Nobody asks the unit for another call, email or chat beyond the call its command needs within the timing standard. To get there, the data has to stay up to date, keep working and grow to more units without S9LA having to add each one, and matter enough to commands and units that they choose to use it. Built that way, it becomes an enterprise dataset of unit status. We need your help to confirm this vision and to say what that dataset is ultimately for (see Problems).

## Progress

### Direction

- **We ranked our work against the proposed vision.** Releasing two units' status to our allied partners comes first, because it's ordered and needs almost no building. Keeping the data up to date comes next, because the data is only worth reading if it's current. Next come letting others keep each unit's list of what it reports up to date without us, and making sure the systems reading our data don't break when the product changes. Adding more units waits until the commands tell us which ones they need. Features that help one reporter but don't make the data more current, reach further or grow without us have dropped down the list.

### Reaching everyone

- **Our allied partners couldn't see two units, and we now have the order to fix it.** Both units' status was marked SECRET and not releasable to foreign nationals (NOFORN), so allied partners reading the same published data saw nothing from them. The markings worked as intended. It was the marking itself that shut allies out. We have the order to mark both units SECRET with no caveats. Because it lets new readers see the data with almost no building, it now tops our list.
- **Publishing once is already reaching further than we built it to.** We have started mapping where the published data goes, and it already feeds at least three different systems and products. We believe they get it without anyone asking units for more calls or emails, but we haven't checked that yet.

### Catching faults

- **We decided not to add alerts for status changes.** A reporter records a status change before writing its report. The product doesn't accept a time of incident in the future, and our monitoring can't tell that normal check apart from a real fault, so every such mistake would reach us as a false alarm. The only clean fix was to split the form into two steps: check the time first, then fill in the rest. That adds a step to every status change, entered while the unit is working an incident. We judged the extra step to cost reporters more than the alert would gain us. We'll still hear about faults there: when report submissions broke, unit operators told us through the product's "Report a problem" tool.
- **Automated tests now check the most important ways units report, instead of our testing them by hand.** Testing each change by hand took us hours, so every fix and new feature reached unit reporters, and the commands reading their reports, that much later. The tests check a unit recording one status change and submitting its report, recording several changes at once, submitting several reports at once, doing both in one go, and correcting a report already sent. We built them before this period and are reporting them now. This period we learned they run on a government-furnished Windows laptop, so the team taking over the product can run them without our machines. They run on NIPR, the network for controlled unclassified information, with made-up data, not on the SECRET network where units actually report.

## Plans

### Reaching everyone

- **Release the two units' status to our allied partners.** We'll mark both units SECRET with no caveats. The order covers every status change the units have ever reported, so allied partners will see where each system stands today in their own products, as every other reader does. Each written report keeps the marking its reporter gave it, which can be any level, so allies see a past report's details only where it was already releasable. Afterwards we'll ask the allied partners whether they now get both units' status from the data. We'll also check that the units' reporters mark new reports without the caveat, so allies see the reason for a change and when the unit expects to recover.
- **Meet several commands to learn what they need reported.** We'll ask which units they need status from that don't publish yet, and how they get it today, to see whether it's worth bringing more units' reporters onto the product. If it is, S9LA doesn't have to be the one who brings new units on or keeps their lists of what they report up to date. We're planning for the team taking over the product, or whoever S9LA names, to do that, so the dataset keeps growing without S9LA doing it.
- **Finish mapping where the published data goes.** For each system and product that reads it, we'll ask its owners whether they, or the people using it, still ask units for their own copy by phone or email. That tells us whether publishing once is really sparing units the extra calls and emails.

### Keeping the data up to date

- **Find out why some reports reach the data days or weeks late.** Our records show the data isn't always up to date. We expect a report to come in an hour or a day late, because a call or chat is still the unit's main way to report, and the product comes second. Reports that come in days or weeks late suggest something more. We think technology can fix part of it, for example unfinished reports getting buried under newer ones on the unit's page. We'll look at the late reports and ask reporters at several units why they waited. Up-to-date data is what makes the dataset worth reading.

### Catching faults

- **Ask Palantir whether a failed publish can be detected and retried.** The activity dashboard shows when publishing stops altogether, but not when a single report fails to publish. If the platform can catch and retry that report, every status still reaches every subscriber without the unit resubmitting it.
- **Get more of the team onto the SECRET network.** One team member is getting a laptop that reaches it this week, and we're working to get laptops for two more team members, so reported problems are seen sooner.
- **Check that problems are picked up quickly once more of us have access.** We'll check how soon each reported problem is seen, and whether the team taking over the product will watch for them the same way.
- **Find out whether the same tests can run on the SECRET network.** We'll ask Palantir and try a run there. If they can, a change that breaks reporting only on the SECRET network gets caught before units meet it, which keeps the product working as it changes, before and after handoff.

## Problems

### Direction

- **We need S9LA's leadership to agree the vision and say what the enterprise dataset is for.** We're proposing to build toward data that units keep up to date, that reaches every command and system, and that grows without S9LA having to add each unit. What mission it ultimately serves decides which units, which kinds of status and which readers matter most, and so what we build next. We'd like leadership to confirm or change the vision, and spell out that mission with us. Until then we rank our work against the vision as proposed.

### Catching faults

- **Access to the SECRET network is our bottleneck.** Only one person on the team can reach it, on Tuesdays and Thursdays, so a problem reported through "Report a problem" can sit for several days before anyone sees it. Nobody on the team has a laptop that reaches it yet. One is due this week, and we still need two more. Help getting those two laptops would let us see faults the day they're reported.
