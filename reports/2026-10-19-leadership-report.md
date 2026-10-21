# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 13–19 October 2026 · **Status:** Ready to send · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. Every operational unit presented to or retained by a command publishes its status once, and every command, stakeholder and system that needs it reads the same report in its own products, without calling the unit. That status has to be up to date and accurate, matter enough to commands and units that they choose to use it, and keep working as units are added and the product is handed over.

## Progress

The things that matter most to the vision this week. The detail is under *Progress in detail* below.

- **We know which units join, and when.** 19 operational units publish through the product today. 16 more are to join, in three phases that all start in November. The first is four of MD3's electronic warfare squadrons, 4, 5, 16 and 76 EWS, which report directly to their component field command. A fifth, 23 EWS, joins once it is presented to its command. The second is 3 and 5 SOPS, which are presented to NSDC and work in a special access program. The third is the cyber and ISR squadrons, which are kept for internal operations rather than presented to a command. We recommend that 13 other units don't publish, because they have nothing to report, report through another unit, or may no longer exist.
- **We found a fault that can undo a reporter's fix.** Reporters often fix a wrong status by sending the right one for the same moment. About 600 reports have been sent that way. But when they do, the product can keep showing the wrong status to every reader.
- **CSpOC told us how it uses units' status, and what it still lacks.** CSpOC built its own status board from our data. Its floor reads it, and a status the unit types itself carries more detail than the phone call did. But CSpOC approves maintenance on what is coming up, as well as on current status. Our data doesn't hold upcoming maintenance, so its operators still key it in by hand. Our data also doesn't say where each site is, so CSpOC can't put a status on its map.

## Plans

Our main plans for next week. The rest is under *Plans in detail* below.

- **Generate a joining unit's page from data.** This tests whether a new unit can join without an engineer building its page, so the 16 units still to join can do so by February. It moves *reach every unit*.
- **Show six units their oldest waiting drafts first.** At these units, reports lose most of their time while drafts wait to be sent. We'll measure week by week whether their reports go in sooner. It moves *up to date and accurate*.
- **Fix the labels on a unit's report history.** Reporters told us some values show under the wrong name, such as the reason for a status under the name of who changed it. What was saved and what readers receive are correct. Only the history page is wrong. It moves *up to date and accurate*.

## Helps

- **Decide whether to invest in bringing 3 and 5 SOPS in.** They work in a special access program, which nobody on the team has access to. If the investment is agreed, we'll need help getting one or more of four engineers, who already hold TS/SCI clearances, read in to it.
- **Confirm that 13 units don't need to publish.** The reasons are under *Progress in detail* below.

---

## Progress in detail

### What happened to last week's plans

Last week's report went out without its plans listed at the top. These are the plans we were working to.

- **Asking CSpOC how it reaches the detail it needs.** Done. We met CSpOC's combat development team lead on 14 October. What we learned is under *What CSpOC needs from units' status* below.
- **Helping CSpOC build its own view.** Done. CSpOC had already built it from our data, without our help. It lacks two things only we could publish, and we'll find out whether to add them.
- **Finding out why the slowest units record changes late.** Under way. A first look at six units shows that most of the time passes while drafts wait to be sent, not before the change is recorded. More is under *Where reports lose time* below. We haven't asked reporters yet.
- **Settling which units join first, and what they report.** Done. The order is under *Which units join, and in what order* below.
- **Trying a joining unit's page generated from data.** Carried over, because we settled the order first. It is this week's first plan.
- **Bringing the first new unit on with a generated page.** Not started. It waits until a generated page works.
- **Checking that every report reaches Maven on the TOP SECRET network.** Not started. It waits until the fault that can undo a reporter's fix is fixed, because we don't want to carry the wrong status to another network.

### Which units join, and when

We went through every CFC operational unit and recorded, for each, which command it is presented to or retained by, whether it publishes today, and what it reports. Cobra Dane, which has its own page in the product, is now counted under 13 SWS, so the product reaches 19 units rather than the 20 we reported before. We estimate the 16 units still to join can all publish by the end of February 2027, with all three phases running side by side from November. That is possible because building pages is not the hard part. A unit's page now takes less than a day, because the units want their systems as tiles in their own order and the page is made from a template. Different people on the team work on each phase, and most of each phase goes on gathering requirements, training reporters and meeting with each unit.

