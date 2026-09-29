# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Date:** 28 September 2026 · **Status:** DRAFT · **From:** Rise8 product team

---

## Progress

What we finished during this reporting period.

- **We now get alerts when a report fails to go through.** If a unit reporter tries to submit a status report or correct one, and it fails, the product team is notified automatically. We can start fixing the fault before the reporter tells us, often before other reporters run into it.
- **We looked into alerts for status changes, and recommend against them.** A reporter records a status change before writing its report. The product doesn't accept a time of incident in the future, and our monitoring can't tell that normal check apart from a real fault, so every such mistake would reach us as a false alarm. The only clean fix was to split the form into two steps: check the time first, then fill in the rest. That adds a step to every status change, entered while the unit is working an incident. We judged that extra step to cost reporters more than the alert would gain, so we didn't build it. Alerts cover report submissions and corrections only.
- **We confirmed we will still hear about status-change problems.** Unit operators already use the product's "Report a problem" feedback tool to tell us when something is wrong, so a broken status change still reaches us.
- **The written requirements now match the product.** The spec records which actions send alerts, which don't, and why (Epic 30). The feedback tool is the first slice of the roadmap's "Tell the team that runs the product when something is wrong" (Epic 24). Because operators have already used it, that work is now our top roadmap priority.

## Plans

Our goals for the next reporting period.

- **Finish the feedback tool (Epic 24).** Record which unit and page each problem came from, so we don't have to ask the reporter (Item 51). Let reporters see whether each problem they reported is open, fixed or withdrawn (Item 52).
- **Check that in-app notices are enough (Item 53).** Today the feedback tool notifies the product team only inside the product. We will check how quickly problems are picked up, and ask the team taking over the product whether they will watch those notices. If not, we will add a notice outside the product.
- **Confirm that reporters use the feedback tool when a status change fails (A38).** Over the sample period, we will ask reporters at units the product owner names whether recording a status change ever failed for them, and check whether each failure reached us.
- **Carry on with the work already planned.** Ask the platform owners how often publishing fails and whether a failed publish can be detected and retried (Items 24 and 25), and keep dismissed drafts on record (Item 48).

## Problems

Roadblocks, risks and unfinished items.

- **Status changes have no automatic alerts, by our choice.** A fault there reaches us only if a reporter tells us. If reporters work around a fault by phone or email instead, it could go unnoticed (A38). We will measure this, and revisit alerts if the feedback tool misses failures.
- **The feedback tool is only partly built.** Problems arrive without the unit or page, notices appear only inside the product, and reporters can't see whether their problem was fixed. After handoff, a notice nobody opens could sit unseen (A39).
- **Invalidating a report sends no alert either.** Invalidations should be rare, so we have not prioritised it, but a failed invalidation would leave a wrong status showing until someone reports it.
- **Alerts don't cover publishing.** A report that saves but then fails to reach the published dataset is a separate problem (Epic 14). It depends on questions still open with the platform owners (Items 24 and 25).
