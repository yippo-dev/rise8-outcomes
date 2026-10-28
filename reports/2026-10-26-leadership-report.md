# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 20–26 October 2026 · **Status:** Ready to send · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. Every operational unit presented to or retained by a command publishes its status once, and every command, stakeholder and system that needs it reads the same report in its own products, without calling the unit. That status has to be up to date and accurate, matter enough to commands and units that they choose to use it, and keep working as units are added and the product is handed over.

## Progress

The things that matter most to the vision this week. The detail is under *Progress in detail* below.

- **We found a fault in dismissing a draft.** A reporter who dismisses a draft can ask for the system's status on their page to go back to what it was. When another draft for the same system is still waiting, the page goes back to the last status sent, not to the change still waiting. So the page can show a status nobody recorded last. Readers see nothing wrong, because nothing is sent. But where a unit's rules work out a status from its systems' statuses, that status may come out wrong too. We haven't checked that yet.
- **We're checking our manual test checklist against how we describe the product.** The checklist has about 50 checks the team runs by hand before each release. We found 21 places where it and our description differ. We're settling them one at a time, testing in the product where nobody is sure. Eight are settled so far: three about dismissing drafts, two about the email drafted from a report, one about what someone without access sees, and two about changing to and from training mode. Three need a fix: the fault above, a small one in the email, and one on a unit's page.
- **We're adding a way to check our failure alerts before each release.** Today nothing can make a report fail on purpose in the live product. So a change that silenced the alerts would go unnoticed until a real report failed and a reporter had to tell us. A switch on our test unit will make its reports fail while it is on, and touch no other unit.

## Plans

Our main plans for this week, carried over from last week. The rest is under *Plans in detail* below.

- **Generate a joining unit's page from data.** This tests whether a new unit can join without an engineer building its page, so the 16 units still to join can do so by February. It moves *reach every unit*.
- **Show six units their oldest waiting drafts first.** At these units, reports lose most of their time while drafts wait to be sent. We'll measure week by week whether their reports go in sooner. It moves *up to date and accurate*.
- **Fix the labels on a unit's report history.** Some values show under the wrong name, such as the reason for a status under the name of who changed it. It moves *up to date and accurate*.

## Helps

We asked for these last week, and they are still open.

- **Decide whether to invest in bringing 3 and 5 SOPS in.** They work in a special access program, which nobody on the team has access to. If the investment is agreed, we'll need help getting one or more of four engineers, who already hold TS/SCI clearances, read in to it.
- **Confirm that 13 units don't need to publish.** The reasons are in last week's report.

---

## Progress in detail

### What happened to last week's plans

- **Generating a joining unit's page from data.** Carried over into this week.
- **Showing six units their oldest waiting drafts first.** Carried over into this week. Its rules are settled: a draft counts as waiting after 30 minutes, and the list of drafts opens whenever a reporter records a change.
- **Fixing the labels on a unit's report history.** Carried over into this week.
- **Simplifying the code behind reporting.** Not started. It waits until four checks are in place, so a mistake in it can't reach reporters unnoticed: permission checked on every change, the false alarms gone from our failure alerts, our status dashboard in the automated tests, and the four test users on the SECRET test copy.
- **Showing the first electronic warfare squadron a demo of its page.** Not started. It waits until a generated page works.
- **Fixing the faults found last period.** Not started. They are next after this week's plans, in the order under *Plans in detail*.

### A fault in dismissing a draft

A reporter dismisses a draft when the change turns out not to be real. The product keeps the dismissed draft, because government data is not deleted, and never sends it. The unit's reporters see it on a tab of dismissed drafts. Readers never see it. To dismiss a draft, the reporter gives a reason and a classification marking, and both are required.

The reporter also chooses whether to put the system's status on their page back. A system has two statuses on the page: the last one sent, which readers see, and the one the reporter last recorded, which includes drafts not yet sent. Putting the status back should return the recorded status to the newest change still left. We tested it in the product on 21 October. With one draft waiting, it works. With two, it doesn't: dismissing either draft returned the page to the last status sent, and ignored the draft still waiting. The product warns of this beside the choice. It says there may be discrepancies if several changes are made to the same system. We'll fix it so the page returns to the newest change still left.

A reporter can also choose not to put the status back. Nobody on the team could say why at first. It turns out to be how a reporter fixes a recorded status that has gone wrong without sending a report: they record the right status, then dismiss it without putting the status back. We recommend keeping the choice for that reason.

When reporters can mark a sent report as wrong, the recorded status will go back the same way, so a report marked wrong stops counting toward either status.

