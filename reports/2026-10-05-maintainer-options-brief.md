# Who maintains the product in the long run? — Options brief

**Date:** 1 October 2026 · **Status:** DRAFT, for S9LA's leadership · **From:** Rise8 product team · **Goes with:** the leadership report for 29 September – 5 October 2026

## In short

- Someone has to keep the product matching the units and keep it working. Today that is Rise8, for everything. S9LA's leadership is exploring handing the product to another team. Nothing is decided and no date is set, but it is likely enough that much of the top of our roadmap is preparation for it.
- There are three options, and the first splits in two: Rise8 stays the maintainer, either as a full team that keeps adding units and building features, or on a small retainer while it works on other projects; another team takes over; or the commands keep their own units' entries themselves. Each gains and costs something different, and they are set out below.
- The options point to a fourth: the product is two layers, the data about units and what they report, and the product itself. The first can go to whoever knows the units. The second needs an engineer sometimes, whoever that is.
- The vision we have proposed, which S9LA's leadership has not yet agreed, holds with or without Rise8, provided "self-sustaining" means that no change to the data needs an engineer. What we would question is Rise8 staying as the gate on a list that changes a few times a year.
- We have not re-ranked our work against any option. We want to talk them through with you first.

## The question

Someone has to keep the product matching the units it serves and keep it working. Today that is Rise8, for everything: we add and remove what units report, fix what reporters tell us is wrong, and keep the parts built with code alive. S9LA's leadership is exploring handing the product to another team. It isn't decided and nobody knows when, but it is likely enough that we have been building for it, and we count anything that would need an engineer after a handoff against each piece of work.

Before we spend more on preparing for it, we should settle who should maintain the product, and whether the vision we have proposed still holds with Rise8 in the middle. We have been trying to finish this product and move on, because we believe we can do more good on other work, and we don't think an engineering team should be the people who add and remove what units report. But that is our view, and the decision is yours.

## What maintaining the product means

The work splits into two layers, and the options differ by who holds each.

**Keeping the data matching the units.** Someone adds a unit when it joins, adds or retires what a unit reports, changes the status levels a command allows when a unit moves under a new command, re-marks a unit's classification when an order releases it to allies, and sets up each reporter's permission. This is the gate the question is about. It is rare and slow today. The product owner gets such a request less than once a quarter, usually as a batch when a unit moves to a new command, and each has taken us a few days, because what a unit reports is set partly in the product's code. Whole units are joining now: the electronic warfare units Combat Forces Command is presenting to component commands each need what they report added. Every change needs someone cleared for what the unit reports. Rise8 is cleared for all of it. No other team has been named, so nobody can check whether they would be.

**Keeping the product working.** Someone fixes what reporters report, keeps the product in step with the sign-in and permissions service, keeps the data flowing to the TOP SECRET network, tests each change before it reaches reporters, and keeps the parts built with code alive. Whoever keeps the data up to date, this layer still needs someone who can write code from time to time, because the product has parts built with code that break in ways no form can fix. In summer 2026 an update to the sign-in and permissions service stopped several units reporting for a day or two, until Rise8 recreated the groups and permissions it expected. A hidden character typed into one report stopped the history of reports reaching the TOP SECRET network for two months before anyone found it.

**What maintaining doesn't include.** Readers build their own products on the data. Four other platforms and nine products already read it, each built by its reader's own team, and none asked a unit to report differently. The reading side of "publish once, read anywhere" already works with nobody in the middle. The writing side, deciding what is published for which units, is what still runs through Rise8.

## Option 1 — Rise8 stays the maintainer

Rise8 keeps both layers for as long as the product runs: it adds and removes units and what they report, fixes problems and keeps the code working. How much of our time that takes decides what this option really costs, so that comes first, and then the option splits in two.

**How much time maintaining takes.** Less than it sounds. Changes to what units report come less than once a quarter, usually as a batch, and each has taken a few days because what a unit reports is partly in code. Once what a unit reports is kept as data rather than in code, each takes hours, because the platform's own data tools edit it and no release is needed. Faults that needed an engineer this year: three. The sign-in and permissions update took a day or two to put right. A release of notifications stopped a group of reporters for 7 days, mostly because nobody knew. The hidden character took two months to notice. Problems reporters send through the product's feedback tool come now and then, not weekly. So maintaining is a few days a quarter and the occasional fault. Building is what fills an engineering team's time, not maintaining. That means the cost of Rise8 staying is not the time maintenance takes. It is what the rest of the time is for, and that gives two versions of this option.

### Option 1a — Rise8 stays as a full team, keeps adding units and keeps building features

