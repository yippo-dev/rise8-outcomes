# OPSCAP / SYSCAP Status Reporting — Leadership Report

**Period:** 6–12 October 2026 · **Status:** DRAFT · **From:** Rise8 product team

---

## Our proposed vision

This is the vision we propose, and we'd like to agree it with S9LA's leadership. A unit publishes its status once, and it reaches every command, stakeholder and system that needs it, without anyone asking the unit for another call, email or chat beyond the call its command needs within the timing standard. To get there, the data has to stay up to date, keep working and grow to more units without S9LA having to add each one, and matter enough to commands and units that they choose to use it.

## Progress

The three things that matter most to the vision this week. The detail, and everything else we did, is under *Progress in detail* below.

- **2 NWS's status is released to our allied partners.** Since Thursday 8 October at 11:00 Mountain Time, every status change 2 NWS has recorded is marked releasable to our Five Eyes partners, so their watch officers can read 2 NWS's systems and their current status in their own products, as every other reader does. 10 SOPS stays hidden from allies, as ordered.
- **Links into our OPSCAP dashboard are live.** Since Tuesday 6 October, a saved or shared link opens the dashboard at the tab and subtab it names, instead of the main page, so CSpOC's watch officers go from their own products straight to the detail they need. It changed only which tab opens: the same data, nothing written, and each reader still sees only what they're cleared for.
- **We recommend not building the resend for failed reports, or the "Published" label.** We learned that on the SECRET network, submitting a report and publishing it happen as one step: either both succeed or the submission fails, and our team is already told at once when a submission fails. The link up to the TOP SECRET network isn't ours, and it already retries on its own. So a report can't be stuck between submitted and published, and there is nothing for the product to send again or to show.
- **Every report's details already reach Maven on the SECRET network.** Maven is the joint force's instance of the platform, where the component commands build their products. Each unit's status and every report, with why a system is down and when it'll be back, arrive there about 5 seconds after they are published, with no work from our developers, and anything we add to the data will follow. So commands on the SECRET network can build on the full reports now. Next we'll check the TOP SECRET network, which some of the commands our electronic warfare units are presented to may use.

## Plans

Our three main plans for next week. The rest, and what carries over from this week, is under *Plans in detail* below.

## Helps

---

## Progress in detail

More on each point above, and everything else we did this week.

### This week's plans

- **Releasing a unit's status to our allied partners.** Done. Released on Thursday 8 October at 11:00 Mountain Time, instead of the planned Tuesday 6 October. Checks on the SECRET network afterwards confirmed that all 635 of 2 NWS's status changes are marked releasable to our Five Eyes partners. They carry that marking rather than none, because the platform can't mark data as having no release restriction. Each report keeps the marking its reporter gave it, as the order intends, so 539 of 2 NWS's earlier reports are still not releasable to allies, and allies see those status changes without the report's detail. New reports reach allies in full when the reporter marks them releasable, and we'll count how many do. Next we'll ask an allied partner to confirm they see 2 NWS's next status change.
- **Releasing links into our OPSCAP dashboard.** Done. Released on Tuesday 6 October. Next we'll ask CSpOC's watch officers how they reach the detail they need.
- **Helping CSpOC build its own view in OPS 360.** Under way.
- **Finding out why the slowest units record changes late.** Under way.
- **Making sure each report's details reach Maven, beside each unit's current status.** Done on the SECRET network, where they already arrive within about 5 seconds, with no work from our developers. We don't yet know whether they reach Maven on the TOP SECRET network, or whether the component commands our electronic warfare units are presented to read there. We'll ask those commands which network they read on, check whether the data arrives there, and connect it only if it doesn't and they need it.
- **Moving each unit's list of what it reports out of the product's code and into data.** We recommend changing the order. We'll try it first on the next unit to join: enter what it reports as data, generate its page from that, show it to the unit, and get it working for real reporting. Once that works for the next few units, we'll move the units already publishing. Their reporting isn't touched until the approach has been proven on new units. For now, we recommend only our product team changes the lists, and we'll keep a guide to each kind of change up to date, so a team that takes over the product can maintain them.
- **Sending failed reports again.** Stopped, and we recommend not building it. A report can't fail to publish without its submission failing, which our team already hears about at once, and the link to the TOP SECRET network retries on its own. For the same reason we recommend dropping last week's plan to show reporters "Publishing", then "Published": a submitted report is already published, so it would only ever say "Published". The 15-minute limit we asked you to confirm last week is no longer needed.