- **MD3's electronic warfare squadrons.** 4, 5, 16 and 76 EWS report directly to their component field command, which gets their status second-hand today. We were told 23 EWS doesn't report directly to its command, so we're checking before it joins. We estimate about two months, from November.
- **3 and 5 SOPS.** Both are presented to NSDC, which already reads the units that publish. They work in a special access program, so they can join only if leadership agrees to the investment and the team gets access to it. We'll discuss it with Lt Col Glandon. They would report on the TOP SECRET network, where our data already arrives but the rest of the product doesn't run yet. We estimate about four months, from November, if the investment is agreed and the read-ins come through in time.
- **The cyber and ISR squadrons.** 62, 64, 65, 68, 69 and 645 CYS, 66 COS and 72, 73 and 76 ISRS. They are kept for internal operations rather than presented to a command for its decisions, so they are lowest in priority. CFC retains them. We estimate about two months, from November.
- **Not publishing.** We recommend these 13 units don't publish. 2 STS, 4 STS, 31 STS, 37 TIS, 3 SCS, 31 CDS, 74 ISRS and 75 ISRS have nothing to report. 21 and 23 SOPS report through 22 SOPS, which already publishes. 3, 8 and 9 CTS may no longer exist, and we're checking.

We'll still find out, for each system a unit has, whether the unit reports it to its command or only monitors it.

### A fault that can undo a reporter's fix

A reporter can't change the status in a report once it's sent, so to fix a wrong status they send another report for the same system and the same moment. The product's data holds about 600 reports that share their system and moment with another, so reporters do this often. We found that the product doesn't always show the status the reporter recorded last. A reporter marked a system fully capable, then partly capable at the same moment, and sent both. Every reader still saw fully capable. We don't yet know what rule the product follows, so finding it is the first step of the fix. We recommend that the status the reporter recorded last always wins.

There is also no way yet to mark a sent report as wrong. A report sent for the wrong system, or for a moment later than the real one, can't be fixed at all, and a wrong report stays in the record looking as valid as its fix. How often reporters fix mistakes makes this more important than we thought, so we recommend building it straight after that fault is fixed. A report marked wrong will carry a new field in the data every reader receives. Readers' own products will need to leave those reports out, so we'll tell each reader's development team about the field before it goes live. Our own status dashboard will leave them out too.

### What CSpOC needs from units' status

On 14 October we met CSpOC's combat development team lead, who builds CSpOC's own tools and has served as a watch chief on its floor.

- **Our data is in use.** His team built CSpOC's status board from our data, with the platform's AI tools. The floor reads it, and nobody has said it is late. A status the unit types itself carries more detail than the phone call did, because nobody summarises it on the way.
- **What CSpOC decides on.** CSpOC approves and deconflicts units' maintenance, and decides whether to call a site back from maintenance when another goes down unplanned. It decides on three things: each site's current status, the maintenance coming up and its own special instructions, which say which sites may be down at the same time. It still hears of each change by phone, often more than once. When its sources disagree, it calls the site to learn which is true.
- **Missing: the maintenance coming up.** Our data holds only the current status. CSpOC keeps the maintenance schedule in another tool, and its operators key it in by hand from the units' calls. Another command asked for maintenance windows in September. Before we build anything, we'll find out where units' schedules come from and whether they would record them once with us, because readers will build on anything we publish.
- **Missing: where each site is.** CSpOC thinks in sites, and our data is arranged by unit. So its developer matches them by hand and can't put a status on a map. Before we add sites, we'll ask whether the platform already holds shared records of them that our data could point to.
- **What we recommend leaving to others.** CSpOC still keys units' status into five or six other systems, some owned by other commands. Connecting those is for their owners to agree, so we recommend we don't take it on yet. Checking units' status against the special instructions is a decision tool CSpOC can build on our data, as it built its board. We recommend CSpOC builds it, and we learn its instructions so our data serves it. CSpOC offered to walk us through them on the secret network.

### 2 NWS's release to allies is confirmed

