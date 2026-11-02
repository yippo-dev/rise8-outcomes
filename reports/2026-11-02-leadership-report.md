# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 27 October – 2 November 2026 · **Status:** Ready to send · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. Every operational unit presented to or retained by a command publishes its status once, and every command, stakeholder and system that needs it reads the same report in its own products, without calling the unit. That status has to be up to date and accurate, matter enough to commands and units that they choose to use it, and keep working as units are added and the product is handed over.

## Progress

On 29 October we released three changes that reporters and readers rely on, the first three points below. What each one lets users do, and the rest of the detail, is under *Progress in detail* below.

- **A reporter's fix to a wrong status now sticks.** Reporters fix a wrong status by recording the right one at the same time as the wrong one. Sometimes the product kept the wrong one, and every reader saw it. Since Thursday's release, the status recorded last always wins. It moves *up to date and accurate*.
- **A unit's report history shows each value under the right name.** The reason a system was down showed under the name of who changed it, and the other way round. So an incoming reporter could read the wrong reason. Readers were never affected. Fixed in Thursday's release.
- **Every report now takes one path through our code.** There were seven paths through recording, sending and correcting a report, and a change had to work on each. Now there are three, one for each. Nothing reporters or readers see has changed. Changes to reporting should now reach reporters sooner, with less risk of stopping them reporting. It moves *adaptable*.
- **4 EWS, the first electronic warfare squadron to join, told us what could stop it switching.** Each component command asks for different details in a report. Commands deliberately control when a change reaches their general. And crews will keep posting on chat until their commands read our data. We are taking these into the squadron's first working session. It moves *reach every unit*.

## Plans

Our main plans for this week. The rest is under *Plans in detail* below.

- **Generate a joining unit's page from data.** This tests whether a new unit can join without an engineer building its page, so the 16 units still to join can do so by February. It moves *reach every unit*.
- **Show six units their oldest waiting drafts first.** At these units, reports lose most of their time while drafts wait to be sent. We'll measure week by week whether their reports go in sooner. It moves *up to date and accurate*.
- **Check permission on every change to a unit's data.** Today the product checks it only when it decides what a page offers. It moves *up to date and accurate*.

## Helps

We asked for these before, and they are still open.

- **Decide whether to invest in bringing 3 and 5 SOPS in.** They work in a special access program, which nobody on the team has access to. If the investment is agreed, we'll need help getting one or more of four engineers, who already hold TS/SCI clearances, read in to it.
- **Confirm that 13 units don't need to publish.** The reasons are in the report for 13 to 19 October.

---

## Progress in detail

### What happened to last week's plans

- **Generating a joining unit's page from data.** Carried over into this week.
- **Showing six units their oldest waiting drafts first.** Carried over into this week. Last week we said the list of drafts would open whenever a reporter records a change. We now recommend leaving that out, because our engineers found it would be hard to build. The waiting drafts show at the top of the page whether the list is open or not.
- **Fixing the labels on a unit's report history.** Done, released on 29 October.
- **Simplifying the code behind reporting.** Done, released on 29 October, ahead of three of the four checks we had planned to put in first (see below).
- **The fault that can undo a reporter's fix.** Done, released on 29 October. It was the first of last week's faults.

### What we shipped

We released four changes on 29 October. For each one: the problem it solves, what we built, what users now do differently, how we'll know it worked, and why it matters to the mission. None of the four changed what readers' own products read from the published reports.

**Reporters can fix a wrong status, and every reader sees the fix**

- **Problem.** A sent report's status can't be edited, and reporters can't yet mark a report as wrong. So a reporter fixes a wrong status by recording the right one, with the same time the change happened, and sending that. In October about 600 reports in the product shared their system and time with another report, so reporters do this often. But the product sometimes kept the earlier, wrong status. Every reader kept seeing it, and the reporter had no way to fix it.
- **What we built.** The status recorded last now wins, whichever report was sent first. The product worked out every system's status again from the reports already sent, so any system that showed a wrong status now shows the right one. No sent report changed.
- **User outcome.** Reporters fix a wrong report in the product, instead of sending a follow-up email or making a call.
- **How we'll know.** Over a sample period, we count the corrections reporters make in the product, and ask readers whether they still get follow-up messages correcting a report. If they do, we ask reporters why they still send them.
- **Mission impact.** Commands get a correct picture of capability quickly, and every mistake and its fix stay on the record. It also clears the way for reporters to mark a wrong report as wrong.

**Incoming reporters read the right reason for a status in a unit's history**

- **Problem.** A unit's history of sent reports showed the reason for a status under the name of who changed it, and who changed it under the name of the reason. The history and the list of a report's versions also used different names for the same values. So at a shift change, an incoming reporter could read the wrong reason, or have to work out which name meant what. Reporters found this, and we confirmed it. The data was always right, so readers were never affected.
- **What we built.** Both views show each value under the right name, and the same name in both places. No saved or published report changed.
- **User outcome.** At a shift change, the incoming reporter reads what the unit has reported, and why, from its history, instead of asking the outgoing reporter or searching email and chat. When a command asks what the unit reported, the reporter answers from the report's versions.
- **How we'll know.** Over a sample period, we sit in on shift changes at chosen units, and ask reporters how they answered each question about what their unit reported. If they still ask a colleague or search email and chat, we ask them why.
- **Mission impact.** Each change is reported once across shifts, so commands get neither repeats nor gaps at shift changes. Questions about what a unit reported are settled from the record.

**Reporters get changes to reporting sooner, with less risk of being stopped from reporting**