### Also this week

- **Where our OPSCAP dashboard fits.** We recommend keeping our OPSCAP dashboard for readers who need CFC's units' status and nothing more to make their mission decisions, on the SECRET and TOP SECRET networks where it is today. We learned that CSpOC and NSDC build their own products because they decide on more than CFC's status. As each new unit joins, its status will show on the dashboard. We recommend not installing the dashboard on Maven, where the component commands our electronic warfare units are presented to build their products. Each copy of the dashboard has to be installed, and every change made, by hand, one copy at a time, which we couldn't keep up as more are needed. Commands on Maven already get the same data there, to read in their own products. We hold this loosely, and will ask each command we meet whether it needs anything beyond CFC's status, and where it can read it. If a command needs only CFC's status but works only on Maven, we'll ask the platform owners whether one change could update every copy of the dashboard.

## Plans in detail

## Helps in detail

### For you to confirm when you have time

- **We recommend not building the resend for failed reports, or the "Publishing" and "Published" label for reporters.** This replaces last week's recommendations to build both, and the 15-minute limit you were asked to set. The reasons are under *This week's plans* above.
- **We recommend trying out lists kept as data, and pages generated from them, on new units first.** The units already publishing would move only once the approach has been proven on new units, so their reporting isn't put at risk. For now, only our product team would change the lists, with a guide to each change kept up to date for any team that takes over. The reasons are under *This week's plans* above.
- **We recommend keeping our OPSCAP dashboard for readers who need only CFC's units' status, and not installing it on Maven.** The reasons are under *Also this week* above.

---

## Open questions before sending (delete this section)

1. **This week's plans.** Each is marked "under way" or "scheduled". On 12 October, replace each with what actually happened, and move anything unfinished into Plans. Keep only as many new plans as this week's that finished, and for anything carried over a second week, recheck its epic's value, confidence and complexity, its item's stake, odds and effort, and its assumptions' severity and uncertainty.
2. **The dashboard links.** The links were released on 6 October. Check that the product team's checks after the release passed, opening each tab as an allied reader would, and that Dustin at CSpOC confirmed a link from OPS 360 or BLUESTAT opens the tab it names, before saying so in Progress.
3. **The allied release.** It went out on 8 October at 11:00 MT, and the checks on SIPR confirmed 2 NWS's status changes and reports. Before sending, record whether the four-hour watch afterwards found anything to put back, whether the test squad and 10 SOPS checked out, and what the allied partners say they now see. Record why it moved from 6 October if leadership will ask, and trim Progress to about three points.
4. **Leadership's answers to last week's asks.** Last week asked leadership to agree the vision, to set how up to date the data must be, and for a steer on who maintains the product in the long run, with the options brief. Record what they said. Carry an ask they haven't answered into Helps, and remove one they have, moving their answer into Progress. If they gave a steer on the maintainer, re-rank the roadmap and backlog against it before writing Plans.
5. **Smaller recommendations.** Last week listed seven smaller recommendations for leadership to confirm when they have time. Carry over any they haven't confirmed into *For you to confirm when you have time*, and leave out those they have. Leave out the 15-minute limit and showing reporters "Publishing" then "Published" in any case, because this week's recommendation not to build them replaces both.
6. **History labels.** Reporters see two values swapped in a unit's history: why a system is at its status shows under a label that reads like the cause of the change, and the person who changed it shows under the label for the reason. The fix keeps a recorded status change's own status apart from the status its report reported, because recording a status change reports nothing until its report is submitted. Decide whether leadership should hear about it once it ships. The published data, which commands read, was always right.
7. **Laptops.** Last week asked for one more laptop on the SECRET network. Record whether it arrived, and keep or drop the ask.
8. **New priorities.** On 6 October the product owner put reaching every operational unit presented to or retained by a command first, about 20 of roughly 40 publishing today, then keeping status up to date and accurate, then supporting decisions, and the product's ability to adapt and be handed over last, since handoff is quarters away. Rewrite *Our proposed vision* in that order, take Plans from the new top of the rankings (trying whether a joining unit's page can be generated from its data, then bringing the first new unit on with it and the next few after it, and moving the units already publishing into data only once that works, so new units join without an engineer each; alongside, getting reports to Maven on the TOP SECRET network if the component commands read there, while we still gather which units join first and what they report), and drop handoff work from Plans. Record in Progress whether this came from S9LA's leadership, and if so remove last week's ask to agree the vision.