We released 2 NWS's status to our Five Eyes partners on 8 October. Since then we've confirmed that the activity dashboard still shows normal activity, that 2 NWS's status changes and reports carry the right markings, and that allied operators can read them. What remains is small, and we recommend it waits behind the work above. We'll check that our test unit is marked the same way as 2 NWS, so we can reproduce any problem an ally has, and confirm that 10 SOPS is still hidden from allies, as ordered.

### Three more faults found, and one stopped before it reached anyone

- **The product doesn't check permission when a change is made.** On 21 October we found that the product checks whether someone may change a unit's data only to decide whether to show them the buttons and forms for changing it. It doesn't check again when the change is sent. So someone shown those buttons and forms could change a unit they have no permission for, and every reader would take it as that unit's report. Someone whose permission is removed while they have a report open can also still send it. We're adding the check to every change, so a change is refused unless the person may make it.
- **A reporter can get stuck in training or operations mode.** On 15 October we found that changing mode opens a window the reporter can't close, so they stay in the mode they were in. A reporter stuck in training mode can't report for real, and one stuck in operations mode can't train.
- **Our alerts for failed reports include false alarms.** When a reporter sends several status changes in one go with a time that hasn't happened yet, the product rightly refuses it, but it also tells our team that a report failed. These false alarms make a real failure harder to spot.
- **A change in progress would have dropped corrected reports from our status dashboard.** While simplifying the code behind reporting, we checked the dashboard by hand on the unclassified copy of the product and found that a corrected report fell off its list. Nothing was released. We're adding the dashboard to our automated tests so a change like this is stopped before it reaches readers.

### Where reports lose time

We looked at how long reports take to reach the commands at six units: 11 SWS, the two 5 SWS detachments, 4 SOPS, 18 SDS and 15 SPSS Det 1. At all six, most of the time passes after the status is recorded and before the report is sent, while the draft waits on the unit's page. New drafts are listed first, so an old one sinks out of sight. We're now building a view that shows these six units their oldest waiting drafts at the top of the page. A draft counts as waiting once it has gone unsent for 30 minutes, as our product owner set. The list of drafts also opens whenever a reporter records a change, so the new draft is in sight. We'll measure week by week whether their reports go in sooner, before we show it to every unit. Two of the six already report quickly, so we'll also see whether it helps a unit that is already quick.

## Plans in detail

- **Simplify the code behind reporting.** Each way of sending a report takes its own path through the code today, so every change must be made and tested several times, and can break a path nobody checked. One path through each step makes changes quicker and safer. Readers will see no difference. Before it goes live, four of our team will try it on the SECRET test copy of the product, which holds every real unit's page. Each will act as a different kind of user: a commander over several detachments, a unit with about 200 systems, the one unit not released to allies, and an allied reporter and reader. It moves *adaptable*.
- **Next, once a generated page works: show the first electronic warfare squadron a demo of its page.** We'll ask each squadron for its job aids and reporting requirements before we meet, so we can bring a working page to the first meeting and the unit can settle what it reports in one meeting instead of several. If a squadron can't send them in advance, the first meeting becomes a working session where we build its page together.
- **Then the faults found this period**, in this order: the fault that can undo a reporter's fix, then letting reporters mark a wrong report as wrong; checking permission on every change; the training and operations mode switch; and the false alarms in our failure alerts.
- **After that, as units join:** each unit reports its real status through the product after its demo, and its status shows on our dashboard. Separately, we'll check that every report reaches Maven on the TOP SECRET network beside each unit's status.

## Helps in detail

Smaller recommendations to confirm when you have time. The reasons are under *Progress in detail*.

- **Confirm that the status a reporter recorded last wins** when two reports are for the same system and the same moment.
- **Confirm that marking a wrong report as wrong comes as soon as that fault is fixed.**
- **Confirm that we don't connect the other systems CSpOC keys status into**, such as those other commands own, until their owners agree to it.
- **Confirm that CSpOC, not us, builds checks of units' status against its special instructions**, on our data.
- **Confirm that the rest of the 2 NWS release work waits behind the work above**: checking our test unit is marked the same way, and that 10 SOPS stays hidden from allies.
