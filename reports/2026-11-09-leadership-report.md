# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 3 – 9 November 2026 · **Status:** Open · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. Every operational unit presented to or retained by a command publishes its status once, and every command, stakeholder and system that needs it reads the same report in its own products, without calling the unit. That status has to be up to date and accurate, matter enough to commands and units that they choose to use it, and keep working as units are added and the product is handed over.

## Progress

- **A squadron told us why its crews call before they report in the product.** 5 SWS Det 1 said a call is faster and gets them the acknowledgement their commands require. The product gives them no sign that a command has read a report. We've added showing the command's acknowledgement to the ideas we may build, once we know a command would accept it instead of a call. It moves *up to date and accurate*.
- **The developer behind two commands' views fixes our data by hand.** He built CSpOC's operations view and worked on SPACECOM J3's common operating picture. He renamed most systems by hand to names CSpOC knows, and put each one on a map himself. So publishing where each system is, and the name commands use, now ranks higher. It moves *mission relevant*.

## Plans

These carry over from last week's report. The rest is under *Plans in detail* below.

- **Generate a joining unit's page from data.** This tests whether a new unit can join without an engineer building its page, so the 16 units still to join can do so by February. It moves *reach every unit*.
- **Show six units their oldest waiting drafts first.** At these units, reports lose most of their time while drafts wait to be sent. We'll measure week by week whether their reports go in sooner. It moves *up to date and accurate*.
- **Check permission on every change to a unit's data.** Today the product checks it only when it decides what a page offers. It moves *up to date and accurate*.

## Helps

- **Confirm that we leave 3 and 5 SOPS out for now.** We recommend this because their classification makes bringing them in too hard for now. It replaces our earlier ask to decide whether to invest in access to their special access program. The reasons are under *Progress in detail*.
- **Confirm that 13 units don't need to publish.** We asked for this before, and it is still open. The reasons are in the report for 13 to 19 October.

---

## Progress in detail

### What happened to last week's plans

- **Generating a joining unit's page from data.** Under way.
- **Showing six units their oldest waiting drafts first.** Under way.
- **Checking permission on every change to a unit's data.** Under way.

### Which units we aim to bring in

- **77 SURS is now one of them.** It is a Delta 7 squadron presented to a component field command. It joins with MD3's electronic warfare squadrons, the first group.
- **We recommend leaving 3 and 5 SOPS out for now.** They are presented to NSDC and work in a special access program, which nobody on the team has access to. Their classification also means their real pages and data could exist only on the TOP SECRET network, where the product doesn't run yet. So bringing them in would need engineers read in to the program and the product running on the TOP SECRET network, about four months of work. NSDC keeps getting their status the way it does today.
- **So 16 units are still to join:** the six squadrons presented to component field commands, then the ten cyber and ISR squadrons that are retained for internal operations.

### What 5 SWS Det 1 told us

On 3 November we spoke with 5 SWS Det 1's deputy commander and crew about how they report an outage.

- **They call first, because a call is faster and gets acknowledgement.** Their commands, MWC and CSpOC, set how fast a change must be reported, and require the unit to get acknowledgement that the report was received. A call gives both. The product gives the crew no sign that anyone has read their report. So they call, and report in the product afterwards. We'll ask the commands whether an acknowledgement in their own product could replace the call, before building anything.
- **They report the same thing several ways.** The same template goes by phone and by chat to both commands, and into the product for CSpOC.
- **The first report rarely has the root cause.** Crews troubleshoot and report at the same time, and report once an outage lasts past a set time. Reporters can already correct a report once they know more.
- **They expected a drafted report to be sent.** They said it doesn't make sense that drafts aren't sent out. This squadron is one of the six about to see their oldest waiting drafts first. So we'll ask its reporters whether their drafts wait because they thought they had been sent, not only because newer drafts bury them.
- **They send duplicate reports to replace an old one, and asked to cancel a report.** This backs our plan to let reporters mark a wrong report as wrong.
- **Planned maintenance has no clear place in their reporting.** Two commands have asked for it already.
- **They prefer the card view** of a unit's status.

