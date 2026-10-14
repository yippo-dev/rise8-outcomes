# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 13–19 October 2026 · **Status:** DRAFT · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. Every operational unit presented to or retained by a command publishes its status once, and every command, stakeholder and system that needs it reads the same report in its own products, without calling the unit. That status has to be up to date and accurate, matter enough to commands and units that they choose to use it, and keep working as units are added and the product is handed over.

## Progress

The things that matter most to the vision this week. The detail is under *Progress in detail* below.

- **We know which units join, and in what order.** 19 operational units publish through the product today. 15 more are to join: first MD3's four electronic warfare squadrons, 4, 5, 16 and 23 EWS, which report to their component field command; then 3 and 5 SOPS, presented to NSDC; then the cyber and ISR squadrons, once we know which command retains each. We recommend that 13 other units don't publish, because they have nothing to report, report through another unit, or may no longer exist.
- **We found a fault that can undo a reporter's fix.** Reporters often fix a wrong status by sending the right one for the same moment. About 600 reports have been sent that way. But when they do, the product can keep showing the wrong status to every reader.

## Plans

Our main plans for next week. The rest is under *Plans in detail* below.

- **Generate a joining unit's page from data.** This tests whether a new unit can join without an engineer building its page, so the 15 units can join within quarters. It moves *reach every unit*.
- **Show the first electronic warfare squadron a demo of its page.** We'll bring it to the first meeting, so the unit can settle what it reports in one meeting instead of several. It moves *reach every unit*.

- **Fix that fault, then let reporters mark a wrong report as wrong.** Fixing the fault comes first. Marking a wrong report as wrong is the only way to take out a report sent for the wrong system or the wrong time. It moves *up to date and accurate*.

## Helps

- **Tell us which command retains each cyber and ISR squadron.** Without this, we can't tell which commands need their status, or plan when they join.
- **Confirm that 13 units don't need to publish.** The reasons are under *Progress in detail* below.

---

## Progress in detail

### Which units join, and in what order

We went through every CFC operational unit and recorded, for each, which command it is presented to or retained by, whether it publishes today, and what it reports. Cobra Dane, which has its own page in the product, is now counted under 13 SWS, so the product reaches 19 units rather than the 20 we reported before.

- **First: MD3's electronic warfare squadrons.** 4, 5, 16 and 23 EWS report to their component field command, which gets their status second-hand today.
- **Next: 3 and 5 SOPS.** Both are presented to NSDC, which already reads the units that publish.
- **Then: the cyber and ISR squadrons.** 62, 64, 65, 66, 68, 69 and 645 CYS and 72, 73 and 76 ISRS. We don't yet know which command retains each, so they join last.
- **Not publishing.** We recommend these 13 units don't publish. 2 STS, 4 STS, 31 STS, 37 TIS, 3 SCS, 31 CDS, 74 ISRS and 75 ISRS have nothing to report. 21 and 23 SOPS report through 22 SOPS, which already publishes. 3, 8 and 9 CTS may no longer exist, and we're checking.

We'll still find out, for each system a unit has, whether the unit reports it to its command or only monitors it.

### A fault that can undo a reporter's fix

A reporter can't change the status in a report once it's sent, so to fix a wrong status they send another report for the same system and the same moment. The product's data holds about 600 reports that share their system and moment with another, so reporters do this often. We found that the product doesn't always show the status the reporter recorded last. A reporter marked a system fully capable, then partly capable at the same moment, and sent both. Every reader still saw fully capable. We don't yet know what rule the product follows, so finding it is the first step of the fix. We recommend that the status the reporter recorded last always wins.

There is also no way yet to mark a sent report as wrong. A report sent for the wrong system, or for a moment later than the real one, can't be fixed at all, and a wrong report stays in the record looking as valid as its fix. How often reporters fix mistakes makes this more important than we thought, so we recommend building it as soon as that fault is fixed. A report marked wrong will carry a new field in the data every reader receives. Readers' own products will need to leave those reports out, so we'll tell each reader's development team about the field before it goes live. Our own status dashboard will leave them out too.

### 2 NWS's release to allies is confirmed

We released 2 NWS's status to our Five Eyes partners on 8 October. Since then we've confirmed that the activity dashboard still shows normal activity, that 2 NWS's status changes and reports carry the right markings, and that allied operators can read them. What remains is small, and we recommend it waits behind the work above. We'll check that our test unit is marked the same way as 2 NWS, so we can reproduce any problem an ally has, and confirm that 10 SOPS is still hidden from allies, as ordered.

## Plans in detail

## Helps in detail

Smaller recommendations to confirm when you have time. The reasons are under *Progress in detail*.

- **Confirm that the status a reporter recorded last wins** when two reports are for the same system and the same moment.
- **Confirm that marking a wrong report as wrong comes as soon as that fault is fixed.**
