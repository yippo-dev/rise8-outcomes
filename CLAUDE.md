# CLAUDE.md — OPSCAP / SYSCAP status reporting (Rise8)

Rise8 is building a product in which Combat Forces Command (CFC) units publish
their OPSCAP and SYSCAP status once. Commands such as the Combined Space
Operations Center (CSpOC) and the National Space Defense Center (NSDC), and
other stakeholders such as HQ, read the published dataset in their own
products. The user stories in spec.md come first. Code follows them.

## Where things go

| file | holds |
|---|---|
| [spec.md](spec.md) | users, glossary, and the planned stories with their test cases. Read it first |
| [backlog.md](backlog.md) | stories we may build later, in the same format, ranked by score. Not planned, and not tested |
| [assumptions.md](assumptions.md) | the assumptions and risks that backlog stories address, scored by priority, and how each one was closed |
| README.md | how a person sets up and runs the repo, once there is code |
| CLAUDE.md | how we write stories, code and tests (this file) |

A story lives in exactly one of spec.md or backlog.md. An unconfirmed belief
goes in assumptions.md only when a backlog story addresses its risk, never in a
story.

Say each thing once, in the file that owns it. Define a term in the spec.md
glossary and nowhere else. Never copy a number that the code or its fixtures
decide into spec.md or the README. A test works it out instead.

## Story format

Every story has these parts, in this order, under its own `## Story N — <title>`
heading (`## Backlog N — <title>` in backlog.md, with case IDs such as `B1.3`):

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
   as a table of validation cases with the columns
   `ID | Signal | Given | When | Then | If not` and IDs such as `7.V1`
   (`B7.V1` in backlog.md). A story we cannot measure is a story we cannot
   validate, so we never ship one without these cases.
   - Give at least one case each for *Problem is real*, *Output works* and
     *Outcome reached*. Give one more for each open assumption that the story
     names or that names the story, and for each closed one whose disposition
     says this story tests it, with the assumption's ID as the signal (for
     example `A14`).
   - *Given* is the data source or the baseline, and whose it is. *When* is
     how and when we measure: a count from the product's data, a check across
     the datasets, a question to named users or owners, or shadowing. *Then* is
     the observable result that confirms the signal, or the assumption.
     *If not* is what we do when it doesn't: delete or rewrite the story,
     rescore it, close the assumption, or add a backlog story.
   - Every measure must exist by the time we need it. When it comes from the
     product's own data, the story's Output records that data and a test case
     asserts it. Otherwise *Given* names who supplies it, such as reporters,
     watch officers, the product owner or the platform owners.
   - A *Problem is real* case is measured before the story is planned, where
     it can be. Its result is the baseline for the *Outcome reached* case,
     which is measured again after launch. A failed *Output works* case is a
     defect.
   - Don't invent targets. A case compares with its baseline, or names the
     target ("the target the product owner sets", "the sample period").
7. **Test cases.** A table with the columns `ID | State | Given | When | Then`.
   Cover at least one **Success**, **Failure**, **Empty** and **In progress**
   case. When the story has a state the user can undo, such as a draft that is
   dismissed, a subscription that is removed or a status that returns to FMC,
   also cover a **Reverted** case: *Then* shows what is left once it is undone.
   Give the inputs in *Given* and the observable output in *Then*.

**Group stories by theme.** spec.md and backlog.md group their stories under
the same `# <theme>` headings, each with a one-line intro. Within a theme,
stories follow the order the user meets them, so their numbers are not in
sequence. A theme with no stories in a file is left out of that file.

**One story, one outcome.** A story has one user, one problem and one user
outcome. If its output solves a second problem, or its user outcome has a
second change in behaviour, or it serves a second kind of user, split it into
its own story. Put the new story at the end of its theme with the next number,
so the numbers of existing stories never change, and link the two with "see
Story N".

## Jira formatting

The user pastes one story at a time into a Jira Cloud text field. Keep to the
markdown that Jira's editor converts on paste:

- `#`, `##` and `###` headings, `**bold**`, `*italic*`, `` `code` ``, bullet and
  numbered lists, `---` rules, and simple pipe tables.
- Don't use HTML, checkboxes (`- [ ]`), nested lists, footnotes, or pipes
  inside table cells.
- Keep every table row on one line. A line break ends the row, so the table
  breaks in the markdown preview. To list several points in one cell, start
  each with `•` on the same line.
- Each story must read on its own, starting from its `##` heading. A story may
  point at another one ("see Story 7") but never depends on text outside it.

## Writing rules

- **Keep it unclassified.** In stories, code, fixtures and commits, use generic
  unit and system names ("Unit A", "System 1"). Never write real unit
  designators, system names, locations, frequencies, vulnerabilities or real
  status data.
- **Keep classified values out of the repo.** The criteria for each status
  level and which command has tactical control of a unit are classified. The
  product needs neither: the reporter applies the criteria, and subscribers
  read the published dataset. Tests and fixtures use placeholder values.
- **Write stories only for work we do.** Subscribers' own development teams
  build their dashboards and products on the published dataset. A problem they
  solve with their own tools gets no story here, even when the problem is real.
  Say so once, under **What subscribers build** in spec.md.
- **Don't invent numbers.** Time limits and targets come from the governing
  reporting instruction or from the product owner. Until one is known, name it
  (for example "the timing standard").
- **Tie every assumption to the backlog.** A problem we believe but haven't
  confirmed with users gets a *Problem is real* signal that would prove or
  disprove it. Any other unconfirmed belief gets a row in assumptions.md only
  when the product team can do something worth doing about its risk. That
  action is a backlog story, and the row names it. A belief with no such
  action gets no row: it is a question for the product owner, or a
  validation case of the story that rests on it tests it.