### What the developer behind CSpOC's and SPACECOM's views told us

On 3 November we spoke with the Palantir developer who built CSpOC's operations view and worked on SPACECOM J3's common operating picture. SPACECOM J3's picture reads our data today.

- **He renamed most systems by hand.** At least seven in ten systems carry a unit's name for them that CSpOC's users don't recognise. He wrote the names CSpOC knows into his own code, sometimes in full and sometimes in short.
- **He put each system on a map by hand.** He took a list of site names a CSpOC officer had sent round and turned each one into a point on the map. CSpOC's former watch chief asked for the same in October. So publishing each system's location, and the name commands use for it, now ranks higher.
- **He asked what each system is and why it matters.** When a system changes colour on a map, the people reading it can't tell what it is. He added descriptions from that same list, and said they aren't good. We've added publishing a short description of each system to the ideas we may build, once watch officers tell us they need it.
- **He suggested a contact for each system's owner,** so a reader could ask why its status changed. We recommend not adding it. Each report already says why a system is down, and the vision is that readers no longer need to call the unit.
- **He suggested units keep this information themselves,** since they know their systems best. That is part of a later idea, letting units add their own systems without our team.
- **The map tool his views use may not be on the unclassified copy of Warp Core,** where we build and test first. Our team will raise this with the platform team this week.

### A break in publishing that our release checks missed

By 10 November, units' reports still reached commands, but the status each report carried stopped updating. So a command could see a system as fully working after its unit reported it down. No report was lost. Our engineers restored the live copy on the SECRET network with a temporary fix. The break showed first in the staging copy there, where we check each release before it goes live. Nobody noticed, because our checks there stopped before the step that publishes a status. Had we looked at the status dashboard in staging, we would have seen it.

Our engineers have since found how it broke. One release updated two parts of the product together. One of them offered new settings for the security markings of the data that publishing reads. Left empty, these settings should have changed nothing. Even so, that data appears to have been re-marked from US-only to releasable to allies. Publishing then read nothing and cleared every status. The temporary fix is a copy of that data our engineers made by hand, marked correctly. A release can't re-mark it. We plan to replace the part of the product that reads this data, and once we do, the hand-made copy is no longer needed.

## Plans in detail

- **Checking every release all the way to the status dashboard.** We'll fix the staging copy the same way as the live one. Then both our release checklists, for the unclassified and SECRET networks, will follow a test status change until it shows on the status dashboard, in staging before a release goes live and again after. The incident isn't closed until both checklists hold that check. It moves *up to date and accurate*.
- **Finishing the release that broke publishing, safely.** We'll repeat the release in staging and record every security marking setting it offers, to find which part re-marked the data. Then we'll finish it in staging and on the live copy, planned for 1 December, and add a step to our release checklist that checks these settings. We recommend keeping the hand-made copy in every copy of the product until the part that reads it is replaced. It moves *up to date and accurate*.
- **Next: the faults found so far**, in this order: checking permission on every change; the training and operations mode switch; the false alarms in our failure alerts; the stray line in the drafted email; marking which tab is open on a unit's page; taking down an old outage notice; then the fault in dismissing a draft. After those comes letting reporters mark a wrong report as wrong, because it relies on the dismissing fault being fixed.
- **Our status dashboard in the automated tests**, so a change that drops a report from it is stopped before release.
- **Showing 4 EWS, the first electronic warfare squadron, a demo of its page**, once a generated page works. We meet it in person on 5 or 9 November. If the page isn't ready, that meeting gathers what it needs.
- **Settling the rest of the checklist differences**, one at a time.
- **Smaller work, when there's room:** the switch that checks our failure alerts, and the automated test for allied reporters' reports.

## Helps in detail

Smaller recommendations to confirm when you have time. The reasons are under *Progress in detail*.

- **Confirm that we don't add a contact for each system's owner** to the published data.
- **Confirm that we keep the hand-made fix for publishing** in every copy of the product, rather than going back to the original setup, until the part that reads it is replaced.