### Our manual test checklist against how we describe the product

Before each release, the team still runs about 50 checks by hand, some of them 16 steps long, on top of the automated tests. We compared each check with how we describe the product and found 21 differences. Some are places where the product does more than we describe, such as notes on a status change, a button for one unit's mission system document, and downloading a table as a spreadsheet. Some are places where the two disagree, such as what the email drafted from a report contains, or what the page tells someone without permission to change a unit. And some checks test behaviour that fixes already planned will change, so those checks will need updating when the fixes go live. We are settling them one at a time, testing in the product where nobody is sure. Three are settled so far about dismissing drafts, as described above.

The fourth is the email a reporter can draft from a sent report, for a stakeholder who still wants status by email. The product adds a line for the reporter's threat determination when they gave one, which we hadn't described, so we've described it now. Testing it, we found that a report at full capability, which has no estimated return time, gives an email ending "ETRO: undefined". We'll fix it so the line is left out, as the threat determination line already is when empty.

The fifth is where that email opens. The reporter drafts it from the tab of sent reports on their unit's page. It opens in a note in the reporter's own workspace, shared with no one, so nobody else can read it. While checking this, we found that the page doesn't show which of its three tabs is open: unsent drafts, sent reports or dismissed drafts. So a reporter could take a draft for a report already sent. We'll fix it so the open tab is marked.

The sixth is what the page tells someone without permission to change a unit. The product does better than we described. It marks the page as view only and tells them to ask the unit's administrators, the members of their unit who grant access. It does this on every unit they can't change, including one whose access was removed, and not only for someone with no access at all. We've described it as the product does it.

The seventh and eighth are about changing between training mode and real reporting. The checklist said only a crew commander can change mode. In fact any reporter can, and a window asks them to confirm or cancel. Cancel always works, so this window is not the one that traps reporters, which we still plan to fix. The checklist will be corrected when that fix is checked.

The size of the checklist also shows how much testing is still done by hand. Our automated tests cover the main ways of recording, sending and correcting a report, but not dismissing drafts, permissions, classification markings, the training mode, or the status a unit's rules work out. We'll come back with a recommendation on which of those to automate.

### Checking our failure alerts before each release

When a report fails to save, our team gets an alert, so we can fix the fault before reporters have to tell us. We're adding a switch on our test unit, which is not a real unit and is open only to our team. While the switch is on, the test unit's reports fail to save on purpose, so we can check the alert still arrives during each full round of testing. We turn it off once we've checked. It touches no other unit, and if the product can't tell whether the switch is on, the test unit's reports save as usual. We recommended against using switches like this to release a change to some users first. This one releases nothing to anyone. It only makes our test unit fail.

### An allied reporter's report can be read by every ally cleared as they are

A reporter from one of our Five Eyes partners can see only what is released to them, and can't mark a report higher than that. So every ally with the same clearance can read the whole of their report. A tester proposed checking this, and the product passed. We're adding an automated test so a later change can't break it without anyone noticing.

### Releasing 2 NWS to allies is finished

2 NWS's status has been released to our Five Eyes partners since 8 October. The last step is done too. Our test unit is now marked the same way as 2 NWS, so we can reproduce a problem an ally has with a unit's status. 10 SOPS, which the order doesn't name, stays hidden from allies.

## Plans in detail

- **Next: the faults found so far**, in this order: the fault that can undo a reporter's fix; checking permission on every change; the training and operations mode switch; the false alarms in our failure alerts; the stray line in the drafted email; marking which tab is open on a unit's page; then the fault in dismissing a draft. After those comes letting reporters mark a wrong report as wrong, because it relies on both the first fault and the dismissing fault being fixed.
- **Simplifying the code behind reporting**, once its four checks are in place. It moves *adaptable*.
- **Showing the first electronic warfare squadron a demo of its page**, once a generated page works.
- **Settling the rest of the checklist differences**, one at a time.
- **Smaller work, when there's room:** the switch that checks our failure alerts, and the automated test for allied reporters' reports.

## Helps in detail

Smaller recommendations to confirm when you have time. The reasons are under *Progress in detail*.

- **Confirm that putting the status back returns it to the newest change still left**, not to the last status sent, when a reporter dismisses a draft.
- **Confirm that reporters keep the choice not to put the status back**, so they can fix a recorded status that has gone wrong without sending a report.
- **Confirm that marking a sent report as wrong also puts the recorded status back** the same way.
- **Confirm that we add a switch on our test unit that makes its reports fail on purpose**, to check our failure alerts before each release.
