# CLAUDE.md — OPSCAP / SYSCAP status reporting (Rise8)

Rise8 is building a product in which Combat Forces Command (CFC) units publish
their OPSCAP and SYSCAP status once. Commands such as the Combined Space
Operations Center (CSpOC) and the National Space Defense Center (NSDC), and
other stakeholders such as HQ, read the published dataset in their own
products. The epics in spec.md come first. Code follows them.

## Where things go

| file | holds |
|---|---|
| [spec.md](spec.md) | the vision, users, glossary, and the delivered epics: the product as it is, plus any change a delivery item is building. Read it first |
| [backlog.md](backlog.md) | the product team's working document, in three parts (see *Backlog layout*): • *Items*, the open slices we build, in one list, in priority order: the delivery stories and probes that build roadmap epics or change delivered ones, and upkeep that changes how the product is built but not what it does<br>• *Roadmap epics*, the epics not yet delivered, including those being delivered, in the same format as spec.md's, ranked by score with the reasons for each number. Untested until their delivery starts<br>• *Open assumptions*, the open assumptions and risks that items or epics' validation cases test, scored by priority |
| [discovery.md](discovery.md) | the open discovery items in one list, in priority order: the questions that settle whether an epic's problem is real, whether it can be built and what it must do (see *Discovery items*). Kept apart so backlog.md shows only what we build |
| [test-cases.csv](test-cases.csv) | the test cases of every epic, delivered or on the roadmap, one row each, with the priority, journey and check a tester uses to plan a release's manual tests, ready to upload to a test management tool. Each epic's *Test cases* part points here |
| archive/ | what is finished, so the working files don't keep growing: [done-items.md](archive/done-items.md) for done and withdrawn items, [closed-assumptions.md](archive/closed-assumptions.md) for closed assumptions, archive/reports/ for older leadership reports |
| reports/ | leadership reports, one HTML page per reporting period, and any brief that goes with one (see *Leadership reports*) |
| cfc-unit-reach-map.tsv | part of the spec: every CFC unit the product must reach, or has ruled out, one row per entity (a system or anything else the unit may report) once they are known: its delta, the command it is presented to or retained by, whether it publishes today, and each entity's group, whether it is a reportable or only monitored, its classification, dissemination control and status levels, so units can be grouped into onboarding phases. Units already in the product are phase 0. Its second row explains each column. Kept up to date as we deliver, like spec.md. A classified entity name or status level is never entered here, only a placeholder |
| README.md | how a person sets up and runs the repo, once there is code |
| scripts/ | tools for working on the documents, such as simplify_docs.py, which rewrites changed paragraphs in plainer language and records what it has done in .simplify-state.json |
| CLAUDE.md | how we write epics, items, code and tests (this file) |

An epic lives in exactly one of spec.md or backlog.md's *Roadmap epics*. It
moves to spec.md when it is delivered. Its test cases live in test-cases.csv
wherever the epic is, so they stay put when it moves. There is no separate stakeholder
roadmap: spec.md, test-cases.csv, backlog.md and discovery.md are the only working documents, and
government stakeholders read what comes next in the leadership reports. An
unconfirmed belief goes in
backlog.md's *Open assumptions* only when an item or a validation case tests it, never
in an epic.

Say each thing once, in the file that owns it. The one copy is a delivery
item's test cases, which it takes from test-cases.csv so an engineer needs nothing
else. Define a term in the spec.md
glossary and nowhere else. Never copy a number that the code or its fixtures
decide into spec.md or the README. A test works it out instead.

## Epic format

Every epic has these parts, in this order, under its own `## Epic N — <title>`
heading, with case IDs such as `7.3`. Epic numbers are never reused, in any
file:

1. **As a / I want / so that**, in one sentence.
2. **Problem.** The specific pain point, frustration or friction the user has.
   What stops them reaching their goal?
3. **Output.** The tangible thing the team builds and ships, such as a feature or
   a screen. What did we actually create?
4. **User outcome.** The change in the *user's* behaviour or capability after
   they use the output. How did their workflow improve? The user is the person
   who reports or receives status. They are never a developer, and never the
   customer (the program office or leadership who funds the work).
5. **Impact.** The mission or business result that follows from the user
   outcome. How does it help CFC, CSpOC, NSDC or Rise8 succeed?
