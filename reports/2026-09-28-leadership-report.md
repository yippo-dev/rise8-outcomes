# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 22–28 September 2026 · **Status:** DRAFT · **From:** Rise8 product team

---

## Our vision

A unit publishes its status once, and it reaches every command, stakeholder and system that needs it. Nobody asks the unit for another call, email or chat beyond the call its command needs within the timing standard. To get there, the data has to stay up to date, keep working and grow to more units without Rise8, and matter enough to commands and units that they choose to use it. Built that way, it becomes an enterprise dataset of unit status. We need your help to say what that dataset is ultimately for (see Problems).

## Progress

- **Publishing once is already reaching further than we built it to.** We have started mapping where the published data goes, and it already feeds at least three different systems and products. We believe they get it without anyone asking units for more calls or emails, but we haven't checked that yet.
- **We ranked our work against the vision.** Keeping the data up to date now comes first, because the data is only worth reading if it's current. Next come letting others keep each unit's list of what it reports up to date without us, and making sure the systems reading our data don't break when the product changes. Adding more units waits until the commands tell us which ones they need. Features that help one reporter but don't make the data more current, reach further or grow without us have dropped down the list.
- **We get alerts when a report fails to go through.** If a unit reporter's attempt to submit or correct a status report fails, we are notified automatically. We can start fixing the fault without waiting for a reporter to tell us.
- **We decided not to add alerts for status changes.** A reporter records a status change before writing its report. The product doesn't accept a time of incident in the future, and our monitoring can't tell that normal check apart from a real fault, so every such mistake would reach us as a false alarm. The only clean fix was to split the form into two steps: check the time first, then fill in the rest. That adds a step to every status change, entered while the unit is working an incident. We judged the extra step to cost reporters more than the alert would gain us. We'll still hear about faults there: when report submissions broke, unit operators told us through the product's "Report a problem" tool.
- **Our activity dashboard proved its value.** It tracks the reports arriving from each unit and rolls them up to the command that has tactical control of it, such as CSpOC or NSDC, over rolling 1-hour and 4-hour windows, on both the SECRET and TOP SECRET networks, so we can see whether activity is normal. It caught a defect where data had stopped publishing on the TOP SECRET network, which no one at the units could have seen, and we fixed it.
- **More of the team can now check the product on the SECRET network.** Until now only one person had access, on Tuesdays and Thursdays, so a problem reported through "Report a problem" could sit for several days before anyone saw it. Several team members now have laptops that reach the SECRET network and check it.

## Plans

- **Ask Palantir whether a failed publish can be detected and retried.** The activity dashboard shows when publishing stops altogether, but not when a single report fails to publish. If the platform can catch and retry that report, every status still reaches every subscriber without the unit resubmitting it.
- **Find out why some reports reach the data days or weeks late.** Our records show the data isn't always up to date. We expect a report to come in an hour or a day late, because a call or chat is still the unit's main way to report, and the product comes second. Reports that come in days or weeks late suggest something more. We think technology can fix part of it, for example unfinished reports getting buried under newer ones on the unit's page. We'll look at the late reports and ask reporters at several units why they waited. Up-to-date data is what makes the dataset worth reading.
- **Meet several commands to learn what they need reported.** We'll ask which units they need status from that don't publish yet, and how they get it today, to see whether it's worth bringing more units' reporters onto the product. If it is, we don't have to be the ones who bring new units on or keep their lists of what they report up to date. We're planning for the team taking over the product, or whoever the program office names, to do that without us, so the dataset can keep growing after we leave.
- **Finish mapping where the published data goes.** For each system and product that reads it, we'll ask its owners whether they, or the people using it, still ask units for their own copy by phone or email. That tells us whether publishing once is really sparing units the extra calls and emails.
- **Get the rest of the team onto the SECRET network.** Another team member is picking up a laptop this week, so reported problems are seen sooner.
- **Check that problems are now picked up quickly.** With more people watching, we'll check how soon each reported problem is seen, and whether the team taking over the product will watch for them the same way.

## Problems

- **We need leadership to say what the enterprise dataset is for.** We're building toward data that units keep up to date, that reaches every command and system, and that grows without us. What mission it ultimately serves decides which units, which kinds of status and which readers matter most, and so what we build next. We'd like leadership to spell that out with us.
- **Access to the SECRET network has been our bottleneck.** With one person on two days a week, faults took days to see. New laptops are easing this, but the rest of the team is still waiting on theirs. We'll raise it if pickups slip.