- **Problem.** Recording a status change, sending a report and correcting one each chose between several paths through our code, seven in all, depending on the kind of system, how the report was sent and who sent it. A change had to be made and tested on each path. Changes came back from testing because they worked on only some paths, and once a missed path was caught only by manual testing. This year, a release that broke sending stopped one group of reporters reporting for seven days.
- **What we built.** One path for each, three in all. Nothing reporters or readers see changed, and the published reports keep exactly the values they had.
- **User outcome.** Reporters get each fix and new feature sooner after we make it, and a release doesn't stop them reporting.
- **How we'll know.** Over a sample period, we compare when each change was ready with when it reached reporters. We also look for any fault in recording, sending or correcting a report that reaches reporters, in the problems they send us and in our failure alerts.
- **Mission impact.** Changes reach reporters sooner, and through their reports the commands. The product can keep changing safely after it is handed over, so it keeps up as units join.

We had planned to put three other checks in place first: permission checked on every change, the false alarms gone from our failure alerts, and our status dashboard in the automated tests. We judged them useful but not needed before this release, because the four test users below covered the cases we were most worried about. We recommend releasing it without them, and they are still in our plans.

**Reporters get a change tried as their kind of unit before it reaches them**

- **Problem.** We could try a change in the live product only on our one test unit, whose status allies may see. It can't stand in for someone who reports for several detachments, a unit with about 200 systems, the one unit whose status allies may not see, or an allied reader. On 15 October we found two faults in the simpler code above, and only by hand.
- **What we built.** Four test users on the SECRET test copy of the product, one for each of those kinds of user, each seeing only what that user would see. Any four of our team can take them. Before release they tried the simpler code, taking the same steps before and after the change and comparing what was published. They stay for later changes.
- **User outcome.** Reporters at units like these get changes that have already been tried as their kind of unit, so a change that breaks reporting for them is caught before it reaches them.
- **How we'll know.** We check the problems reporters send us and our failure alerts for any fault in a change these test users tried. None of them should trace back to it.
- **Mission impact.** Units keep reporting through each release, including allies and the unit allies may not see, so commands don't lose a unit's status to a change.

### An old outage notice on the page where units give access

Unit administrators give their members access on a page our team runs. On 29 October we found it still shows a notice from an outage that is over. It asks administrators to send names to a contact who has left the team. So an administrator could send a request that nobody acts on, and their member couldn't report. We'll take it down from every copy of that page, on every network.

### What 4 EWS told us

On 30 October we met two officers from 4 EWS remotely, to show them how a unit reports through the product. They liked that a crew can record a change and hold it until it is ready to send. They said that one step was golden. They also raised four things.

- **Each component command asks for different report details.** The details a report must carry are set in each command's special instructions. One command asks for different details than another. The squadron's copies are a year old, so we are asking the commands for their current ones. Then we'll check whether one set of details serves them all, or whether a report must change with the command.
- **Commands deliberately slow some changes down.** Today a crew talks a change over with an analyst at the command, by phone or chat. The analyst decides whether it goes to the general now, the next day or not at all. The squadron worries that a general could read a change before anyone has weighed it, and then the crew spends its time explaining. The units already in the product haven't raised this. We'll ask the component commands how their analysts decide today, and whether their own products keep that step once they read our data.
- **Crews will keep posting on chat at first.** Until their commands read our data, crews will still post each change on chat. So reporting through the product is an extra step at first, for crews already short of time. The product already drafts a report as text a reporter can copy, so they needn't type it twice.
- **Equipment drives most changes.** A squadron can lose capability with everything working, because a part broke and it has no spare. The crews said that showing which parts are down, and where the spares are, would cut the questions they answer. A component command asked for the same in September, so this idea now ranks higher. We'll ask the crews about it at the next meeting before building anything.

The squadron's crews deploy under different component commands. So we'll also check whether one squadron can report to several commands at once, which our product doesn't yet allow for. We meet the squadron in person on 5 or 9 November.

### Also started this week

- **Keeping reports crossing to the TOP SECRET network, whatever a reporter types.** Reports reach that network over a one-way link that some characters can't cross. Once, a hidden character pasted into a report stopped reports reaching it for two months. We now filter that character out, but a new one would stop them again. We're trying a way to carry any character across. The link isn't ours, so we're first asking its owners whether it lets the change through.
- **Getting ready for a new version of the service that says who may report for which unit.** Shared services, who run it, plan a version 2.1. In the summer an earlier update changed how it records permissions, and several units couldn't report for a day or two. We meet shared services on 3 November to find out whether the new version changes them too.
- **A directory of every copy of the product's apps**, on every network, so a team taking the product over can find them all. It moves *adaptable*.

## Plans in detail

- **Next: the faults found so far**, in this order: checking permission on every change; the training and operations mode switch; the false alarms in our failure alerts; the stray line in the drafted email; marking which tab is open on a unit's page; taking down an old outage notice; then the fault in dismissing a draft. After those comes letting reporters mark a wrong report as wrong, because it relies on the dismissing fault being fixed.
- **Our status dashboard in the automated tests**, so a change that drops a report from it is stopped before release.
- **Showing 4 EWS, the first electronic warfare squadron, a demo of its page**, once a generated page works. We meet it in person on 5 or 9 November. If the page isn't ready, that meeting gathers what it needs.
- **Settling the rest of the checklist differences**, one at a time.
- **Smaller work, when there's room:** the switch that checks our failure alerts, and the automated test for allied reporters' reports.

## Helps in detail

Smaller recommendations to confirm when you have time. The reasons are under *Progress in detail*.

- **Confirm that we released the simpler code behind reporting before** checking permission on every change, removing the false alarms from our failure alerts and adding our status dashboard to the automated tests.
- **Confirm that the list of drafts need not open** whenever a reporter records a change.