**Why we would.** It is the safest for the product, and it is the only option that keeps engineers on the work the vision still needs: adding each unit as it joins, and building the features the roadmap still holds. We built it, we know where each problem comes from, and we are cleared for everything every unit reports. The improvements that matter most next, finding out why reports are late and fixing it, starting reports from systems' own status, and getting the reports onto the joint platform the combatant commands use, all need engineers. Nothing has to be documented or handed over, so the handoff preparation at the top of our roadmap could stop, and that time could go to making the data up to date and reaching more commands. Maintenance comes with the team at no extra cost.

**What we would gain.** Speed and quality for as long as the contract lasts, and the remaining engineering done by the team that knows the product.

**What it costs.** The product never becomes self-sustaining. Every new unit and every change waits on Rise8, so the data grows only as fast as one contractor team, and stops growing if the contract ends. It keeps S9LA with one contractor, which S9LA should not have to accept. And S9LA pays for an engineering team, so this option is worth it only while there is engineering worth funding. The question it puts to leadership is whether the roadmap's remaining engineering is worth that, not whether maintenance is. Once that engineering is done, this option turns into Option 1b.

**For the vision.** The proposed vision says the product grows without S9LA having to add each unit, and keeps working after a handoff. With Rise8 as the permanent gate, that part is not met, so it would need rewriting.

### Option 1b — Rise8 stays on a small retainer and works on other projects

Rise8 keeps the product working and makes the rare data changes, on a few days a quarter, while most of the team moves to other projects. Two things we would write for a handover are still worth writing here, because they shrink those days: a map from everything on a unit page to the part of the platform behind it, and a guide to the likely cause and fix of each kind of problem reporters send, so a fix starts from a known place rather than from memory. We would also move what units report out of code into data, so a change needs no release. We would not need a form for it: we stay familiar with the platform, and its own data tools are enough for us. A form is only for people who can't use those tools, and one safe enough for them could be very hard to build. They are not only for a handover. A team that has been away from the product for months forgets how it works and where to fix it, and on a retainer we would be that team. They are also what lets S9LA choose a different contractor later, which it should be free to do.

**Why we would.** It fits the numbers. A few days a quarter doesn't justify a team, and it doesn't need a handover either: nothing has to be documented for someone else, nobody new has to be cleared, and the engineers who know the product are still the ones who fix it. We get to move to work where we believe we can do more good, without the product losing its maintainer. It is also the fallback under every other option, because the parts built with code need an engineer under all of them.

**What we would gain.** Most of our time back, for other projects, at the lowest risk to the product.

**What it costs.** The product still depends on Rise8, so it grows only as Rise8 gets to it, and it stops growing if the retainer ends. It also keeps S9LA with one contractor. We would like to keep working with S9LA, on this product or on other work, but S9LA should not have to depend on us, and the map and the guide are what keep that choice open. Rare work is slow work: a change that comes once a quarter waits for someone to be free and to remember how, so a unit joining may wait days rather than hours. Nobody is building the rest of the vision, so the data gets no more up to date and reaches no more commands unless someone else funds that. And it needs a contract shaped for it, which S9LA would have to want.

**For the vision.** As for Option 1a, self-sustaining would need rewriting, unless the data layer goes to the commands, as in Option 3, and the retainer keeps only the product layer. That is the split the fourth way below describes.

## Option 2 — Hand the product to another maintainer

A team S9LA's leadership names takes both layers: a government team, or another contractor, which S9LA should be free to choose. If it is a government team, we expect it would be made up of Warp Core users rather than engineers, so it would change the product with the platform's low-code tools only. Another contractor could bring engineers, and would then need the parts built with code handed over too, with their tests and the record of how the product was built.

**Why we would.** It is what leadership is exploring. It keeps one accountable team, under S9LA's control, and it frees Rise8 for other work. It is the option our roadmap already assumes.

**What we would gain.** The product outlives Rise8's part in it, and S9LA pays a maintenance team rather than an engineering team.

**What it costs.** The new team would most likely need tools, documents and time to get there, and we would build all of it: a form that adds and changes units and what they report without code, if the team can't use the platform's own data tools, and which could be very hard to build safely; a map of the product; a guide to fixing each kind of problem, a list of who fixes what the team can't, their access and clearances, and a handover period in which we fix problems together until they can alone. That is much of the top of our roadmap today. The parts built with code still need an owner: the live permission check, the link to the sign-in service, the dashboards and the automated tests. Our recommendation so far is that Rise8 keeps those while the new team keeps the rest, which the product owner has not yet agreed. Nobody has named the team, so nothing can be tested with them, and until they are named we can't know whether they are cleared for what every unit reports. If it goes wrong, problems stay open and reporters go back to phone and email, and the summer outage showed that takes a day or two to notice.

**For the vision.** It meets the proposed vision as written, if the new team can really keep the product matching the units. Whether they can is only our belief until a named team adds a unit on its own.

## Option 3 — Give commands the tools to maintain their own units' entries

The command with tactical control of a unit, or the unit itself, adds its own units and what they report through a form in the product, with no code and nobody from S9LA or Rise8 in between. A small team still keeps the product working.