6. **Validation signal.** How we will measure that we are on the right track,
   as a list of validation cases with IDs such as `7.V1`, followed by one
   line naming the discovery items that test it. Each case is a bold line
   with its ID and signal (`**7.V1 · Outcome reached**`), then a bullet each
   for **Given**, **When**, **Then** and **If not**.
   An epic we cannot measure is an epic we cannot validate, so we never ship
   one without these.
   - Between its validation cases and its items, an epic covers *Problem is
     real* and *Outcome reached*, and each open assumption it
     names or that names it, with the assumption's ID as the signal (for
     example `A14`). Until its delivery starts, a roadmap epic needs only
     its *Outcome reached* case and its one discovery item, if it has one
     (see *Deliver to learn*). Its other signals are covered when its
     delivery starts, mostly by the slices themselves.
   - A case that can be measured without the running product is a discovery
     item, not a validation case. That is usually *Problem is real*, and
     an assumption that the product owner, the platform owners or users can
     answer. The epic keeps *Outcome reached* and the assumption cases that
     need the running product or the handover.
   - Whether the output works is the test cases' job, never a validation
     case's. A validation case asks whether the output changed what users
     do.
   - *Given* is the data source or the baseline, and whose it is. *When* is
     how and when we measure: a count from the product's data, a check across
     the datasets, a question to named users or owners, or shadowing. *Then* is
     the observable result that confirms the signal, or the assumption.
     *If not* is what we do when it doesn't: delete or rewrite the epic,
     rescore it, close the assumption, or add an epic to the roadmap.
   - Every measure must exist by the time we need it. When it comes from the
     product's own data, the epic's Output records that data and a test case
     asserts it. Otherwise *Given* names who supplies it, such as reporters,
     watch officers, the product owner or the platform owners.
   - An *Outcome reached* case compares with the baseline its *Problem is
     real* item took ("The baseline from Item 62").
   - A baseline measures reporting before the product, so once users work
     with the product it can only come from records made before then. A
     delivered epic has no *Problem is real* item, because it is built and
     the answer changes nothing we build, unless its baseline is the evidence
     leadership needs that the product changed reporting. Its *Outcome
     reached* case measures what users do directly, without a baseline, and
     its *If not* acts on what they do or asks the product owner whether the
     epic should stay.
   - Don't invent targets. A case compares with its baseline, or names the
     target ("the target the product team sets", "the sample period"). The
     product team decides targets, times and sample periods, and recommends
     them to the product owner.
7. **Test cases.** One line that points to the epic's cases
   (`In test-cases.csv, under Epic 6.`). The cases are rows of
   test-cases.csv, which a tester can upload to a test management tool.
   Each row is one case, sorted by Order, then the cases with no order
   in ID order, with these columns:
   - **Order**, the path a tester follows to finish a release's manual
     tests: sort by it and start at row 1. Within each priority the tester
     walks the flow first, then runs each check as one sweep, and a case
     that follows another runs straight after it. A case whose
     epic is not started has none. Run `python scripts/order_test_cases.py`
     whenever a case, its priority, journey, check, Follows or epic
     status changes.
     It renumbers the column and sorts the rows by it.
   - **ID**, such as `6.5`, kept for life and never reused.
   - **Title**, a few plain words that say what the case checks. No other
     case has the same title. A case keeps its ID and title wherever it is
     copied, and another epic quotes it by its title.
   - **Epic**, **Epic title** and **Epic status**: *Delivered* in spec.md,
     *In delivery* when the roadmap epic has delivery items, or *Not
     started*. Change the status when the epic's delivery starts or it moves
     to spec.md.
   - **State**: Success, Failure, Empty, In progress or Reverted. Cover at
     least one **Success**, **Failure**, **Empty** and **In progress** case.
     When the epic has a state the user can undo, such as a draft that is
     dismissed, a subscription that is removed or a status that returns to
     FMC, also cover a **Reverted** case: *Then* shows what is left once it
     is undone.
   - **Priority**, for planning a release's manual tests, and empty while
     the epic is *Not started*. **P0** blocks a release: a failure could
     stop a reporter recording, drafting or submitting a status change,
     which every later case needs, show a reportable to someone not cleared for it, let someone change a
     unit they have no permission for, publish a wrong status or a field
     subscribers build on, or mix training data with real reports. **P1**
     is the core of recording, drafting, submitting, correcting and
     invalidating. Both run every release. **P2** is a supporting feature
     or a product-team tool, and **P3** a screen's empty, loading or label
     state. Each runs when its area changed.
   - **Journey**, the part of the reporter's or the team's work it belongs
     to, numbered in the order a tester walks them: 01 Record, 02 Draft
     and dismiss, 03 Submit, 04 Correct, 05 Invalidate, 06 Read back, 07
     Subscribers, 08 Access, 09 OPSCAP dashboard, 10 Reportables admin, 11
     Training mode, 12 Report a problem or 13 Product team.
   - **Check**, the name of the rule when several cases, often in
     different epics, test the same rule on different screens or entry
     paths, such as *Hidden above the user's clearance*. A tester runs them
     as one check across each of them. Empty when the case stands alone.
     Never fold several runs into one case with "one case each": each
     entry path, app, installation or network gets its own case and ID,
     and the cases share a check where they test the same rule.
   - **Follows**, the ID of the case this one runs straight after. It
     starts from the data that case left, so its *Given* states what it
     left, and never asks the tester to set a status a
     reportable already has. A chain can go there and back (A to B to A),
     such as a status that returns to FMC after the case that reported
     NMC. *Given*, *When* and *Then* never name the case it follows,
     because this column holds the chain. Both must run in the same releases: P0 and P1 together, or the
     same P2 or P3. Empty for a case whose *Given* the tester sets up.
     A chain ends with its reportables back where it started and no
     drafts waiting, and a report step uses a time of incident a few
     minutes ago rather than a fixed time, so the next run starts clean.
   - **Automated**, *End-to-end* when Epic 34's end-to-end tests run the
     case, so a passing run spares it a manual test.
   - **Precondition**, what every case of the epic assumes, when the epic
     sets one. Then **Given** (the inputs), **When** (what the user does)
     and **Then** (the observable output). Italics become plain quotes.

**Group delivered epics by theme.** spec.md groups its epics under
`# <theme>` headings, each with a one-line intro. Within a theme, epics follow
the order the user meets them, so their numbers are not in sequence.
backlog.md's *Roadmap epics* and *Items*, and discovery.md, have no groups:
after its priority list, each holds its epics or items in one list, in the
list's order, separated by `---` rules. Reorder them whenever the list is re-sorted.