## Assumptions format

assumptions.md has one table per theme under its own `## <theme>` heading,
then a `## Closed` table. The themes are backlog.md's, and a row sits under the
theme of the story that addresses it. Every table has the columns `ID | Date
opened | Assumption | Risk | Addressed by | Severity | Uncertainty | Priority |
Date closed | Disposition`. The file's header defines each column.

- Write the assumption as a statement of what we currently take as true, not as
  a question, and the risk as what goes wrong if it is false.
- *Addressed by* names the backlog story that would reduce the risk, or tests
  whether it is real, and in brackets the validation case that tests the
  assumption (for example "Backlog 5 (B5.V4)"). That story's priority notes
  name the assumption back. Once the story is planned, the column names the
  spec.md story and case it became.
- Priority is Severity × Uncertainty. Sort each theme's table by priority,
  highest first. Ties go to the higher severity, then the older date.
- Never delete a row. Close it with the date and a disposition that says who
  settled it and where the answer went, and move it to the Closed table, most
  recently closed first.
- IDs (`A1`, `A2`, …) are never reused or renumbered, so the tables' order and
  the IDs differ. Point at an assumption by ID ("see A3") from a story.

## Backlog priority format

backlog.md opens with a `## Priority` table that ranks every backlog story,
with the columns `Story | Value | Confidence | Complexity | Score | Notes`.
Notes are three `•` points on one line, *Value*, *Confidence* and
*Complexity*, that justify the row's numbers.
The stories themselves stay grouped by theme, in the order the user meets them,
so the table is the only place the ranking lives.

- **Value (1–5).** Reach and impact together: how many users it helps, how
  often, and how much it moves them toward their goal or the mission,
  including the risk it removes from the open assumptions it addresses.
- **Confidence (50%, 80% or 100%).** How sure we are of the Value and
  Complexity. 100% when users or the product owner have confirmed the problem
  and the platform owners the approach, 80% with indirect evidence such as
  usage data or platform documentation, 50% when it is only our belief.
- **Complexity (1–5).** How hard or risky it is to build, including how much
  rests on open assumptions or on work in another backlog story.
- **Score.** (Value × Confidence) ÷ Complexity, to two decimal places.
- Sort by score, highest first. Ties go to the higher value, then the lower
  complexity.
- Each bullet is a sentence or two, and names the open assumptions and backlog
  stories its number depends on. The *Value* bullet names every open
  assumption the story addresses.
- Scores are our judgement, not measurements. Rescore a row when its
  *Problem is real* or assumption validation case is measured, when an
  assumption it depends on closes, or when a story it depends on is planned,
  and re-sort. A *Problem is real* case that fails deletes the story.

## Workflow

1. **spec.md → failing test → code.** If a request conflicts with the spec,
   change the spec first. Build only stories in spec.md. To plan a backlog
   story, start from the top of backlog.md's priority table unless the product
   owner says otherwise. First measure its *Problem is real* and assumption
   validation cases that can be measured before planning, and rescore it with
   the results. Move the story to the end of its theme in spec.md as the next
   `Story N`, renumber its test and validation cases, and delete its priority
   row.
2. **Watch each new test fail on its own assertion**, against a stub that
   returns a wrong answer. An import error or a missing file doesn't count. A
   test that passes against the stub asserts nothing.
3. **Write the smallest code that passes.** Add no fields, options or sources
   that the spec doesn't ask for.
4. **Verify it in the running product**, not only in the suite, before calling
   a story done. A story is not done until the baseline of every one of its
   validation cases has been taken, and every measure they need is recorded
   in the running product.
5. **Keep the full suite green before every commit.** Settle every failure:
   repair it, delete it (and say why), or mark it as an expected failure with a
   reason.
6. **Measure each validation case after launch**, over its sample period, and
   act on the result where it changes something: close the assumption in
   assumptions.md, rescore the backlog, or add or rewrite a story as its
   *If not* says.
7. **Update the README** only when something a person types or sees changes,
   and run every command you put in it.
8. **Clean up every document before committing**: spec.md, backlog.md,
   assumptions.md, README.md, this file, and the tests' names, docstrings and
   comments.
   - Grep all of them for the terms the change touched, and fix every sentence
     it made false.
   - Merge repeats, and cut history except the case that motivated a rule.
   - Reread assumptions.md. Close any row that has been confirmed, disproved or
     withdrawn, and move the answer into the glossary or the story it affects.
     Withdraw any row whose backlog story was deleted, unless another story
     now addresses it.
     Rescore open rows the change affected, and re-sort. Do the same for
     backlog.md's priority table.
   - Check every story in spec.md and backlog.md still has all seven parts, all
     four test states, a Reverted case for every state that can be undone, and
     exactly one problem and one user outcome. Check it has a validation case
     for each of the three signals and for each assumption it must test, and
     that every measure those cases need is recorded by the product or
     supplied by someone the case names.
   - Delete tests that the change made redundant, or that no longer assert
     anything, and say why in the commit message.
9. **Commit without being asked.** The message cites the story and test-case
   IDs (for example "Story 1, cases 1.3–1.4") and says what is unfinished.
   Never commit secrets, local environments or build output.

## Tests

- Every test-case row in spec.md becomes at least one automated test, and the
  test cites its ID (for example `Story 7 — 7.2`). Backlog cases get no tests
  until their story moves into spec.md.
- Validation cases are measured in the running product or with users, not in
  the suite. When a validation case counts something from the product's own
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