**Why we would.** The commands already own this. The command with tactical control sets the status levels each of its units' reportables allow and decides which units and systems it wants status from. It is cleared for them. It knows first when a unit joins or moves. Putting the gate where the knowledge is removes the wait altogether, and the data could grow to as many units as commands need, which is what "publish once" needs to become the enterprise's source of unit status. A government team under Option 2 may need the same form, so it may not be extra work, but a form safe enough for people outside the product team could be very hard to build. It can still start small: name one person at one command, give them the form for one unit joining now, and watch whether they use it.

**What we would gain.** A product with no gate. The part of the vision that says the product grows without S9LA adding each unit, met fully.

**What it costs.** It is the least proven. We don't know that commands would do it. Changes are rare, so whoever makes them does so a few times a year and may not remember how. The people we meet at commands build views, they don't maintain inputs, and the evidence we have points to thin capacity: one component command's new operations cell updates its status page by hand and says it can't keep up as its units grow, and CSpOC asked us for links into our dashboard rather than build its own view. A wrong entry has real consequences. The wrong classification could show a unit's status to someone not cleared for it, and the wrong status levels would let a reporter report a status the unit can't have. So the form would need guards, and somebody would still approve. And it covers only the first layer. Somebody still keeps the product working, so this option sits on top of Option 1 or 2, not instead of them.

**For the vision.** It is the vision taken literally, and the strongest test of it. If commands won't maintain their own entries, then "self-sustaining" has to mean a named maintainer, not the commands.

## A fourth way, which the options point to: split the two layers

The three options treat the product as one thing. It is two. The data layer can go to whoever knows the units: the commands if they will take it, a named team if they won't. The product layer needs an engineer sometimes, whether that is Rise8 on a small retainer, as in Option 1b, the platform developers who already build CSpOC's and NSDC's products, or a named owner for each part built with code. The map and the guide serve any split. The form is needed only where someone who can't use the platform's own data tools keeps the data. What changes is who we give them to.

## Is the proposed vision still sound?

First, what the vision is. It is ours, proposed, and not yet agreed by S9LA's leadership. It is close to what Col Lang asks for when he asks whether we are ready to hand the product off: a product that publishes once, reaches everyone, stays up to date and keeps growing without an engineer in the middle. It is also the vision under which Rise8 finishes and moves on to other things. So it should be read as what we want, as much as what is agreed, and it is one of the things we are asking you to confirm or change.

Is it sound? We think so, with one correction. "Publish once, read anywhere" doesn't need Rise8 in the middle, and the reading side already proves it: readers build on the data without us. What the vision assumed, without saying so, is that Rise8 leaves. If Rise8 stays, the vision is still sound as long as "self-sustaining" means that no change to the data needs an engineer and nothing waits on one team, not that Rise8 is gone. The part we would question is Rise8 staying as the gate. A few times a year someone adds what a unit reports, and that someone shouldn't be an engineer, whoever employs them.

## Our draft view, not yet a recommendation

- Move what units report out of code into data, whichever option is chosen, so a change needs no release. Build a form on top of it only if someone who can't use the platform's own data tools keeps the data, as under Option 3 or a government team under Option 2, because a form safe enough for them could be very hard to build. If Rise8 stays, the platform's tools are enough.
- Try Option 3 small before deciding on it. Give one named person at one command the form for one unit joining now, and watch whether they use it. That answers whether commands will maintain their own entries, at the cost of a few days.
- Settle who owns the parts built with code before any handoff, since no option removes the need.
- Agree the vision itself with S9LA's leadership, including whether "self-sustaining" means without Rise8, or without an engineer.

## What each option would change in our plans

We have not re-ranked our work. Once you have given us a steer, we would:

- **Under Option 1a,** move handoff preparation down, since nobody is being handed to, and move up the work that needs engineers, such as starting reports from systems' own status and reaching the joint platform. The vision's self-sustaining part would be rewritten.
- **Under Option 1b,** move what units report into data and write the map and the guide, so the retainer is as small as it can be, skip the form, and take the rest of the roadmap to leadership to decide whether anyone builds it.
- **Under Option 2,** keep the order roughly as it is. The map, the guide, the escalation list, the form and the handover period stay at the top, and we press for the team to be named so we can test with them.
- **Under Option 3,** move the form and unit onboarding up, hand them to named people at commands first, and shape the handoff work around a small team that keeps the product working rather than a full maintainer. We would add the question of whether commands will do it, answered by letting one try.

## What we need from S9LA's leadership

- Where you are leaning, and by when you expect to know.
- Whether you want Rise8 to keep running the product as a full team that keeps adding units and building features, or on a small retainer, to hand it to a team you name, to let the commands keep their own entries, or a mix of these.
- If a handoff: who the team is, so we can test with them.
- Whether you agree the proposed vision, and whether "self-sustaining" in it means without Rise8, or without an engineer.