**One epic, one outcome.** An epic has one user, one problem and one user
outcome. If its output solves a second problem, or its user outcome has a
second change in behaviour, or it serves a second kind of user, split it into
its own epic. Give the new epic the next unused number, put it at the end of
its theme in spec.md or at its place in the epic priority list, and link
the two with "see Epic N".

## Backlog layout

backlog.md is one document, so the team works through it from top to bottom
and Palantir Foundry's outline jumps to any heading in it. It has three parts,
each under its own `#` heading, in this order and separated by `---` rules:

1. `# Items`, which opens with `## Item priority` and then holds every open
   item (see *Backlog item format* and *Backlog priority format*).
2. `# Roadmap epics`, which opens with `## Epic priority` and then holds
   every roadmap epic (see *Epic format* and *Roadmap priority format*).
3. `# Open assumptions`, which holds one `## <theme>` per theme (see
   *Assumptions format*).

Its opening says what each part holds, that discovery items are in
discovery.md, and that an ID is found by searching for it or from the
outline. Each part opens with what it holds and what its numbers mean.

discovery.md is laid out the same way as *Items*, under one `# Discovery`
heading: its opening, then `## Discovery priority`, then every open
discovery item. Its opening says what it holds, the guides in *Deliver to
learn*, and what each kind and gate means.

## Backlog item format

Items are two kinds of work, kept in two files so the backlog shows only what
we build: **delivery**, in backlog.md's *Items*, which builds a roadmap epic
in slices or changes a delivered one, and **discovery**, in discovery.md,
which settles what we don't know about an epic. The team works both lists
side by side. Discovery doesn't have to finish before delivery starts. Each
question's gate says whether it must (see *Deliver to learn*), and often
delivery is the discovery. Item numbers are shared by both files and never
reused.

**One list per file, in priority order.** After its priority list, *Items*
holds every open delivery item, probe and upkeep item, and discovery.md every
open discovery item, in the list's order, each under its own `## Item N`
heading and separated by `---` rules, so each reads from top to bottom. There are no epic headings: each item names its epic
in its first line. Reorder the items whenever the priority list is re-sorted.

**Discovery items stay short, delivery items are built out.** A discovery item
is a question, and its five parts are enough. A delivery item is the story an
engineer picks up, so it holds everything they need without opening the epic,
which stays high level.

### Discovery items

A discovery item is one piece of work that settles something about one epic,
or about several that share the same question. Every one proves something
about that epic's value to the unit reporter or the watch officer. Each has
these parts, in this order, under its own `## Item N — <question>` heading:

1. A line with **Epic** (the epic's number and title), **Kind**, **For** (unit
   reporter or watch officer), **Tests** (*Problem is real*, or the
   assumption's ID), **Gate** and **Blocked by** (the items whose answer or
   output it needs before it can start, or "nothing"), separated by `·`.
2. **We believe.** The problem or the assumption, as a statement of what we
   currently take as true.
3. **To find out.** Who we ask, count or watch, from what source, and when,
   such as "before Epic 7 is delivered", "alongside Epic 7's delivery" or
   "once Epic 1 is live".
4. **We'll know.** The observable result that confirms it, and what that
   closes. A *Problem is real* item names the validation case its result is the
   baseline for.
5. **If not.** What we do to the epic: delete it, rewrite it, rescore it, or
   ask the product owner whether it is still needed.

Kinds:

- **Value.** Whether the epic's problem is real, measured against today's
  reporting.
- **Feasibility.** Whether the epic can be built and kept working, asked of the
  platform owners, the owners of the shared identity service or the product
  team.
- **Requirement.** What the epic must do, asked of the product owner or read
  from the governing reporting instruction.

### Delivery items

A delivery item is one slice of work that we build, small enough to ship and
verify on its own: part of a roadmap epic whose delivery has started, or a
change to a delivered epic in spec.md. Each has these parts, in this order, under its own
`## Item N — <what the user can now do>` heading:

1. A line with **Epic**, **Kind**, **For**, **Covers** (the epic's test cases,
   new or changed, that it makes pass) and **Blocked by** (the items that must be done before it
   starts, or "nothing"), separated by `·`.
2. **As a / I want / so that**, in one sentence, for this slice.
3. **Context.** What exists in the product today, what this slice changes,
   and which other items build the rest of the epic.
4. **We ship.** A bullet per behaviour the engineer builds: what is
   recorded, shown, refused or notified, where, and for whom, including the
   epic's rules on permission and classification that apply, and the
   constraint to build with Warp Core's low-code tools. Take every behaviour
   from the epic or the glossary. A behaviour neither asks for is an
   assumption, not a bullet.
5. **Out of scope.** What a reader might expect here but a later item, or
   nothing, builds, each with the item that does.
6. **Test cases.** The covered cases, copied word for word from
   test-cases.csv, each a bold line with its ID, state and title
   (`**6.5 · Failure · Refused while the identity service is
   unreachable**`), then a bullet each for **Given**, **When** and
   **Then**. The CSV owns them: change a case there first, then copy it.
7. **Done when.** The automated tests that cite each case, what to check in
   the running product, and any glossary or epic sentence the slice makes
   false.

Kinds:

- **Delivery.** A slice we build because the epic is being delivered, or a
  change to a delivered epic.
