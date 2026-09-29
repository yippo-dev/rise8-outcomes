# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 22–28 September 2026 · **Status:** DRAFT · **From:** Rise8 product team

---

## Progress

- **We get alerts when a report fails to go through.** If a unit reporter's attempt to submit or correct a status report fails, we are notified automatically. We can start fixing the fault without waiting for a reporter to tell us.
- **We decided not to add alerts for status changes.** A reporter records a status change before writing its report. The product doesn't accept a time of incident in the future, and our monitoring can't tell that normal check apart from a real fault, so every such mistake would reach us as a false alarm. The only clean fix was to split the form into two steps: check the time first, then fill in the rest. That adds a step to every status change, entered while the unit is working an incident. We judged the extra step to cost reporters more than the alert would gain us. We'll still hear about faults there: when report submissions broke, unit operators told us through the product's "Report a problem" tool.
- **Our activity dashboard proved its value.** It tracks the reports arriving from each unit and rolls them up to the command that has tactical control of it, such as CSpOC or NSDC, over rolling 1-hour and 4-hour windows, on both the SECRET and TOP SECRET networks, so we can see whether activity is normal. It caught a defect where data had stopped publishing on the TOP SECRET network, which no one at the units could have seen, and we fixed it.
- **More of the team can now check the product on the SECRET network.** Until now only one person had access, on Tuesdays and Thursdays, so a problem reported through "Report a problem" could sit for several days before anyone saw it. Several team members now have laptops that reach the SECRET network and check it.

## Plans

- **Ask Palantir whether a failed publish can be detected and retried.** The activity dashboard shows when publishing stops altogether, but not when a single report fails to publish. If the platform can catch and retry that report, every status still reaches every subscriber without the unit resubmitting it, which is the core of publishing once for anyone to subscribe.
- **Get the rest of the team onto the SECRET network.** Another team member is picking up a laptop this week, so reported problems are seen sooner.
- **Check that problems are now picked up quickly.** With more people watching, we'll check how soon each reported problem is seen, and whether the team taking over the product will watch for them the same way.

## Problems

- **Access to the SECRET network has been our bottleneck.** With one person on two days a week, faults took days to see. New laptops are easing this, but the rest of the team is still waiting on theirs. We'll raise it if pickups slip.