- **Probe.** A slice that is also the discovery: we ship it because building it
  answers a question more cheaply or safely than discovery could. Its first
  line adds **Tests**, and after *Test cases* it has *We believe*, *To find out*,
  *We'll know* and *If not*, as a discovery item does, before *Done when*. *To find out* names what
  the running product records, and one of the epic's test cases asserts it.
- **Upkeep.** A slice that changes how the product is built but not what it
  does, such as making its code simpler to change. It needs no change to
  the spec, but it is tracked here so the work is ranked with the rest. Its
  **Epic** names the delivered epics whose parts it changes, and **Covers**
  says it adds no case and that their test cases still pass, unchanged. Its
  *Test cases* has no cases of its own, and its *We ship* never adds or
  removes a behaviour: one it finds it needs goes into its epic first, with
  a delivery item.

Every test case of a roadmap epic in delivery is covered by exactly one
delivery item or probe. Add a roadmap epic's delivery items when its
delivery starts. When the spec changes what a delivered epic does, add a
delivery item that covers the new or changed cases in the same commit, so every
gap between the spec and the product has a slice that closes it.

### Deliver to learn

In our world it is often faster to deliver a slice and find out than to ask.
So delivery is the default, and discovery is only for what a slice can't
answer safely. Two guides keep the balance:

- **One question before delivery.** A roadmap epic whose delivery hasn't
  started has at most one discovery item: the question that could delete it
  or stop it being built. If starting an epic needs more questions answered
  than that, its first slice is too big. Find a thinner slice that none of
  the answers can change, and deliver it while the rest are asked, or
  answered by what it ships. Write the epic's other discovery items only
  when its delivery starts, and only for what its slices can't answer.
- **No more discovery than delivery.** Open discovery items should not
  outnumber open delivery items and probes. It is a guide, not a hard rule,
  but when discovery pulls ahead, turn questions into probes, move those that
  need the running product into validation cases, and withdraw those whose
  answer would change nothing we are about to build.

Decide, for each discovery item, what waits for it, and record that as its
**Gate**:

- **Before delivery.** The delivery items its answer could change list it
  under *Blocked by*, though it sits in discovery.md. Use it only when building on a wrong guess would be
  unsafe or costly to undo: it could expose a reportable to someone not
  cleared for it, let someone change a unit they have no permission for, or
  change a field that subscribers already build on, or the answer could
  delete an epic whose thinnest slice costs more than asking.
- **Before launch.** Delivery goes ahead alongside it, and the epic doesn't
  launch until it is done. Use it for baselines, which must be taken from
  today's reporting before the product changes it, for answers we could
  absorb with a small change if they surprise us, and for a question one
  person can answer within days: build the slice on the likeliest answer
  while it is asked, and change the slice if the answer surprises us.
- **Anytime.** Nothing waits for it, because its epic is already delivered,
  or its answer changes another epic, such as adding one to the roadmap. If
  the answer changes a delivered epic, add a delivery item for the change.

Replace a discovery item with a probe when the smallest slice that answers the
question costs less than the discovery, can be undone safely, and shows the
answer in the product's data or in users' hands. The probe takes over the
question, and the discovery item moves to archive/done-items.md as replaced
by it.

When the epic's smallest slice is built
with Warp Core's low-code tools, can be undone safely, and shows the answer in
the product's data or in users' hands, start its delivery with a probe instead
of waiting for discovery. A slice that adds a field to the published dataset
can't be undone safely, because subscribers may build on it.

Keep more ready delivery items than the team can build at once. Whenever
there are fewer, start a probe on the highest-scoring roadmap epic that allows
one, or start delivering the next epic whose *Before delivery* items are done,
so that engineers learn by building rather than wait. Engineers build and test
on the copy of the product on NIPR before promoting a slice to Warp Core
Secret, so access to SIPR doesn't limit how much is ready.

### When an item is done

When a discovery item is done, record its result where it belongs: close its
assumption, rescore its epic, and keep a baseline where its validation case
names. When a delivery item or probe is done, its covered test cases pass and
it has been verified in the running product. A probe then records its result
as a discovery item does. Remove a done item from the *Blocked by* of every
item that lists it. Then delete its section and priority entry from
backlog.md or discovery.md, and add a row at the top of the `## Done` table in
archive/done-items.md, with the columns `Item | Date done | Result`, most
recent first. An item withdrawn because it can no longer be done, or its epic
was deleted, moves there too, and its result says why.

## Preview formatting

The user copies one epic or item at a time from VS Code's markdown preview
into other tools, such as a Jira Cloud text field. Keep to the markdown that
survives the copy:

- `#`, `##` and `###` headings, `**bold**`, `*italic*`, `` `code` ``, bullet and
  numbered lists, `---` rules, simple pipe tables, and fenced code blocks
  for a script someone must copy exactly, such as one run on a SIPR machine.
- Don't use HTML other than `<br>` in a table cell, checkboxes (`- [ ]`),
  nested lists, footnotes, or pipes inside table cells.
- Leave a blank line before every `---` rule. A line of text directly above
  one turns into a heading, so the whole paragraph shows large and bold.
- Keep every table row on one line. A line break ends the row, so the table
  breaks in the markdown preview. To list several points in one cell, start
  each with `•` and put `<br>` before every point but the first, so each
  shows on its own line in the preview.
- spec.md, backlog.md and discovery.md have no tables and no links, because
  the user copies them into Palantir Foundry, and neither survives that
  copy. A link copied from the preview still points at a file in the repo,
  and Foundry's own anchor links can only be made inside Foundry. So a
  reader finds an epic, item or assumption by searching for its ID, or
  from the outline Foundry builds from the headings. Point at another epic, item or assumption there by its ID and name
  in italics. A list of fields takes the place of a table row: a bold line
  that names the row, then a bullet per field, or one bullet per row with
  its fields separated by `·` when they are short. A cell's several points
  become one sentence, separated by semicolons, because nested lists don't
  survive the copy either. Roadmap epics use the same lists as spec.md's,
  so an epic moves to spec.md unchanged.
- Each epic or item must read on its own, starting from its `##` heading. It
  may point at another one ("see Epic 7, *Hold a status change until it's
  confirmed*") but never depends on text outside it.

## Leadership reports

Each reporting period gets one HTML page in reports/, named for its last
day (`reports/2026-12-01-leadership-report.html`), headed with the period's
first and last dates. Nobody tracks whether a report was sent: a report
has no status, and stays in reports/. A brief that goes with a report,
such as one setting out the options for a decision leadership must make,
is its own HTML page in reports/, named for the same day and written by the
report's rules. Leadership never sees this repo, so a report names no epic,
item, assumption or case ID, and never mentions spec.md, the roadmap, the
backlog or any other document. It says what happened in plain words. Its
"we" is S9LA, whose team includes the people writing the report, so it
never says we met, worked with or were told something by S9LA. When it
means S9LA's leadership, it says so. Every decision the team makes,
including a decision not to build something, is a recommendation to
S9LA's leadership until they confirm it, so the report verifies up: it
says "we recommend", never "we won't" or "we decided". It
opens with spec.md's *Vision* in two or three plain sentences, so each part
can be read against it, then has three parts:

- **Progress.** What we finished during the period, including a
  recommendation not to build something, and why.
- **Plans.** What we will do next period, and which part of the vision
  each moves. Take it from the top of the priority rankings, and leave out
  work whose answer we already know. Keep work in progress low: commit to
  a few things, and add a new one only when a plan or help already
  listed is done. A plan that carries over is normal, but one that keeps
  carrying over gets rescored, since a long pull may mean our numbers were
  wrong: its epic's Value, Confidence and Complexity, its item's Stake,
  Odds and Effort, and the Severity and Uncertainty of the assumptions it
  tests.
- **Helps.** What we need from others to move forward, each written as
  the ask: a decision only S9LA's leadership can make, such as agreeing
  the vision or setting how up to date the data must be, or help with
  access, accounts or answers from the platform owners. Every decision the
  report leaves to leadership anywhere else, such as a choice between
  options or a recommendation, including one not to build something, is
  listed here too for them to confirm, so none is missed. Its reasons
  stay in Progress, and any risk it leaves is an assumption. Work we
  haven't started, or a risk we are only measuring, is not a help. If we need nothing, say so.

Write the report for a reader with a few minutes. The three parts come
first and hold only what matters most to the vision: about three points
of progress, two or three plans and two or three asks, each a short
bullet. Everything else follows under *Progress in detail*, *Plans in
detail* and *Helps in detail*, which expand on the points above them and
hold the rest. Helps in detail lists the smaller recommendations for
leadership to confirm when they have time, so every decision is still
listed but only the few that matter most ask for their time now.

Keep the latest report in reports/ up to date as we go. A commit that
finishes, starts, stops or finds something the report would say updates
the report in the same commit, so it is ready to send at any time.
*Progress in detail* opens with what happened to each of the previous
report's plans: done, under way, carried over or stopped, and why. Never
leave a part empty. If we need nothing, *Helps* says so.

## Writing rules

- **Keep the house rules here.** A document's opening says what it is, who
  it is for, where the rest lives and how to read it, such as what its
  numbers mean and why its epics are not in number order. Everything else
  about how it is written, such as what each part must hold, when it
  changes and in which commit, lives in this file and nowhere else.
- **Keep it unclassified.** Name real units where an epic, item, roadmap or
  report is about them ("2 NWS", "10 SOPS", "MD3's units"), because a generic
  name makes it read oddly. Test cases, code and fixtures use generic unit
  and system names ("Unit A", "System 1"), because they describe what holds
  for any unit. The exception is a manual test case, which names a real
  unit already in the product and its reportables from
  cfc-unit-reach-map.tsv, so a tester walks it on a real unit page. It
  names the unit its feature is for, such as 10 SOPS for its report
  classification default, or 4 SOPS when any unit will do. It keeps
  generic names where no real unit's data fits the case, or where it adds
  or retires a unit or reportable, or changes a reportable's
  classification or a unit's job aid. Never write a real system name that
  isn't in cfc-unit-reach-map.tsv, or any locations, frequencies,
  vulnerabilities or real status data.
- **Keep classified values out of the repo.** The real status levels, their
  criteria, and the names of some reportables are classified, so they are
  entered only in production. The reporter applies the criteria, and a
  unit's job aid rules, which the product keeps for some units, are entered
  only in production too. Which command has tactical control of each unit
  is unclassified. Only the activity dashboard needs it, to roll unit
  activity up to commands, and publishing doesn't, because subscribers read
  the published dataset. Tests and fixtures use placeholder values, such as
  FMC, PMC, NMC and Standby for status levels, System 1 for reportables, and
  Command 1 and Command 2 for commands.
- **Write for a person with a few minutes.** Every document is written as a
  person would explain it to a colleague: short sentences, one idea each,
  "because" and "so" rather than chains of nouns, and the evidence named
  (who told us, when, what the data showed). Use a technical term when it
  says the thing more exactly than plain words would, such as NOFORN, Maven
  or low-code, and explain it in passing the first time a reader who isn't
  on the team meets it. The leadership reports are read by government
  stakeholders, so they name no item, assumption or case ID, and say what
  each assumption is in words instead.
- **Serve the vision.** spec.md's *Vision* says what the product is for, in
  three parts. Every epic moves at least one of them, or says in its
  *Value* entry that it moves none directly and scores low for it. Only the
  product owner and leadership change the vision.
- **Write epics only for work we do.** Subscribers' own development teams
  build their dashboards and products on the published dataset. A problem they
  solve with their own tools gets no epic here, even when the problem is real.
  Say so once, under **What subscribers build** in spec.md.
- **Don't invent numbers.** Time limits and targets come from the governing
  reporting instruction or from the product owner. Until one is known, name it
  (for example "the timing standard").
- **Tie every assumption to the work that tests it.** A problem we believe but
  haven't confirmed with users gets a *Problem is real* item that would prove
  or disprove it. Any other unconfirmed belief gets an entry in backlog.md's
  *Open assumptions* when an item or a validation case would settle it,
  including a question for the product owner, which is a Requirement item. A
  belief nothing we do would settle gets no entry.
- **Name every ID for a human reader.** Keep each ID exactly as written, so
  it can still be searched ("Epic 7", "Item 15", "A19", "case 7.7", "1.V2"). The
  first time an epic or item mentions an epic, item or assumption, follow the
  ID with its name in italics: the epic's title, the item's question, or the
  assumption's name ("A19, *publishing counts as reporting to the command*").
  Later mentions in the same epic or item may use the bare ID. An entry that
  stands outside any epic or item, such as a priority entry or an open
  assumption, counts as its own epic or item. A case in another epic gets its title ("Epic 6's
  case 6.5, *refused while the identity service is unreachable*"). A case in
  its own epic, and a priority entry's item, which already holds the
  question, need no name.

## Assumptions format

backlog.md's *Open assumptions* has one `## <theme>` heading per theme, for
open assumptions only. The themes are spec.md's, plus one for a roadmap epic
that fits none of them, and an assumption sits under the theme of the epic
whose risk it carries. Each is a bold line with its ID, name and priority
(`**A14 · A failed publish can be detected and retried** · Priority 9`),
then a bullet with **Opened**, **Severity** and **Uncertainty**, separated by
`·`, and a bullet each for **Assumption.**, **Risk.** and **Addressed by.**
The part's opening defines each field. Closed assumptions live in the
`## Closed` table of archive/closed-assumptions.md, with the columns `ID |
Date opened | Assumption | Risk | Addressed by | Severity | Uncertainty |
Priority | Date closed | Disposition`, and the assumption's name in bold at
the start of its Assumption cell.

- Its name is a few words that other parts quote after its ID. Write the
  assumption as a statement of what we currently take as true, not as a
  question, and the risk as what goes wrong if it is false.
- *Addressed by* names the item that tests it, with its epic in brackets (for
  example "Item 78, *Get my report published after publishing fails*
  (Epic 14)"), or, when the test needs the running product, the epic and
  validation case (for example "Epic 6, *Change only the units I have
  permission for* (6.V2)"), or, for a roadmap epic that holds its one
  question elsewhere, the epic "(when its delivery starts)". That item or
  epic names the assumption back.
- Priority is Severity × Uncertainty. Sort each theme's assumptions by priority,
  highest first. Ties go to the higher severity, then the older date.
- Never delete an assumption. Close it with the date and a disposition that
  says who settled it and where the answer went, and move it as a row to the
  top of the Closed table in archive/closed-assumptions.md, which is most recently closed first.
- IDs (`A1`, `A2`, …) are never reused or renumbered, so their order and the
  IDs differ. Point at an assumption by ID and name ("see A3, *publishing
  takes little of the timing standard*") from an epic or item.

## Roadmap priority format

backlog.md's *Roadmap epics* opens with a `## Epic priority` list that ranks
every roadmap epic. Each entry is a bold line with the epic's heading and its
score (`**Epic 33 — <title>** · Score 3.00`), then a bullet each for
**Value N.**, **Confidence N%.** and **Complexity N.**, each followed by why
that number. The epics follow it in the list's order (see *Group delivered
epics by theme*), so the list is the only place the ranking is decided.

- **Value (1–4).** Reach and impact together, judged against spec.md's
  *Vision*: how many users it helps, how often, and how far it moves the
  product toward each part of the vision, including the risk it removes
  from the open assumptions it addresses. The vision's parts are in priority
  order, so the highest-ranked part an epic moves caps its Value: *up to
  date and accurate* up to 4, *mission relevant* up to 3 and *adaptable*
  up to 2. An epic that moves no part of the vision
  directly scores 1, however useful it is to someone.
- **Confidence (50%, 80% or 100%).** How sure we are of the Value and
  Complexity. 100% when users or the product owner have confirmed the problem
  and the platform owners the approach, 80% with indirect evidence such as
  usage data or platform documentation, 50% when it is only our belief. It
  rises as the epic's items are done.
- **Complexity (1–5).** How hard or risky it is to build, including how much
  rests on open assumptions or on another epic.
- **Aim for moonshots, inside clear boundaries.** Ranking only what we know
  we can build, and cheaply, keeps the roadmap short-term. An epic that
  moves the vision, but that we don't know we can build or how hard it is,
  keeps Confidence at 50%, and may score its Complexity on its first slice
  when that slice is a probe with a clear stopping point: if the probe
  shows it can't be done, we stop there, and nothing the product already
  does has to be undone. Its *Complexity* entry names the probe and where
  it stops.
- **Score.** (Value × Confidence) ÷ Complexity, to two decimal places.
- Sort by score, highest first. Ties go to the higher value, then the lower
  complexity.
- Each why is a sentence or two, and names the open assumptions and epics
  its number depends on. The *Value* why starts with the parts of the
  vision the epic moves, and names every open assumption the epic addresses.
- Scores are our judgement, not measurements. Rescore an epic when one of its
  items is done, when an assumption it depends on closes, or when an epic it
  depends on is delivered, and re-sort. A *Problem is real* item that fails
  deletes the epic.

## Backlog priority format

backlog.md's *Items* opens with one `## Item priority` list, and discovery.md
with one `## Discovery priority` list. Each is the only place its file's
order is decided, and the items below it follow it. The item priority list
ranks every open delivery item, probe and upkeep item, and the discovery
priority list every open discovery item. Each entry is a bold line with the
item's heading and its score (`**Item 58 — <title>** · Score 9.00`), then a
bullet with **Epic**, **Kind** and **Blocked by**, separated by `·`, with
**Gate** before *Blocked by* for a discovery item, and a bullet each for
**Stake N.**, **Odds N.** and **Effort N.**, each followed by why. The
point is to put slices in users' hands soonest and learn from what they do,
to unblock other work, and to ask first only what a slice can't answer.

- **Stake (1–5).** How much rides on the item. A delivery item ships value:
  the epic's Value when the slice delivers what the epic is for, less when it
  builds only part of it. A discovery item ships nothing, so its stake is the
  build its answer could save from waste: the epic's Value when the answer
  could delete or rewrite it, less when it changes only part of it, and never
  more than the epic's Complexity when the epic's thinnest slice can be
  undone safely, because a cheap epic is cheaper to deliver and find out. For
  a delivered epic, it is the size of the change the answer would cause. A
  probe takes the larger of the value it ships and the build it could save. A
  spec.md epic has no Value or Complexity score, so judge it the same way.
- **Odds (1–3).** How likely the item is to change what we or users do. For a
  discovery item or probe, how likely its answer is to change what we build:
  for an assumption, the assumption's Uncertainty, and low when the epic is
  kept whatever the answer. So a probe outranks a delivery slice of the same
  size when what it learns can change the rest. For a delivery item, 1, 2 or
  3 for its epic's Confidence of 50%, 80% or 100%. A change to a delivered
  epic is judged by how sure the product owner or users are that it is
  needed, and an upkeep item by how sure the product team is that the part
  slows or breaks changes, from its records of faults and slow changes.
- **Effort (1–5).** How long and how many people it takes to get the answer,
  or to build and verify the slice. It is 5 for an item that has to wait for
  another epic to go live. Judge it as if everyone who needs access to Warp
  Core Secret has it.
- **Score.** (Stake × Odds) ÷ Effort, to two decimal places.
- Fix defects first, then build in the roadmap's order. In the item
  priority list, first comes every defect: a delivery item that makes the
  product do what a delivered epic in spec.md already says, or stop doing
  something wrong that users meet, whatever part of the vision it moves,
  because users already rely on what it breaks. Its *Context* says it is a
  defect, who found it and when. Then come the delivery items and probes
  for roadmap epics, in the order of the epic priority list, so what we
  build is what the roadmap ranks next. An item on two epics sits with the
  higher-ranked one. Last comes every other delivery or upkeep item on a
  delivered epic.
- Ask in the order of what the answers are worth. The discovery priority
  list ranks discovery items on any epic by score. A discovery item's stake
  already counts what its answer could save or change, so it isn't held
  behind its epic's rank, and a cheap question about a part of the vision
  isn't buried behind the hard epic it might lead to.
- Within the defects, each epic, the last group and the discovery priority
  list, sort by score, highest first. Ties go to a probe, then an item that
  blocks another, then the item that can delete its epic, then the higher
  stake, then the lower effort. No item comes before one in the same list it
  is blocked by: an item that would sits directly below the last of its
  blockers. An item blocked by one in the other file keeps its place.
- Re-sort the item priority list whenever the epic priority list is
  re-sorted.
- An item is ready when everything in its *Blocked by* is done. The team works
  both lists from the top, side by side, taking up as many ready items as it
  can work at once.
- Keep each entry's *Blocked by* the same as its item's.
- Rescore an item when an item it depends on is done or its epic is rescored.

## Workflow

1. **backlog.md → spec.md → failing test → code.** If a request conflicts with
   the spec, change the spec first, with a delivery item for the change in
   the same commit. Build only what a delivery item names. Work backlog.md's item priority list and discovery.md's
   discovery priority list from the top, side by side, taking up as many
   ready items as the team can work at once, unless the product owner says otherwise. Each done item rescores its epic in
   the epic priority list. Start delivering the roadmap
   epic at the top of the epic priority list once its *Before
   delivery* items are done, or sooner with a probe
   (see *Deliver to learn*): gate its open discovery items
   and add its delivery items. Once every one of them is done and verified in
   the running product, move the epic to the end of the theme it fits in spec.md, keep
   its number and case IDs, and delete its priority entry. Its test cases stay
   in test-cases.csv, with their Epic status changed to Delivered. When a done item
   puts a unit or reportable in the product, or changes one's group,
   classification, dissemination control or status levels, update
   cfc-unit-reach-map.tsv in the same commit, and set a new unit's phase to 0.
   When a done item adds, moves or retires one of the product's apps or a
   copy of one, on any network or in any environment, update the directory
   of the product's apps in Warp Core on NIPR (see Epic 26) before the item
   moves to archive/done-items.md, because the directory isn't in the repo.
2. **Watch each new test fail on its own assertion**, against a stub that
   returns a wrong answer. An import error or a missing file doesn't count. A
   test that passes against the stub asserts nothing.
3. **Write the smallest code that passes.** Add no fields, options or sources
   that the spec doesn't ask for.
4. **Verify it in the running product**, not only in the suite, before calling
   an epic done. An epic is not done until every item it names is done, every
   baseline its validation cases need has been taken, and every measure they
   need is recorded in the running product.
5. **Keep the full suite green before every commit.** Settle every failure:
   repair it, delete it (and say why), or mark it as an expected failure with a
   reason.
6. **Measure each validation case after launch**, over its sample period, and
   act on the result where it changes something: close the assumption in
   backlog.md, rescore the roadmap, backlog and discovery, or add or rewrite an epic
   as its *If not* says. An item that waits for this epic to go live becomes
   workable now, so rescore it.
7. **Update the README** only when something a person types or sees changes,
   and run every command you put in it.
8. **Clean up every document before committing**: spec.md, test-cases.csv,
   cfc-unit-reach-map.tsv, backlog.md, discovery.md, the latest report in reports/, archive/, README.md, this file, and the tests'
   names, docstrings and comments. Archived rows are history: fix a broken
   link in them, but never rewrite their result.
   - Grep all of them for the terms the change touched, and fix every sentence
     it made false.
   - Check that every epic, item or assumption an ID points at still exists
     under that ID, and that spec.md, backlog.md and discovery.md
     have no tables or links.
   - Merge repeats, and cut history except the case that motivated a rule.
   - Reread the open assumptions. Close any that has been confirmed, disproved or
     withdrawn, and move the answer into the glossary or the epic it affects.
     Withdraw any whose item and epic were deleted, unless something else
     now tests it.
     Rescore open ones the change affected, and re-sort. Do the same for
     the epic priority list, the item priority list and the discovery
     priority list, then reorder the roadmap epics and the items to match.
   - Check every epic in spec.md and backlog.md still has all seven parts and
     exactly one problem and one user outcome, and that its cases in
     test-cases.csv cover all four test states and a Reverted case for every
     state that can be undone. Check that its validation cases
     and items cover both signals and each assumption it must test, and
     that every measure they need is recorded by the product or supplied by
     someone the case or item names.
   - Check every open discovery item has all five parts, a gate and a
     priority entry, and every open delivery item and probe has all seven parts,
     test cases that still match test-cases.csv, and a priority entry. Check that every test case of a roadmap epic
     in delivery is covered by exactly one delivery item or probe, and that
     every change to a delivered epic has one. Check that no roadmap epic
     whose delivery hasn't started has more than one discovery item, and
     that open discovery items don't outnumber open delivery items and
     probes. If they do, prune as *Deliver to learn* says.
   - Delete tests that the change made redundant, or that no longer assert
     anything, and say why in the commit message.
   - Run `python scripts/simplify_docs.py` on every change to spec.md,
     backlog.md or discovery.md, without being asked. It rewrites only the
     blocks that changed since its last run. Never pass `--all` unless the
     user asks, and if a whole file was rewritten by mistake, revert it and
     run again on the changed blocks. Then read its diff and its notes for
     drift in meaning, such as a pronoun that now points at something else,
     a qualifier dropped or added, or two steps merged into one. Fix each
     drift by hand, changing only the words that drifted. Once
     `--dry-run` shows nothing pending but those fixes, run
     `python scripts/simplify_docs.py --init <file>` so they aren't sent
     again. Do this before the rest of this clean-up's checks.
9. **Commit without being asked.** The message cites the epic, item and
   test-case IDs (for example "Epic 1, cases 1.3–1.4" or "Item 7") and says
   what is unfinished. Never commit secrets, local environments or build
   output.

## Tests

- Every test case of a delivered epic, and of a roadmap epic whose delivery
  has started, becomes at least one automated test, and the test cites its ID (for
  example `Epic 7 — 7.2`). Other roadmap cases get no tests.
- Validation cases and items are measured in the running product or with
  users, not in the suite. When one counts something from the product's own
  data, a test case proves the product records it, so the measure exists at
  launch.
- Names are sentences about one behaviour, and assertion messages say in plain
  English what went wrong.
- Use Arrange / Act / Assert. For several inputs, use a parametrized
  (table-driven) test with an ID per case, not a loop.
- Prefer one check across every fixture to a test about a single fixture. Test
  a single fixture only for the rule it is the example of.
- Mock only what crosses the system boundary, such as the network, the clock,
  the shared identity service or publishing to the published dataset. Fixtures are realistic but unclassified.
- Break the code a test guards to prove the test has value.
