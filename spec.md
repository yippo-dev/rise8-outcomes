# OPSCAP / SYSCAP Status Reporting — Epics

## Purpose

Combat Forces Command (CFC) units report their operational capability (OPSCAP) and system capability (SYSCAP). Today each unit sends its status to the command that has tactical control of it. That command is either the Combined Space Operations Center (CSpOC) or the National Space Defense Center (NSDC). The unit also sends its status to other stakeholders, such as its headquarters (HQ).

The product changes that. A unit publishes its status once, to the published dataset in Warp Core Secret. Commands and other stakeholders read it in their own products. The dataset can go anywhere Warp Core data can go, and anyone cleared to see it may use it. So publishing never needs to know who has tactical control of a unit or who else wants its status. Only the activity dashboard uses which command has tactical control of each unit. It uses this to roll unit activity up to that command (see Epic 31, *Keep reports reaching my command's network*). For now the unit also still calls the command with tactical control, to meet the timing standard. So the product does not yet replace phone, email or chat. An authority above the government customer decides whether a published report may one day meet the timing standard. The customer is pursuing this. It is not product work, so this spec has no epic for it.

This spec describes the product as delivered. It also covers any change to it that a delivery item in backlog.md is building. It says who sends and receives those reports, and what gets in their way today. For each epic, it says what problem it solves and why that's worth solving. It also says how we know the output works (its test cases), and how we'll know it changed what users do (its validation signal).

## Vision

A unit publishes its status once, and it reaches every command, stakeholder and system that needs it. Built that way, the published dataset becomes the enterprise's source of unit status. Data is worth only as much as it supports decisions, so status that is out of date or wrong does harm rather than good. Every epic is ranked by how far it moves the product toward that, in three parts. The parts are in this order, and an epic that moves an earlier part ranks above one that moves only a later part:

- **Up to date and accurate.** The published status is current and right. A report that reaches the dataset days or weeks after the incident, or that names the wrong reportable, status or time, leaves every subscriber deciding on a status that isn't true.
- **Mission relevant.** Commands and reporters find in it the units and reportables they need to plan, task, brief and report, so it supports their decisions and they choose to use it. A unit publishes through the product when a command needs its status for its mission, and every subscriber reads the same report from the published dataset in their own products, wherever Warp Core data can go. Reaching a unit no command needs adds nothing. About 20 of the roughly 35 operational units publish today.
- **Adaptable.** New units and reportables are added, and kept up to date, by people the product owner names, without S9LA having to add each one, and the product keeps working after handoff, which the product owner expects to be quarters away.

What the enterprise dataset is ultimately for, beyond these three parts, is for leadership to set. Until they do, these three parts decide the ranking.

## What subscribers build

Subscribers' own development teams integrate the published dataset into their products and build their own dashboards on it. Subscribers build the following features themselves. They choose which units to follow. They show unit status on a board, in whatever colours they give each status level. They alert when a unit degrades or a report arrives, flag overdue status and acknowledge a report. They go from a reportable's status to its latest report and earlier versions. They build timelines or exports of reports for their own after-action reviews. They join the published dataset with their other sources, such as a maintenance schedule, and check units' status against their own orders. So this spec has no epics for these features. This product's part is to get the published reports to the platforms where subscribers build (see Epic 32, *Get the status of every operational unit presented to or retained by my command*, in backlog.md).

The OPSCAP dashboard is for readers who need only the status of CFC's units to make their mission decisions. It runs on Warp Core Secret and Warp Core Top Secret and shows every unit that publishes. Commands such as CSpOC and NSDC build their own products because they decide on more than CFC's status. So they read the published dataset there, beside their other data. A subscriber's product may link to one of the dashboard's tabs (see Epic 40, *Open the OPSCAP dashboard at the tab I need*). But the product team builds no view on the dashboard for any one subscriber. More subscribers are coming to the published dataset than the team could build for. A subscriber that needs its own view builds it in its own product. The product team may help that subscriber's development team get started.

The product team doesn't install the dashboard, or any of its products, on other instances of the platform. One example is Maven, where MD3's component commands build their products. Each instance needs its own install, and every change must be made by hand in each one. The product team can't keep that up as instances are added. It could only if one change could update every instance. A subscriber on Maven reads the published dataset there. The dataset already reaches Maven Secret. This is our recommendation, and we hold it loosely while we learn what each command needs (see A72, *readers who need only CFC's status read it on the OPSCAP dashboard*, in backlog.md).

Alerts to commands show why. Leadership asked whether the product should alert a command when a report arrives. Commands such as CSpOC and NSDC read the published dataset only in their own products. So an alert built here would never reach their watch officers. By then, the command with tactical control has already had the unit's call, within the timing standard. Many reports also reach the dataset days or weeks after the incident. So an alert would often tell a watch officer about a change they heard of long before. Flagging late reports to the command could also single out the unit's reporter instead of finding why reports are late. It could also give reporters a reason to report by phone alone, which works against their choosing to use the product. This product's part is to keep the published dataset up to date, so that any alert a subscriber builds on it is timely (see Epic 27, *See the drafts I left waiting*).

## Users

- **Unit reporter.** The operator or unit operations controller at a CFC unit. They submit and update the unit's OPSCAP and SYSCAP.
- **Watch officer.** The operations-floor officer at a subscriber, usually a command such as CSpOC or NSDC. They use unit status through their own command's products to plan, task and brief.

Developers are not users in this spec. Neither is the customer, S9LA, which is the government program office and leadership who fund the work.

## Using this spec

Epics are grouped by theme, and within a theme they follow the order the user meets them. An epic keeps its number wherever it sits, so the numbers are not in sequence. Each epic is self-contained: paste one epic per Jira ticket, starting from its `##` heading. Every epic here is delivered. Epics not yet delivered, including those being built, are in backlog.md. That file lists them in priority order, beside the slices that build or change them and the assumptions they test. The questions that decide whether and how to build each epic are in discovery.md.

Each epic has these parts:

- **Problem.** What stops the user from reaching their goal.
- **Output.** What we build and ship.
- **User outcome.** How the user's behaviour or ability changes once they use the output.
- **Impact.** The mission result.
- **Validation signal.** Validation cases that say how we measure two things: whether the user outcome is reached, and whether each assumption that needs the running product holds. They also say what result confirms it and what we do if it doesn't. It then names the discovery items in discovery.md. These measure, without the running product, whether the problem is real and whether each other assumption holds.
- **Test cases.** The single check that the output works. It gives inputs and expected results for the success, failure, empty and in-progress states. It also covers the reverted state when something can be undone.

## Glossary

### Reportables

- **Reportable.** Anything whose status a unit reports. Every reportable is either OPSCAP or SYSCAP, and a unit may have several of each (see A24, *a unit may have any number of reportables*). Each reportable has its own status levels, timing standard and classification.
- **OPSCAP.** Operational capability: a kind of reportable for a unit's ability to perform an assigned mission.
- **SYSCAP.** System capability: a kind of reportable for the condition of a system the unit operates.
- **Reportable type.** What a reportable is within OPSCAP or SYSCAP. An OPSCAP reportable is a Mission or a Function, and a Function serves a Mission. A SYSCAP reportable is a System or a Subsystem, and a Subsystem is part of a System. When a unit doesn't say which, an OPSCAP reportable is a Function and a SYSCAP reportable is a System. Starting from these middle types leaves room to roll Functions up into a Mission, or break a System into Subsystems, when someone needs it, without entering the reportable again. The product's data has a fifth type, Component, which no joining unit is given. Not yet delivered for joining units (see Epic 23, *Keep each unit's list of systems as data, not code*, in backlog.md).
- **Weapon system ID.** The ID of the weapon system a reportable belongs to. It tells a subscriber what the reportable is in general, so the subscriber can join it to its own data on that weapon system. Several reportables, at one unit or at several, may share one. Not yet delivered (see Epic 50, *Join my command's data to each published system by its weapon system ID*, in backlog.md).
- **Status level.** A level of capability that a reportable's status can take. The command with tactical control of the unit sets which levels each reportable allows, and may change them. Each command has its own levels, finer than FMC, PMC, NMC and Standby. The real levels, their granularity and their criteria are classified and are kept only in the product's configuration in Secret production. The reporter applies the criteria, helped for some reportables by a job aid. The product publishes a status level, never a colour: how a subscriber shows a level, in colour or otherwise, is the subscriber's to decide. This repo uses four unclassified placeholders that roughly match every command's levels, Fully Mission Capable (FMC), Partially Mission Capable (PMC), Not Mission Capable (NMC) and Standby, and each placeholder reportable allows its own set: some have no Standby, some have no PMC, and some have no NMC.
- **Classification.** Every reportable has a predefined classification, and its status changes have the same one. It controls who may see the reportable and its status changes. A classification may carry a caveat, a dissemination control: NOFORN keeps it from allied stakeholders, and REL TO FVEY releases it to the allied stakeholders of the Five Eyes (FVEY). Data cannot be released with no caveat, because Palantir Foundry does not support the NOCAVEAT marking. A report also has its own classification, which the reporter sets as one of the report fields, and which controls who may see the report. It may be lower than its reportable's, and then a user allowed to see only the report's classification sees the report fields but not its status change. A dismissal has its own classification too, which the reporter sets when dismissing a draft.

### Reporting a status change

- **Status change.** A change in one reportable's status, recorded by the unit reporter. It holds the reportable, the new status level (one the reportable allows) and the time of incident. It has the same classification as its reportable. Recording it reports nothing: it drafts a report, and the status change is reported only once that report is submitted and published to subscribers. So a reportable has two statuses: its working status, from the status changes recorded, and its reported status, from the reports submitted.
- **Job aid.** A unit's own rules for which status level a reportable should take, given the statuses of the systems it depends on. Each system may be a reportable or not. For some units the product keeps these rules as data, only in Secret production, as it keeps status levels (see Epic 44, *See the status my job aid gives a reportable*).
- **Calculated status.** The status level a unit's job aid gives a reportable from the latest statuses of its systems. The product shows it to the reporter, who decides what to report, because mission conditions change and the rules may be out of date. It is saved with the status change in the private dataset and never published.
- **Status changed by.** The user who recorded a status change, as submitted by is the user who submitted a version. The published dataset shows it under this name.
- **Time of incident.** When the status actually changed. It cannot be in the future.
- **Recording delay.** How long after its time of incident a status change is recorded in the product.
- **Status report.** One status change as the unit reports it. Its reportable, status and time of incident come from the status change and cannot be edited. The reporter adds the report fields, and every required one is needed to submit. The flow is status change, then draft, then submission: recording a status change drafts a report, and submitting the report publishes its first version. The one exception is recording several status changes and submitting their reports in one go, which never makes a draft (see Epic 28, *Report an incident's status changes together*). A report has one or more versions, and subscribers see its latest version.
- **Report fields.** What the reporter adds to a status report. Five are required: the status reason (why the reportable is at its status), the mission impact (how that affects the unit's mission), the actions taken (what the unit has done about it), the ETRO, and the report's classification. The ETRO is required only when the status is not FMC. At FMC the field isn't shown, so the report has no ETRO. Any other report field is optional and may be left empty. One of these is the threat determination.
- **ETRO.** Estimated time to return operational: when the unit expects the capability to be restored.
- **Draft.** A status report that has not been submitted: it has no submission values, such as who submitted it and when. It is never published, so subscribers never see it. It is the shell of a report, and it has no revisions: the reporter cannot save a change to it, only submit or dismiss it. Submitting it saves its first version, and later revisions of the report are versions. Dismissing is a soft delete, with a reason the reporter gives: the draft stays in the private dataset as it was, marked dismissed, because government data is not deleted. It is never published, so watch officers and other subscribers never see it. The unit's reporters see it on the unit page's Dismissed tab.
- **Waiting period.** For certain reportables, the time the governing reporting instruction makes a unit wait after a status change before it may submit its report. Its length differs by reportable. The product does not enforce it, because reports are submitted long after it ends.
- **Stale draft.** A draft that has waited unsubmitted for longer than the time the product team sets and recommends to the product owner.
- **Timing standard.** How soon after an incident a unit must report a status change to the command that has tactical control of it. It varies by reportable. The strictest is about 5 minutes, and some units' standards allow as long as 30 minutes. It applies only to that command, not to other subscribers. The unit meets it by calling the command. A report in the published dataset also counts as reported to the command, but not for the timing standard.
- **Version.** One submitted state of a report. Submitting a draft saves the first version, and each correction or invalidation saves a new one. Every version is kept in the private dataset, mistakes included, and stays attached to the report's status change. Every version is published too, except those of an invalidated report. No version is ever changed, so operators cannot cover a mistake. The latest version is the report as subscribers see it.
- **Submission time.** When the reporter submitted a version. A report's submission time is that of its first version, so a correction does not change it. It is also when the version was published, because submitting publishes it in the same step.
- **Correction.** An edit to the report fields of a published report. Submitting it saves a new version. The reportable, status and time of incident cannot be corrected, because they belong to the status change. A wrong status is replaced by recording the right one with the same time of incident. A wrong one is taken out by invalidation (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md).
- **Invalidation.** Marking a published report as wrong because its reportable, status or time of incident is wrong. It saves a last version of the report, marked invalid, in the private dataset, and the published dataset leaves the report out. The report stays visible on the unit page, but no longer counts toward reported status or working status, and it cannot be corrected or restored. The reporter then records the right status change, or invalidates the report and submits its replacement in one step. Not yet delivered (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md).
- **Reported status.** A reportable's status from its valid report with the latest time of incident. A report counts by its latest version, and an invalidated report does not count. If every one of its reports has been invalidated, its reported status is FMC. When two valid reports have the same time of incident, the one whose status change was recorded later wins, whichever was submitted first. It is the status subscribers see in the published reportables, and the unit page shows it as *Reported Status*.
- **Working status.** A reportable's status from its status change with the latest time of incident, whether that status change's report is still a draft or submitted. A status change dismissed with a revert does not count (see Epic 7, *Hold a status change until it's confirmed*). When two have the same time of incident, the one recorded later wins. The unit page shows it as *Status*, and a job aid counts it (see Epic 44, *See the status my job aid gives a reportable*). It is never published. It differs from the reported status while a draft waits, or after a draft is dismissed without a revert.
- **Planned maintenance window.** A period when a unit plans maintenance on one of its reportables: its planned start, its planned end and the status level the reportable will take. A command with tactical control approves it. Recording one doesn't change the reportable's reported status. Not yet delivered (see Epic 45, *See a unit's planned maintenance beside its status*, in backlog.md).
- **Status email.** The text of an email that the product drafts from a submitted report, for the reporter to send to a stakeholder who still wants the unit's status by email (see Epic 43, *Send my report by email without retyping it*). It is not a draft: the product sends and publishes nothing, and the reporter copies it into their own email.

### Platform and data

- **Network.** The product runs on SIPR, the SECRET network. A one-way diode carries the published dataset up to JWICS, the TOP SECRET network. Nothing comes back down through it. The diode is not the product's: it retries what fails to cross on its own, and the product has no part in that. A copy of the product on NIPR, the network for controlled unclassified information (CUI), holds no classified data: placeholder data, and the parts of a joining unit's data that the unit confirms may go on NIPR, for a demonstration of its page (see Epic 32, *Get the status of every operational unit presented to or retained by my command*, in backlog.md). It runs the end-to-end tests. NIPR lacks Warp Core Secret's markings, so a classification recorded there can't be fully enforced.
- **End-to-end tests.** Automated tests that run the product's main reporting workflows on its copy on NIPR, as a reporter would, before a change reaches reporters (see Epic 34, *Get changes to the product without waiting on manual testing*). They do not yet run in Warp Core Secret.
- **Warp Core Secret.** The Palantir Foundry platform on SIPR where the product runs.
- **Warp Core Top Secret.** The Palantir Foundry platform on the TOP SECRET network, where the published dataset arrives through the diode.
- **Maven.** The joint force's instance of Palantir's platform, used across the combatant commands. It has one instance on SIPR, Maven Secret, and one on the TOP SECRET network, Maven Top Secret. The published dataset, its published reportables and its published reports alike, reaches Maven Secret with no work from developers, so a field added to it reaches Maven Secret too, and the latest reports of that sync put it at about 5 seconds. Subscribers such as CSpOC build products there. Nobody has yet checked whether the published dataset reaches Maven Top Secret (see Epic 32, *Get the status of every operational unit presented to or retained by my command*, in backlog.md).
- **Private dataset.** The product's internal dataset in Warp Core Secret. Every version of a report submitted in operations mode is saved here first. Subscribers never see it.
- **Published dataset.** The external-facing dataset of status reports in Warp Core Secret that subscribers consume. The product publishes each version of a report into it from the private dataset, so that changes inside the product don't affect subscribers. In operations mode, saving a version and publishing it are one step on SIPR, so a version is never saved without being published, and an invalidation never without the report leaving the published dataset: if publishing fails, the submission fails (see Epic 30, *Get a failed submission fixed without reporting it*). Subscribers build on its fields, so the product team doesn't remove, rename or change the type of one, and adds a new field instead. For the same reason, it adds no value to a field that holds one of a fixed set, because a subscriber's app that expects only the values it knows could break on a new one. The published reports' report state is one of three values: initial, submitted and submitted quick report. A dismissed draft is never published, so no published report is dismissed. It keeps every version, except those of an invalidated report, with the latest version of each report marked, so subscribers see the latest and can still use earlier ones. Units publish to it once, and never address a report to a particular command. It can go anywhere Warp Core data can go. It has two parts: the published reports, every version of every report, and the published reportables, each reportable with its reported status, kept up to date as reports arrive. A third part, the current reports, will hold each report's latest version that is not invalid, with the published reports' fields. Not yet delivered (see Epic 49, *Read only the reports that still stand, without my command building a filter*, in backlog.md). Only the published reports hold report fields, the text reporters type.
- **Operations mode.** The mode in which the product is used for real reporting. What a reporter records and submits in it is saved in the private dataset and published to the published dataset. Everything this spec says about reporting describes operations mode, unless it names training mode.
- **Training mode.** Also called evaluation mode, and shown in the product as "Training / Evaluation". The mode in which reporters train on the product before using it for real reporting, so they learn how it works. Nothing recorded or submitted in it is published, so it never reaches a command or other subscriber. It is kept in the training dataset, apart from the private and published datasets, and it persists there, so several reporters can train at the same time and each sees what the others recorded (see Epic 42, *Train on the product before I report for real*).
- **Unit page.** The page in the product for one unit. Every change to a unit's data is made on its page and scoped to that unit.
- **Test squad.** A unit in Secret production that is not real, open only to the product team. The product team tests on it in production and replicates problems there, without confusing real units or submitting real reports to a command. Its reportables have the same classification as every real unit's except 10 SOPS's, which are not released to allies (see Epic 33, *See 2 NWS's status now it is released to allies*).
- **Activity dashboard.** A dashboard on each network that tracks each unit's reports arriving in the published dataset, and rolls them up to the command with tactical control of the unit, over rolling windows, so the product team can see a stop in publishing (see Epic 31, *Keep reports reaching my command's network*).
- **OPSCAP dashboard.** A dashboard on the published dataset, on Warp Core Secret and on Warp Core Top Secret, that the product team built to show units' status before subscribers had products of their own. It is for readers who need CFC's units' status and nothing more, such as HQ leadership, and some subscribers' products link to it. It isn't on Maven (see *What subscribers build*). It has tabs and subtabs, and its address names the tab and subtab it shows, so a link opens it there (see Epic 40, *Open the OPSCAP dashboard at the tab I need*).
- **Feedback tool.** The form offered on every unit page through which a reporter tells the product team about a problem with the product. They choose its "Report Issue" option and describe the problem in its details, which are required. It records the problem with the reporter and the time, but not the unit or page, and notifies the product team only in the product. The reporter cannot see what became of it, except where What's new lists its fix. Every signed-in user can send a problem, whatever groups they hold in the shared identity service. Completing it is Epic 24, *Tell the team that runs the product when something is wrong*, and showing the reporter what became of each problem is Epic 39, *Know my problem is being worked on*, both in backlog.md.
- **What's new.** The release notes in the product's menu, where the product team tells every user what has been released and fixed.

### People and permissions

- **Subscriber.** A command or other stakeholder that reads the published dataset and builds its own products on it, such as dashboards. Commands such as CSpOC and NSDC are the main subscribers, and others include HQ, component commands and allied stakeholders. Anyone cleared to see the data may use it.
- **Component command.** A Space Force command that serves a combatant command, such as SPACEFOR-NORTH, and receives forces that CFC presents to it. Once it reads the published dataset, it is a subscriber like any other.
- **Product team.** The team that builds and runs the product. It is Rise8 today. Leadership is exploring handing the product to another team, which would change it only with Warp Core's low-code tools (see A29, *the team taking over uses only low-code tools*). That is likely but not decided, and no date is set, so the product is built as if it will be handed over.
- **Shared identity service.** The identity service, run outside this product and shared with other products, that says which units a user may change. Each product that uses it defines the permissions it needs, and grants them to groups of users. Shared services runs it, and calls it FS. This product's are two: unit permission, and a permission to manage a group's membership, which decides who holds the group's unit permissions. The product checks only unit permission. The service's spec is not in this repo.
- **Unit permission.** A user's permission to change one unit's data on its unit page: recording status changes, setting the status of a system that isn't a reportable (see Epic 44, *See the status my job aid gives a reportable*), dismissing and submitting drafts, correcting published reports and, once it is delivered, invalidating them (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md). The shared identity service grants it to groups of users, unit by unit, and a group need not match one unit: one group may hold it for several. A user has it for every unit a group they belong to holds it for, so they may have it for several units, or for none. Reading a unit's data needs no unit permission.
- **Unit administrator.** A member of a unit, usually a government civilian or a military member, who holds the permission to manage the membership of the unit's group in the shared identity service. They give the unit's members unit permission by adding them to the group in the service's self-service portal. A user without unit permission asks them for it.

### Validation

- **Validation case.** One entry in an epic's validation signal: what we measure, how and when, the result that confirms a signal or an assumption, and what we do if it doesn't. Test cases check the output on fixtures before launch. Validation cases check with real data and real users whether the epic was worth building.
- **Backlog item.** One piece of work in backlog.md or discovery.md. A discovery item, in discovery.md, settles whether an epic's problem is real, whether it can be built, or what it must do, and its result rescores the epic, closes an assumption, or gives a validation case its baseline. A delivery item, in backlog.md, builds one slice of a roadmap epic, or a change to a delivered one. A probe is a delivery item built to answer a discovery question. An upkeep item changes how the product is built, such as making its code simpler, but not what it does.
- **Baseline.** A validation case's measure before the epic ships, taken by a backlog item from today's reporting or from the product's data, that its result after launch is compared with.
- **Sample period.** The period over which a validation case counts. The product team sets it and recommends it to the product owner.

---

# Learning to report

The unit reporter learns how the product works in training mode before reporting for real in operations mode.

---

## Epic 42 — Train on the product before I report for real

**As a** unit reporter, **I want** to practise reporting in a training mode that publishes nothing, **so that** I learn how the product works before I use it to report my unit's real status.

**Problem**
A reporter who has never used the product learns it on real reports. Each report they submit is published to every subscriber, and every version is kept for good. So a mistake they make while learning reaches commands and stays in the published dataset. The product owner asked for a way for reporters to train before the product is used in operations.

**Output**
- The product has two modes, training mode and operations mode. Operations mode is real reporting, as the rest of this spec describes.
- In training mode, the reporter uses the product as in operations mode, to learn how it works. The product keeps what they record and submit in the training dataset, which is separate from the private and published datasets. It never publishes this to the published dataset, so no command or other subscriber receives it.
- The training dataset persists. Several reporters can train at the same time. In training mode, each sees what the others recorded and submitted there.
- Operations mode doesn't offer what is in the training dataset. Training mode doesn't offer what is in the private and published datasets.
- Any reporter changes between training mode and operations mode themselves, whenever they choose. The product calls training mode "Training / Evaluation" in its mode selector.
- Before the change, a confirmation window names the mode they are about to enter. Confirming makes the change. Cancel closes the window and leaves them in the mode they were in. Clicking outside the window doesn't close it. Nothing else the product shows during the change can stop it or stay open.

**User outcome**
A new reporter practises recording and submitting reports in training mode before their first real report. So when they report for real, they already know how the product works.

**Impact**
Units that join the product report correctly from their first real report, so subscribers don't receive the mistakes of reporters learning the product.

**Validation signal**

**42.V1 · Outcome reached**
- **Given** The training dataset, which records who recorded and submitted each training report (see case 42.1), and reporters at units named by the product owner who began reporting through the product during the sample period
- **When** Over the sample period, we check whether each of them recorded or submitted a report in training mode before their first report in operations mode, and ask them whether they knew how to report when they first reported for real
- **Then** They trained in training mode first, and say they knew how to report when they first reported for real
- **If not** Ask them what stopped them training, or what training mode didn't teach them, and ask the product owner whether Epic 42 should stay

Tested by discovery items: none. The product owner asked for training mode, and it was in use before this epic was written. So 42.V1 measures the outcome directly, without a baseline.

**Test cases**

**42.1 · Success · A training report stays in the training dataset**
- **Given** A reporter in training mode on Unit A's page, and every required report field filled in for System 1
- **When** They record a status change for System 1 to NMC and submit its report
- **Then** The report is in the training dataset, with the reporter as status changed by and submitted by. It is not in the private or published dataset, and System 1's reported status in the published dataset is unchanged

**42.2 · Success · Reporters in training mode share drafts**
- **Given** Reporter 1 and Reporter 2 are both in training mode, and Reporter 1 has recorded a status change for System 1 of Unit A
- **When** Reporter 2 opens Unit A's page in training mode, once while Reporter 1 is still working and once after Reporter 1 has signed out
- **Then** Both times Reporter 2 sees Reporter 1's draft for System 1

**42.3 · Success · An operations report stays out of the training dataset**
- **Given** A reporter in operations mode on Unit A's page, and every required report field filled in for System 1
- **When** They record a status change for System 1 to NMC and submit its report
- **Then** The report is in the private and published datasets, as Epic 1, *Report once, reach every subscriber*, says, and not in the training dataset

**42.4 · Failure · A training draft can't be submitted in operations mode**
- **Given** A reporter has a draft for System 1 of Unit A in training mode
- **When** They open Unit A's page in operations mode
- **Then** The training draft is not offered there, so it can't be submitted to the published dataset

**42.5 · Empty · Training mode shows none of the unit's real reports**
- **Given** The training dataset holds nothing for Unit A, and Unit A has published reports in operations mode
- **When** A reporter opens Unit A's page in training mode
- **Then** No drafts or reports are offered, and none of Unit A's published reports appear

**42.6 · In progress · A training draft survives signing out**
- **Given** A reporter has recorded a status change for System 1 of Unit A in training mode and not submitted its draft
- **When** They sign out, sign back in and open Unit A's page in training mode
- **Then** The draft is still there, unsubmitted, and nothing for it is in the private or published dataset

**42.7 · Reverted · Switching back to operations mode hides training reports**
- **Given** A reporter has submitted reports for Unit A in training mode
- **When** They return to operations mode and open Unit A's page, then open it again in training mode
- **Then** In operations mode they see only Unit A's operations drafts and published reports. Back in training mode, their training reports are still there

**42.8 · Success · A confirmed mode change takes effect**
- **Given** A reporter on Unit A's page, in operations mode or in training mode (one case each)
- **When** They change to the other mode and confirm, then change back and confirm
- **Then** Each time, a confirmation window names the mode they are about to enter, and the change takes effect: the product is in the mode they chose and shows Unit A's page in it. No window is left open that they can't close

**42.9 · Reverted · A cancelled mode change keeps the mode**
- **Given** A reporter on Unit A's page, in operations mode or in training mode (one case each)
- **When** They start to change to the other mode, click outside the confirmation window, then choose Cancel
- **Then** Clicking outside leaves the window open. Cancel closes it, and the product stays in the mode they were in, on Unit A's page

---

# Reporting a status change

The unit reporter records a status change and holds it as a draft until it is confirmed. The reporter submits it once to every subscriber and reports several changes from one incident together. If a report was wrong, the reporter corrects it. The reporter also drafts an email from it for a stakeholder who still wants one. For some units, the reporter sees the status their job aid gives.

---

## Epic 10 — Record a status change

**As a** unit reporter, **I want** to record a status change by choosing its reportable, new status and time of incident from only the valid options, **so that** every status change I record is valid for that reportable.

**Problem**
Today a reporter can send a status that a reportable doesn't have, or a time of incident that cannot be right. Nobody notices until someone reads the report. A status change cannot be edited once it is recorded. So to fix a mistake that gets through, the reporter must record a new status change. Once invalidation is delivered, they must also invalidate the wrong report (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md). We believe this, but haven't confirmed it with users.

**Output**
- On the unit page, the reporter selects a reportable, then its new status, then the time of incident.
- Only the statuses that reportable allows are presented. The time of incident starts empty, must be chosen before the status change can be recorded, and cannot be in the future.
- Wherever the reporter records a status change or submits a report, one at a time or several in one go, the form shows this under the time of incident: "Commands see the status with the latest time of incident. Earlier reports are kept as history." It shows whatever time of incident is chosen. Nothing interrupts recording or submitting when the reportable already has a report with a later time of incident. A field the reporter can't change, such as a draft's reportable, status and time of incident, isn't marked as required.
- The status change takes the reportable's classification (see Epic 9, *Show each reportable only to people cleared for it*).
- Recording a status change drafts a report (see Epic 7, *Hold a status change until it's confirmed*), unless the reporter records it and submits its report in one go (see Epic 28, *Report an incident's status changes together*).
- Only a user with unit permission for the unit may record a status change (see Epic 6, *Change only the units I have permission for*).

**User outcome**
The reporter records a valid status change the first time, instead of recording another one to fix a mistake.

**Impact**
Subscribers never see a status a reportable cannot have, or a time of incident in the future.

**Validation signal**

**10.V1 · Outcome reached**
- **Given** The product's data
- **When** After launch, over the sample period, we count the published reports that were later replaced or invalidated (see Epic 11). A report counts as replaced if a later report for the same reportable and time of incident replaced it. We work out their share of all published reports
- **Then** The share is no higher than the target the product team sets
- **If not** Read the replaced and invalidated reports to find which mistakes still get through. Add an epic to the roadmap for them

Tested by a discovery item in discovery.md: Item 3, *Does the time of incident matter to the commands and other subscribers?* (A61, *commands need the current status, not the time of incident*, and A53, *the late reports are the ones commands need*). Epic 10 is delivered, so it has no *Problem is real* item. 10.V1 measures what reporters do directly.

**Test cases**

**10.1 · Success · Record a status change in the past**
- **Given** Unit A, System 1 at FMC
- **When** The reporter selects System 1, chooses NMC and a time of incident in the past, and records the status change
- **Then** The status change is recorded with System 1's classification, and a draft is made

**10.2 · Failure · A time of incident in the future is refused**
- **Given** The time of incident is later than now
- **When** The reporter records the status change
- **Then** Recording is refused with a message that the time of incident cannot be in the future. No draft is made

**10.3 · Empty · A unit with no reportables offers nothing to record**
- **Given** Unit A has no reportables
- **When** The reporter opens Unit A's page
- **Then** No reportables are listed, and no status change can be recorded

**10.4 · In progress · Only the reportable's allowed status levels are offered**
- **Given** System 2 allows FMC and NMC but no PMC, and the reporter has selected System 2
- **When** They choose the status
- **Then** Only FMC and NMC are presented

**10.5 · Success · An earlier time of incident is accepted without interruption**
- **Given** System 1 of Unit A has a published report at NMC with a time of incident of 10:00
- **When** The reporter records System 1 at PMC with a time of incident of 09:00 and submits its report, on its own or in one go (one case each)
- **Then** Nothing interrupts recording or submitting. The PMC report is published, and System 1's reported status stays NMC

**10.6 · In progress · The form explains that the latest time of incident wins**
- **Given** The reporter has opened the form to record a status change, to submit a draft's report, or to record and submit in one go (one case each)
- **When** The form is shown
- **Then** "Commands see the status with the latest time of incident. Earlier reports are kept as history." shows under the time of incident. On the form to submit a draft's report, the reportable, status and time of incident show read-only, and none of them is marked as required

---

## Epic 7 — Hold a status change until it's confirmed

**As a** unit reporter, **I want** each status change I record to wait as a draft until I'm sure it's real before I submit it, **so that** the commands aren't flooded with false positives.

**Problem**
If reporters report every change the moment it happens, the commands get flooded with changes that turn out to be false positives. But if reporters wait too long, they risk missing the timing standard of the command with tactical control. At its strictest, that standard is about 5 minutes. The reporter has no place to hold a change while they confirm it.

**Output**
- Recording a status change (see Epic 10, *Record a status change*) drafts a report. Nothing is published until the reporter submits the draft (see Epic 1, *Report once, reach every subscriber*). Instead, a reporter may record several status changes and submit their reports in one go. This path never makes a draft (see Epic 28, *Report an incident's status changes together*).
- The reporter fills in the report fields while they wait.
- The draft's reportable, status and time of incident come from the status change, and the reporter cannot edit them. The form to submit the draft shows all three. To change them, the reporter dismisses the draft and records a new status change.
- If the change turns out to be a false positive, the reporter dismisses the draft and nothing is sent.
- Dismissing a draft is a soft delete. We don't delete government data, so the draft stays in the private dataset as it was, marked dismissed. This lets us count the false positives stopped before publishing. A dismissed draft is never published, so watch officers and other subscribers never see it.
- To dismiss a draft, the reporter must give a dismissal reason and set the dismissal's classification. Both are required. The classification starts unmarked. It can be no higher than the reporter is allowed to see (see Epic 9, *Show each reportable only to people cleared for it*). The product records who dismissed the draft and when.
- The reporter also chooses whether to revert the status. The choice is required and starts at No. With Yes, the dismissed status change no longer counts toward the reportable's working status. The working status then comes from the latest remaining status change, whether its report is a draft or submitted. With No, the dismissed status change still counts, so the working status stays the same. This lets a reporter fix a wrong working status without sending a report. They record the right status, then dismiss the draft with No. Dismissing never changes the reported status.
- The reporter may select several drafts and dismiss them at once. The dismissal reason, the classification and the choice to revert apply to each.
- On the unit page, a dismissed draft moves from the drafts to the Dismissed tab, most recently dismissed first. This lets the unit's reporters see what was dismissed. Each dismissed draft shows the dismissal's *Classification*, the reportable's *Name*, and the *Status* and *Time of Incident* of its status change. It also shows the *Dismissal Reason*, *Dismissed At* and *Dismissed By*.
- Only a user with unit permission for the unit may submit or dismiss a draft (see Epic 6, *Change only the units I have permission for*).

**User outcome**
The reporter holds each change until they have confirmed it, and submits only the ones that are real.

**Impact**
The commands get fewer false alarms, so they can trust and act on each report they receive.

**Validation signal**

**7.V1 · Outcome reached**
- **Given** The product's data, and reporters
- **When** After launch, over the sample period, we count the dismissed drafts (see case 7.7). We also count the published reports that reporters say were false positives
- **Then** Drafts are dismissed. The share of published reports that were false positives is no higher than the target the product team sets
- **If not** Ask reporters why false positives still get submitted, and add an epic to the roadmap for what they need

**7.V2 · Outcome reached**
- **Given** The product owner gives each reportable's timing standard. The units' records give the share of calls to the command with tactical control that missed it before launch
- **When** After launch, over the sample period, we compare the time of each call with the time of incident of its status change. The call times come from the units' records
- **Then** The share of calls that miss their timing standard is no larger than before launch
- **If not** Ask reporters whether drafts make them wait too long, and rescore Epic 17, *See how long a draft has been waiting*

Epic 7 is delivered, so it has no *Problem is real* item. 7.V1 measures what reporters do directly.

**Test cases**

**7.1 · Success · Recording a status change makes a draft, not a report**
- **Given** Unit A, System 1 at FMC
- **When** The reporter records a status change of System 1 to NMC
- **Then** A draft holds the change with its reportable, status and time of incident. Nothing is published

**7.2 · Reverted · A dismissed draft is never published**
- **Given** A draft sets System 1 to NMC, and System 1 recovers before the draft is submitted
- **When** The reporter dismisses the draft
- **Then** Nothing is published, and no subscriber ever sees the change

**7.3 · In progress · A draft survives leaving the page**
- **Given** A draft is waiting to be submitted
- **When** The reporter leaves the page and comes back
- **Then** The draft is still there and unpublished

**7.4 · In progress · A second status change makes a second draft**
- **Given** A draft for System 1 is waiting
- **When** The reporter records a status change for System 2
- **Then** A second draft is made. Each is submitted or dismissed on its own

**7.5 · Failure · A draft's reportable, status and time of incident are locked**
- **Given** A draft for a status change of System 1 to NMC
- **When** The reporter tries to change its reportable, status or time of incident (one case each)
- **Then** The field cannot be edited

**7.6 · Empty · No drafts waiting**
- **Given** Every draft of Unit A has been submitted or dismissed
- **When** The reporter opens Unit A's page
- **Then** The page says no drafts are waiting

**7.7 · Success · A dismissed draft moves to the Dismissed tab**
- **Given** A draft sets System 1 of Unit A to NMC
- **When** The reporter dismisses it with a dismissal reason and a classification
- **Then** The draft stays in the private dataset as it was, marked dismissed. It moves from Unit A's drafts to its Dismissed tab, and nothing is published

**7.8 · Success · The Dismissed tab lists dismissed drafts, newest first**
- **Given** The reporter dismissed a draft for System 1 of Unit A, then a draft for System 2
- **When** They open Unit A's Dismissed tab
- **Then** Both drafts are listed, System 2's first. Each shows its classification, reportable, status, time of incident, dismissal reason, when it was dismissed and who dismissed it. Neither is in the published dataset

**7.9 · Failure · Dismissing refused without a reason or classification**
- **Given** A draft for System 1 of Unit A
- **When** The reporter dismisses it with the dismissal reason empty, or with the classification left unmarked (one case each)
- **Then** Dismissing is refused, and the draft stays in Unit A's drafts, not on its Dismissed tab

**7.10 · Failure · An allied reporter's dismissal classification is capped at REL TO FVEY**
- **Given** A reporter from an allied stakeholder is cleared for REL TO FVEY only and has unit permission for Unit A. Unit A's System 1 is SECRET with the REL TO FVEY caveat, and has a draft
- **When** They dismiss the draft
- **Then** The dismissal's classification can be set no higher than SECRET with the REL TO FVEY caveat

**7.11 · Reverted · Dismissing with a revert restores the working status**
- **Given** System 1 of Unit A has a reported status of FMC, and a draft sets it to NMC, so its working status is NMC
- **When** The reporter dismisses the draft with a revert
- **Then** System 1's working status and reported status are both FMC

**7.12 · Success · Dismissing without a revert keeps the working status**
- **Given** System 1 of Unit A has a reported status of FMC, and a draft sets it to NMC, so its working status is NMC
- **When** The reporter dismisses the draft without a revert
- **Then** System 1's working status stays NMC and its reported status stays FMC. Nothing is published

**7.13 · Reverted · Reverting one of two waiting drafts leaves the other's status**
- **Given** System 1 of Unit A has a reported status of FMC. The reporter records a status change to NMC, then one to PMC with a later time of incident, and both drafts wait
- **When** The reporter dismisses the NMC draft or the PMC draft with a revert (one case each)
- **Then** System 1's working status is that of the draft still waiting: PMC, or NMC. Its reported status stays FMC

**7.14 · Reverted · Reverting a recovery draft keeps the reported NMC**
- **Given** System 1 of Unit A has a reported status of NMC, and a draft sets it to FMC
- **When** The reporter dismisses the draft with a revert
- **Then** System 1's working status and reported status are both NMC

**7.15 · Success · Several drafts dismissed at once**
- **Given** Unit A has drafts for System 1 and System 2
- **When** The reporter selects both and dismisses them with one dismissal reason and one classification
- **Then** Both drafts move to the Dismissed tab, each with that dismissal reason and classification

---

## Epic 1 — Report once, reach every subscriber

**As a** unit reporter, **I want** to submit each report once, **so that** every command and stakeholder that reads the published dataset gets the same report without me sending it again.

**Problem**
Today the reporter calls the command with tactical control of the unit to meet the timing standard. At its strictest, the standard is about 5 minutes. They may then send the same status again to that command and to each other stakeholder, such as HQ. Each copy goes in its own format, by email, chat or phone. Every copy takes them away from the incident, and the copies can disagree with each other.

**Output**
- The reporter submits a draft (see Epic 7, *Hold a status change until it's confirmed*). Every required report field must be filled in before it can be submitted. The ETRO is required only when the new status is not FMC. At FMC the ETRO field isn't shown. Optional fields may be left empty.
- On submission in operations mode, the report is saved in the private dataset, published once to the published dataset, and carried across the diode to the TOP SECRET network. The reporter never addresses it to anyone.
- Only a user with unit permission for the unit may submit (see Epic 6, *Change only the units I have permission for*).

**User outcome**
After calling the command with tactical control, the reporter submits one report and returns to the incident. They stop re-typing the same status into other channels.

**Impact**
Every subscriber acts on the same, consistent picture of unit capability. Reporting also takes fewer operator hours.

**Validation signal**

**1.V1 · Outcome reached**
- **Given** The recipients and channels from Item 6, *Do reporters send the same status more than once?*
- **When** After launch, we shadow reporters at the same units. We also ask subscribers how much status still reaches them by email, chat or phone
- **Then** Apart from the call to the command with tactical control, reporters submit once. They send no copy of the report through a side channel
- **If not** Ask reporters who they still send copies to and why, and add an epic to the roadmap

**1.V2 · Outcome reached**
- **Given** The times from Item 6
- **When** After launch, over the sample period, we compare each report's submission time with its time of incident
- **Then** The time from incident to submission is shorter than the baseline time to the last copy
- **If not** Shadow reporters again to find what still takes the time

**1.V3 · A37, *stakeholders stop asking for their own copy***
- **Given** The stakeholders who got copies in Item 6, and the owners of every system and product that reads the published dataset
- **When** After launch, over the sample period, we ask each of them that reads the published dataset one question. Do they, or the people using their system, still ask units for their own copy?
- **Then** None does. Close A37 as confirmed
- **If not** Close A37 as disproved, and rewrite Epic 1's user outcome with the product owner

Tested by a discovery item in discovery.md: Item 6 (Problem is real). We keep Item 6 even though Epic 1 is delivered. We keep it because its baseline is the evidence leadership needs that the product changed reporting.

**Test cases**

**1.1 · Success · A submitted report appears in the published dataset once**
- **Given** A draft for a status change of System 1 of Unit A to NMC, with every required report field filled in
- **When** The reporter submits
- **Then** The report appears in the published dataset once, with the reportable, status and time of incident from the status change, its report fields and the submission time

**1.2 · Success · A report reaches TOP SECRET subscribers through the diode**
- **Given** Unit A has submitted a report
- **When** A subscriber on the TOP SECRET network reads the dataset
- **Then** The report arrives through the diode with the same content as on SECRET

**1.3 · Failure · Submission blocked while a required field is missing**
- **Given** A draft for a status change to NMC is missing the status reason, mission impact, actions taken, ETRO or classification (one case each)
- **When** The reporter submits
- **Then** Submission is blocked and the missing field is named. Nothing is published

**1.4 · In progress · Only the submitted draft is published**
- **Given** Unit A has drafts for System 1 and System 2
- **When** The reporter submits only the System 1 draft
- **Then** Only the System 1 report is published. The System 2 draft stays unpublished

**1.5 · Empty · No drafts to submit**
- **Given** Unit A has no drafts
- **When** The reporter opens Unit A's page
- **Then** The page says there are no drafts, and nothing can be submitted

**1.6 · Success · An optional field may be left empty**
- **Given** A draft has every required report field filled in and an optional report field left empty
- **When** The reporter submits
- **Then** The report is published with the optional field empty

**1.7 · Success · No ETRO field at FMC**
- **Given** A draft for a status change of System 1 to FMC, with every required report field filled in
- **When** The reporter opens the draft, then submits it
- **Then** No ETRO field is shown, and the report is published with the ETRO empty

**1.8 · Success · Each published version carries one of three report states**
- **Given** Unit A has submitted one draft, submitted several drafts at once, recorded and submitted several status changes in one go, and corrected a published report (one case each)
- **When** A subscriber reads the published reports
- **Then** Each version's report state is initial, submitted or submitted quick report, and no other value

---

## Epic 8 — Correct a report I got wrong

**As a** unit reporter, **I want** to correct a report I submitted with a mistake in it, **so that** subscribers act on the right information and can see what was corrected.

**Problem**
Today a wrong report can only be fixed with another email or call. Subscribers may miss the fix, or not know which version is right. We believe this, but haven't confirmed it with users.

**Output**
- The reporter edits a published report directly and can correct every report field. The reporter cannot edit the reportable, status or time of incident, because they belong to the status change.
- If the status is wrong, the reporter records the right status change with the same time of incident (see Epic 10, *Record a status change*) and submits its report. That report then gives the reported status, because its status change was recorded later. This doesn't fix a wrong reportable, or a time of incident later than the real one. Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md, covers invalidating the wrong report.
- Submitting the edit publishes a new version of the report (see Epic 1, *Report once, reach every subscriber*). The product keeps the earlier version, and every version stays attached to the same status change. Nothing is ever changed or hidden. So the mistake stays visible next to its fix, and operators cannot cover a mistake.
- Each reportable's reported status comes from the latest version of its report. Latest means the one with the latest time of incident. If times of incident match, it means the one whose status change was recorded latest. It doesn't matter which report was submitted first. So a fix replaces the mistake.
- On Warp Core Secret and Warp Core Top Secret, the OPSCAP dashboard's list of reports shows each published report once, at its latest version. So a reader there sees the correction instead of the mistake.
- Only a user with unit permission for the unit may correct its reports (see Epic 6, *Change only the units I have permission for*).

**User outcome**
The reporter fixes a wrong report in the product instead of sending follow-up messages.

**Impact**
Subscribers quickly get a correct picture of capability, and every mistake and its fix stay on the record.

**Validation signal**

**8.V1 · Outcome reached**
- **Given** The product's data, and subscribers
- **When** After launch, over the sample period, we count the corrections in the product. We also ask subscribers about follow-up messages that correct a report
- **Then** Reporters correct reports in the product, and subscribers get no follow-up messages correcting one
- **If not** Ask reporters why they still send them, and add an epic to the roadmap for it

Epic 8 is delivered, so it has no *Problem is real* item. 8.V1 measures what reporters do directly.

**Test cases**

**8.1 · Success · A correction publishes a new version and keeps the old**
- **Given** Unit A published a report for System 1 with the wrong mission impact
- **When** The reporter edits the mission impact and submits
- **Then** A new version is published with the right mission impact. The earlier version is kept, both are attached to System 1's status change, and subscribers see the new version as the latest

**8.2 · Failure · A correction blocked while a required field is cleared**
- **Given** The reporter clears a required report field while correcting a published report
- **When** They submit
- **Then** Submission is blocked and the missing field is named. No new version is published

**8.3 · Success · Every version of a twice-corrected report is kept**
- **Given** A report has been corrected twice
- **When** Its versions are viewed
- **Then** All three versions are kept in order under the same status change, and subscribers see the latest

**8.4 · Empty · No published report to correct**
- **Given** Unit A has no published reports
- **When** The reporter opens Unit A's page
- **Then** There is no published report to correct

**8.5 · In progress · Subscribers see the last submitted version during a correction**
- **Given** The reporter has started correcting a published report but not submitted
- **When** A subscriber reads the published dataset
- **Then** They still see the latest submitted version

**8.6 · Reverted · A cancelled correction saves nothing**
- **Given** The reporter has started correcting a published report
- **When** They cancel
- **Then** No new version is saved, and the report is unchanged

**8.7 · Failure · A correction cannot change the reportable, status or time of incident**
- **Given** The reporter is correcting a published report
- **When** They try to change its reportable, status or time of incident (one case each)
- **Then** The field cannot be edited

**8.9 · Success · A late-submitted earlier report doesn't change the reported status**
- **Given** System 1's latest report is FMC. A report of NMC with an earlier time of incident is submitted after it
- **When** The reported status is worked out
- **Then** System 1's reported status stays FMC, because the FMC report has the later time of incident

**8.10 · Success · The status change recorded later gives the reported status**
- **Given** The reporter recorded a status change of System 1 of Unit A to FMC, then a second one to PMC with the same time of incident
- **When** They submit both reports, in the order recorded, in the reverse order, or together (one case each)
- **Then** System 1's reported status is PMC, on Unit A's page and in the published reportables. Both reports stay in the published reports

**8.11 · Success · The OPSCAP dashboard lists a corrected report once, at its latest version**
- **Given** Unit A published a report for System 1, and the reporter has corrected it twice
- **When** A reader opens the OPSCAP dashboard on Warp Core Secret or Warp Core Top Secret (one case each)
- **Then** Its list of reports shows the report once, at its third version, the latest

---

## Epic 28 — Report an incident's status changes together

**As a** unit reporter, **I want** to record and submit the status changes of one incident together, **so that** I report the incident in one pass instead of one reportable at a time.

**Problem**
One incident can change several reportables at once, often to the same status at the same time of incident. If the reporter records and submits each change on its own, they repeat the same choices for every reportable. They do this while they are still working the incident. The product owner confirmed that units report connected changes together (see A11, *each report holds one status change*).

**Output**
- On the unit page, the reporter may select several reportables and record one status and one time of incident for all of them. The page presents only the statuses that every selected reportable allows. Each reportable gets its own status change, with its own classification. Each change drafts its own report (see Epic 10, *Record a status change*, and Epic 7, *Hold a status change until it's confirmed*).
- The reporter may select several drafts, fill in the report fields once for all of them, and submit them at once. Every report gets the same report field values. Each is published as its own report (see Epic 1, *Report once, reach every subscriber*). The reports differ only in their reportable.
- The reporter may also select several reportables, then record their status changes and submit their reports in one go. They choose one status and one time of incident, and fill in the report fields once. The page presents only the statuses that every selected reportable allows. The time of incident cannot be in the future. Every required report field must be filled in. Each reportable gets its own status change, with its own classification, and its own report. Each report is published on its own with the same status, time of incident and report field values. No draft is ever made.
- The published dataset does not group the reports. Subscribers see each on its own (see Epic 19, *Link a status change to the change that caused it*).
- Only a user with unit permission for the unit may record or submit them (see Epic 6, *Change only the units I have permission for*).

**User outcome**
The reporter records and submits an incident's status changes in one pass, instead of repeating each one.

**Impact**
Reporters spend less of an incident on reporting, and every change from it reaches subscribers at about the same time.

**Validation signal**

**28.V1 · Outcome reached**
- **Given** Reporters, named by the product owner, at units whose incidents change several reportables
- **When** After launch, over the sample period, we ask them how they report an incident that changes several reportables, or we shadow them during an exercise
- **Then** They record and submit its changes together, not one at a time
- **If not** Ask them what stops them, and rewrite the epic

Discovery items in discovery.md test this: Item 60, *What is left when submitting in one go fails?* (A48). The product owner confirmed the problem when closing A11, so Epic 28 has no *Problem is real* item.

28.V1 confirmed: operators at one unit told the product owner they reported incidents across several reportables with these features.

**Test cases**

**28.1 · Success · Record one status change for several reportables**
- **Given** Unit A, System 1 and System 2 at FMC
- **When** The reporter selects both, chooses NMC and one time of incident in the past, and records
- **Then** Two status changes are recorded, each with its own reportable's classification, and each drafts its own report

**28.2 · Success · Submit several drafts at once**
- **Given** Unit A has drafts for System 1 and System 2
- **When** The reporter selects both, fills in every required report field once, and submits
- **Then** Each report appears in the published dataset once, on its own, with the same report field values. The two differ only in their reportable, and nothing groups them

**28.3 · Failure · Several status changes refused with a time of incident in the future**
- **Given** The reporter has selected System 1 and System 2, and the time of incident is later than now
- **When** They record
- **Then** Recording is refused with a message that the time of incident cannot be in the future. No draft is made for either

**28.4 · In progress · Only status levels every selected reportable allows are offered**
- **Given** System 1 allows FMC, PMC and NMC, System 2 allows FMC and NMC, and the reporter has selected both
- **When** They choose the status
- **Then** Only FMC and NMC are presented

**28.5 · Reverted · A deselected draft stays unpublished**
- **Given** The reporter has selected the drafts for System 1 and System 2
- **When** They deselect System 2's draft and submit
- **Then** Only the System 1 report is published. The System 2 draft stays unpublished

**28.6 · Empty · Nothing to record until a reportable is selected**
- **Given** The reporter has selected no reportables
- **When** They try to record a status change
- **Then** Nothing can be recorded until a reportable is selected

**28.7 · Failure · Several drafts blocked while the status reason is empty**
- **Given** The reporter has selected the drafts for System 1 and System 2 and left the status reason empty
- **When** They submit
- **Then** Submission is blocked and the status reason is named. Neither report is published

**28.8 · Success · Record and submit several status changes in one go**
- **Given** Unit A, System 1 and System 2 at FMC
- **When** The reporter selects both, chooses NMC and one time of incident in the past, fills in every required report field once, and records and submits in one go
- **Then** Two status changes are recorded, each with its own reportable's classification, and each report appears in the published dataset once, on its own, with the same status, time of incident and report field values. No draft is made

**28.9 · Failure · In one go blocked while the status reason is empty**
- **Given** The reporter has selected System 1 and System 2 to record and submit in one go, and left the status reason empty
- **When** They submit
- **Then** Submission is blocked and the status reason is named. Neither report is published

**28.10 · Failure · In one go refused with a time of incident in the future**
- **Given** The reporter has selected System 1 and System 2 to record and submit in one go, and the time of incident is later than now
- **When** They submit
- **Then** It is refused with a message that the time of incident cannot be in the future. Neither report is published

---

## Epic 43 — Send my report by email without retyping it

**As a** unit reporter, **I want** to draft an email from a submitted report, **so that** a stakeholder who still wants my unit's status by email gets the report's own words, and I don't have to type them again.

**Problem**
Some stakeholders still want a unit's status by email, as a situation, cause, action, impact and ETRO. Typing this out repeats what the submitted report already says. The reporter has to do it while still working the incident. A retyped email can also disagree with the report that subscribers read in the published dataset. We believe this, but haven't confirmed it with users.

**Output**
- The reporter opens the unit's history in the *Reported* tab (see Epic 5, *Look back at what was reported*), selects a submitted report and chooses *Draft Email*. The product opens a status email in a new Notepad, so the reporter can copy it into their own email. The product sends and publishes nothing.
- The Notepad is saved in the reporter's personal project and shared with no one, so only the reporter can see the status email.
- The status email uses the report's latest version, in these lines:

```
OVERALL REPORT CLASSIFICATION: (<the report's classification>)
Threat Determination: <threat determination>
Situation: <reportable> <status> at <the latest version's submission time>
Cause: <status reason>
Action: <actions taken>
Impact: <mission impact>
ETRO: <ETRO>
```

- The Threat Determination line appears only when the report has a threat determination. The ETRO line appears only when the report has an ETRO, so never at FMC.

- Each time is in UTC to the millisecond, such as 2026-09-25T21:57:02.301+00:00.
- Each time a reporter drafts a status email, the product records who drafted it, from which report, and when. This lets the product team find the reporters who use it and ask them about it. The record is never published.
- A dashboard in Quiver, Foundry's tool for analysis and dashboards, shows the product team the record by unit. It sits beside the product team's product portfolio dashboard. It lists each unit whose reporters have drafted a status email, with how many they drafted in the last 30 days and in total. Only the product team can open it.

**User outcome**
The reporter sends the drafted email to a stakeholder who wants one, instead of typing the report out again.

**Impact**
A stakeholder who still gets status by email reads the same words as the published report, so the two never disagree. Reporting also takes fewer operator hours.

**Validation signal**

**43.V1 · Outcome reached**
- **Given** The product's record of who drafted each status email and from which report (see case 43.6), its dashboard of each unit's count (see case 43.7), and the reporters the record names
- **When** Over the sample period, we count the status emails drafted. We ask each reporter who drafted one who they sent it to, whether they changed its text, and why that stakeholder doesn't read the published dataset
- **Then** Reporters send the status email as drafted, without retyping it. The people they send it to are the stakeholders who still want a copy, for Epic 1's case 1.V3, *stakeholders stop asking for their own copy*
- **If not** Ask the reporters what they change or type instead. Then rewrite the status email with the product owner, or ask the product owner whether Epic 43 should stay

Tested by discovery items: none. Epic 43 was in use before anyone measured its problem. So 43.V1 measures what reporters do directly, without a baseline.

**Test cases**

**43.1 · Success · A status email drafted from a report**
- **Given** Unit A published a report of System 1 at NMC, classified CUI, with a status reason, mission impact, actions taken, threat determination and ETRO
- **When** The reporter drafts an email from it
- **Then** Notepad opens with the status email: the report's classification in brackets, then the threat determination, then System 1 at NMC at the report's submission time, then the status reason as the cause, the actions taken as the action, the mission impact as the impact, and the ETRO, each time in UTC to the millisecond

**43.2 · Success · A status email takes the corrected version**
- **Given** A report of System 1 of Unit A has been corrected
- **When** The reporter drafts an email from it
- **Then** The status email takes the correction's report fields, and its situation gives the correction's submission time

**43.3 · Failure · No status email from a draft**
- **Given** Unit A has a draft for System 1 that has not been submitted
- **When** The reporter looks for a way to draft an email from it
- **Then** None is offered, because only a submitted report has a status email

**43.4 · Empty · No status email without a report**
- **Given** Unit B has never submitted a report
- **When** The reporter opens Unit B's history
- **Then** There is no report to draft an email from

**43.5 · In progress · Drafting a status email sends and publishes nothing**
- **Given** The reporter has drafted an email from a report of System 1, and Notepad is still open
- **When** A subscriber reads the published dataset
- **Then** Nothing has been sent or published, and the report is unchanged

**43.6 · Success · Each drafted status email is recorded**
- **Given** User 1 drafts an email from a report of System 1 of Unit A
- **When** The product team reads the product's record of status emails
- **Then** It holds User 1, the report and the time they drafted it. Nothing about it is in the published dataset

**43.7 · Success · The status email dashboard counts emails by unit**
- **Given** Reporters of Unit A drafted 2 status emails 10 days ago and 1 status email 40 days ago, and nobody in Unit B has drafted one
- **When** The product team opens the status email dashboard
- **Then** It shows Unit A with 2 in the last 30 days and 3 in total, and doesn't list Unit B

**43.8 · Empty · A status email without a threat determination**
- **Given** Unit A published a report of System 1 at NMC with its threat determination left empty
- **When** The reporter drafts an email from it
- **Then** The status email has no Threat Determination line. The classification line is followed by the situation

**43.9 · Empty · A status email without an ETRO**
- **Given** Unit A published a report of System 1 at FMC, so it has no ETRO
- **When** The reporter drafts an email from it
- **Then** The status email has no ETRO line. It ends with the impact

**43.10 · Success · A status email is private to the reporter who drafted it**
- **Given** User 1, a reporter of Unit A, has drafted an email from a report of System 1
- **When** User 2, another reporter of Unit A, looks for the status email
- **Then** User 2 can't open it, because it is in User 1's personal project and shared with no one

---

## Epic 44 — See the status my job aid gives a reportable

**As a** unit reporter, **I want** the product to work out the status my unit's job aid gives a reportable from the latest statuses of its systems, **so that** I report the right status without working it out by hand, and still decide what to report.

**Problem**
For some units, a reportable's status depends on the statuses of several systems. Some of these systems are reportables and some are not. The unit's job aid says which status level each combination gives. Without help, the reporter works out the status from the job aid by hand while working the incident. They can then report a level the job aid wouldn't give. But the rules can't decide alone, because mission conditions change and a job aid's rules may be out of date. So the reporter must keep the final say.

**Output**
- For some units, the product keeps each job aid's rules as data, as it keeps status levels. It keeps them only in Secret production. When a job aid changes, the product team changes the rules with Warp Core's data tools, without changing code.
- The reporter sets the status of a system that isn't a reportable on the unit page. The product saves this status in the private dataset and never publishes it. Every system always has a status, so the job aid always gives one.
- A system that is a reportable counts at its working status, so a status change counts even while its report is still a draft.
- When the reporter records a status change of a reportable with a job aid, the product shows its calculated status beside the status choice. The reporter chooses any status the reportable allows (see Epic 10, *Record a status change*).
- The product saves the calculated status with the status change in the private dataset, so statuses that differ from it can be counted. Only the status the reporter chose is published.
- Only a user with unit permission for the unit may set a system's status (see Epic 6, *Change only the units I have permission for*).

**User outcome**
The reporter reports the status their job aid gives without working it out by hand, and reports a different one only when mission conditions call for it.

**Impact**
Subscribers get the status the unit's own rules give, with fewer mistakes. The reporter's judgement still decides, so the status stays right when conditions or rules change. This is also the first step toward drafting a reportable's status from its systems' own statuses, so the reporter only approves it (see Epic 20, *Get a draft from a system's own status*, in backlog.md).

**Validation signal**

**44.V1 · Outcome reached**
- **Given** The product's data: each status change of a reportable with a job aid, with its calculated status beside it (see case 44.2)
- **When** After launch, over the sample period, we count the status changes that differ from their calculated status. We ask their reporters why
- **Then** The share that differs is no larger than the target the product team sets. Each difference was the reporter's judgement of mission conditions, not a rule that was out of date
- **If not** Where a rule was out of date, change it with the unit. If reporters rarely report the calculated status for another reason, ask them why. Then ask the product owner whether the epic should stay

Epic 44 is delivered, so it has no *Problem is real* item, and 44.V1 measures what reporters do directly.

**Test cases**

**44.1 · Success · The job aid's calculated status is shown beside the choice**
- **Given** Unit A's job aid gives System 3 NMC when System 1 is NMC. System 1 is a reportable, System 4 is not, and both are FMC
- **When** The reporter records a status change of System 1 to NMC, then starts recording a status change of System 3
- **Then** NMC is shown beside the status choice as System 3's calculated status, and every status System 3 allows is offered

**44.2 · Success · The reporter may choose a status other than the calculated one**
- **Given** System 3's calculated status is NMC
- **When** The reporter chooses PMC and records the status change
- **Then** The status change is recorded at PMC, with NMC saved beside it in the private dataset. Once its report is submitted, only PMC is published

**44.3 · Failure · Setting a monitored system refused without unit permission**
- **Given** A user without unit permission for Unit A
- **When** They try to set System 4's status
- **Then** It is refused, and System 3's calculated status is unchanged

**44.4 · Empty · No calculated status without a job aid**
- **Given** System 2 of Unit A has no job aid
- **When** The reporter records a status change of System 2
- **Then** No calculated status is shown, and the reporter chooses its status as in Epic 10

**44.5 · In progress · The calculated status counts waiting drafts**
- **Given** The status change of System 1 to NMC is still a draft
- **When** The reporter starts recording a status change of System 3
- **Then** Its calculated status already counts System 1 at NMC

**44.6 · Success · Setting a monitored system changes the calculated status**
- **Given** Unit A's job aid gives System 3 PMC when System 4 alone is NMC, and System 4 is FMC
- **When** The reporter sets System 4 to NMC on Unit A's page
- **Then** System 4's status is saved in the private dataset and not published, and System 3's calculated status is PMC

**44.7 · Reverted · Setting a monitored system back restores the calculated status**
- **Given** System 4 was set to NMC, so System 3's calculated status is PMC
- **When** The reporter sets System 4 back to FMC
- **Then** System 3's calculated status returns to FMC, and nothing about System 4 is published

---

# Who may change and see a unit's data

Unit permission decides who may change a unit's data. Classification decides who may see each reportable.

---

## Epic 6 — Change only the units I have permission for

**As a** unit reporter, **I want** to change the data of exactly the units I have permission for, **so that** I can act for each of my units and nobody without permission can change a unit's status.

**Problem**
If anyone who can see a unit's status could also change it, subscribers could not trust that a report came from someone allowed to make it. Some people act for several units and need to change each of them, while others act for none. We believe subscribers need this trust, but haven't confirmed it with users.

**Output**
- On each unit page, the product asks the shared identity service whether the user has unit permission. The answer decides whether the product offers the UI to change data. The product keeps no permissions of its own.
- On a unit page where the user lacks unit permission, the data is read-only and the product does not offer the UI to change data. The page's title ends "(View Only)". A banner tells the user they may not change this unit's data, and that its unit administrators can give them unit permission. A page where the user has unit permission shows neither the title ending nor the banner.
- Each time a user makes a change, the product asks the identity service again before it saves anything. This covers recording a status change, dismissing a draft, submitting a report and correcting a published report. The product refuses any change the user has no unit permission for. It refuses the change even when it reaches the product without the unit page offering the UI to change data.
- If the identity service cannot be reached, the product refuses every change. Users can still read the data.
- The product records each allowed change with who made it and when. It also records each change refused because the identity service could not be reached, with its unit, user and time.

**User outcome**
Users act for each of their units without asking someone else to do it. On other units' pages they read the data and cannot change it by mistake.

**Impact**
Subscribers can trust every report in the published dataset, because each one was made by someone permitted for that unit.

**Validation signal**

**6.V1 · Outcome reached**
- **Given** The users with unit permission, from the shared identity service
- **When** After launch, over the sample period, we count the reports disowned as made without permission. We also ask those users whether they needed help to change any of their units
- **Then** No report is disowned, and no user needed help
- **If not** Ask the users what stopped them, and add an epic to the roadmap for it

**6.V2 · A9, *refusing changes during an identity outage is acceptable***
- **Given** The changes refused because the identity service could not be reached (see case 6.5)
- **When** After launch, over the sample period, we compare when each refused report was refused with when it was finally submitted. We also ask its reporter whether they sent it by phone or email instead
- **Then** No refusal kept a report from subscribers for longer than the product owner accepts. No refusal made a reporter send a report by phone or email instead. Close A9 as confirmed
- **If not** Close A9 as disproved. Add an epic to the roadmap that lets reporters keep changing their units' data while the identity service cannot be reached

Epic 6 is delivered, so it has no *Problem is real* item. 6.V1 measures what users do directly.

**Test cases**

**6.1 · Success · Each allowed change is recorded with the user and when**
- **Given** The user has unit permission for Unit A and is on Unit A's page
- **When** They record a status change, dismiss a draft, submit or correct a published report (one case each)
- **Then** The action is allowed, and recorded with the user who made it and when they made it

**6.2 · Success · Every permitted unit offers the UI to change data**
- **Given** The user has unit permission for Units A and B
- **When** They open each unit's page
- **Then** Both pages offer the UI to change data. Neither page's title ends "(View Only)", and neither shows the view-only banner

**6.3 · Failure · Changes to a unit without permission are hidden and refused**
- **Given** The user has unit permission for Unit A only
- **When** They open Unit B's page, then send each change to Unit B's data anyway, without the page's UI (one case each)
- **Then** Unit B's page offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit B's data and that Unit B's unit administrators can give them unit permission. The product checks unit permission when each change is made and refuses it. Unit B's data is unchanged but still readable

**6.4 · Empty · A user with no unit permission sees only view-only pages**
- **Given** The user has no unit permission for any unit
- **When** They open any unit page
- **Then** The page is read-only and offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change the unit's data and that its unit administrators can give them unit permission

**6.5 · Failure · Refused while the identity service is unreachable**
- **Given** The identity service cannot be reached
- **When** The user tries to submit on Unit A's page
- **Then** The submission is refused with a message that permissions cannot be checked, and the refusal is recorded with Unit A, the user and the time. The draft is kept, and the data is still readable

**6.6 · In progress · Submission refused after permission is removed mid-draft**
- **Given** The user's unit permission for Unit A is removed while they have a draft open on Unit A's page
- **When** They submit
- **Then** The submission is refused. The draft is kept and nothing is published

**6.7 · Reverted · A unit becomes view-only once permission is removed**
- **Given** The user had unit permission for Unit A, and it has been removed
- **When** They open Unit A's page again
- **Then** The page is read-only and offers no UI to change data. Its title ends "(View Only)", and its banner says they may not change Unit A's data and that Unit A's unit administrators can give them unit permission

---

## Epic 9 — Show each reportable only to people cleared for it

**As a** unit reporter, **I want** each reportable, its status changes and its reports shown only to people cleared for its classification, **so that** I can report every reportable in the product without exposing any of them to people who must not see them.

**Problem**
A unit's reportables do not all have the same classification. Suppose the product showed every reportable to everyone who can see the unit. Then the reporter would have to keep the more restricted ones out of the product and report them some other way, or risk exposing them. We believe this, but haven't confirmed it with users.

**Output**
- Each reportable has a predefined classification, and its status changes have the same one. The reporter cannot change either.
- Each report has its own classification. The reporter sets it as one of the report fields. It may be lower than its reportable's classification (see Epic 29, *Default my report's classification to its reportable's*, in backlog.md). It can be no higher than the reporter is allowed to see, so every user allowed to see what the reporter sees can read it.
- The product shows a reportable, its status changes and its drafts only to users allowed to see the reportable's classification. It shows each report only to users allowed to see the report's classification. Both rules apply on unit pages, in the history and in the published dataset.

**User outcome**
The reporter reports every reportable through the product, including the restricted ones, and stops reporting those out of band.

**Impact**
Everyone cleared for a reportable gets the full picture from one place, and no reportable is exposed to someone not cleared for it.

**Validation signal**

**9.V1 · Outcome reached**
- **Given** The restricted reportables, from the product's data, and their reporters
- **When** After launch, over the sample period, we check which of them have reports in the product. We also ask their reporters whether they reported any outside it
- **Then** Every one is reported through the product, and none outside it
- **If not** Ask the reporters why, and add an epic to the roadmap for it

Epic 9 is delivered, so it has no *Problem is real* item. 9.V1 measures what reporters do directly. Item 31, *Do Warp Core markings hide a restricted reportable?*, is done. It found that they do. This is why allied stakeholders could not see 10 SOPS or 2 NWS (see Epic 33, *See 2 NWS's status now it is released to allies*).

**Test cases**

**9.1 · Success · A user cleared for a reportable's classification sees it**
- **Given** System 3 of Unit A has a more restricted classification, and the user is allowed to see it
- **When** They open Unit A's page or Unit A's history
- **Then** System 3 and its reports are shown

**9.2 · Failure · A reportable above the user's clearance is hidden everywhere**
- **Given** The user is not allowed to see System 3's classification, and System 3's reports have its classification
- **When** They open Unit A's page or Unit A's history, or read the published dataset (one case each)
- **Then** System 3, its status changes and its reports are not shown

**9.3 · Success · A lower-classified report shows its fields but not its reportable**
- **Given** A draft for System 3 has a report classification lower than System 3's
- **When** The reporter submits, and a user allowed to see only the report's classification reads the published dataset
- **Then** The report is published. The user sees its report fields but not System 3 or its status change

**9.4 · Failure · A reportable's classification cannot be edited on a draft**
- **Given** A draft for System 3
- **When** The reporter tries to change the classification of System 3 or of its status change
- **Then** It cannot be edited

**9.5 · Empty · A unit with nothing the user may see says so**
- **Given** The user is not allowed to see the classification of any of Unit A's reportables
- **When** They open Unit A's page
- **Then** The page says there is nothing on Unit A they are allowed to see

**9.6 · In progress · A draft above the user's clearance is hidden**
- **Given** A draft for System 3 is waiting, and a user with unit permission for Unit A is not allowed to see System 3's classification
- **When** They open Unit A's page
- **Then** The System 3 draft is not shown to them

**9.7 · Reverted · A reportable is hidden once clearance is removed**
- **Given** The user was allowed to see System 3's classification, and that has been removed
- **When** They open Unit A's page again
- **Then** System 3 and its reports are no longer shown

**9.8 · Success · An allied reporter publishes a REL TO FVEY report**
- **Given** A reporter from an allied stakeholder is cleared for REL TO FVEY only and has unit permission for Unit A. Unit A's System 1 is SECRET with the REL TO FVEY caveat
- **When** They record a status change of System 1, fill in every required report field and submit
- **Then** The report's classification can be set no higher than SECRET with the REL TO FVEY caveat. The report is published, and another user cleared for REL TO FVEY only sees its report fields, System 1 and its status change

---

## Epic 33 — See 2 NWS's status now it is released to allies

**As a** watch officer at an allied stakeholder, **I want** to see 2 NWS's status changes in the published dataset now that an order releases it to allies, **so that** I read its status in my own products like every other subscriber.

**Problem**
Every reportable of 10 SOPS and 2 NWS was classified SECRET with the NOFORN caveat. Their status changes carried the caveat too, so allied stakeholders reading the published dataset could not see them. Each report keeps the classification its reporter gave it. So where a reporter released a report, an allied stakeholder could read its fields. But they could not see which reportable had changed, its status level or the time of incident (see Epic 9, *Show each reportable only to people cleared for it*, whose case 9.3 shows a report classified lower than its reportable). An order now directs that 2 NWS be released to allies. 10 SOPS is not released and stays the only unit with the NOFORN caveat. 2 NWS cannot be released with no caveat. So the product team classifies it SECRET with the REL TO FVEY caveat. It did the same before for other units whose status changes allies could not see. The order covers every status change 2 NWS has recorded, including earlier ones. It does not cover their reports, which keep the classification each reporter gave them. Reporters cannot change a reportable's classification, so the product team has to.

**Output**
- The product team changes every reportable of 2 NWS from SECRET with the NOFORN caveat to SECRET with the REL TO FVEY caveat. This releases them to allied stakeholders. No other real unit's reportables change. 10 SOPS keeps the NOFORN caveat, and every other unit already has the REL TO FVEY caveat.
- The change is to the data only. The product team makes it with a custom Action, one of Warp Core's low-code tools. It runs it first on Secret staging and then in Secret production. Nothing in the product's code or screens changes, so no workflow changes.
- If the change goes wrong, the product team changes the same reportables back to SECRET with the NOFORN caveat. Their status changes take that classification with them.
- The product team changes the test squad's reportables the same way, so the test squad matches 2 NWS. Then a problem an allied stakeholder has with a unit's status can be replicated on the test squad. Nothing else about the test squad changes, so it stays open only to the product team and allied stakeholders never see it.
- A status change has its reportable's classification (see Epic 10, *Record a status change*). So every status change of those reportables takes the new classification, including those recorded before the change.
- Reports are untouched. Each keeps the classification its reporter gave it, and every version is unchanged. So an ally sees an earlier report's fields only if its reporter classified it with the REL TO FVEY caveat.
- Reporters set each new report's classification as before. An allied stakeholder sees a report's fields only when the report is classified SECRET with the REL TO FVEY caveat (see A44, *reporters drop the NOFORN caveat on 2 NWS's reports*).
- Each published report keeps both its own classification and its status change's classification. So we can count 2 NWS's reports that still carry the NOFORN caveat.

**User outcome**
The allied watch officer reads 2 NWS's status changes in their own products from the published dataset. Before, they got report text with no reportable, status level or time of incident.

**Impact**
Allied stakeholders act on the same reports as every other subscriber, so 2 NWS publishes once to them too.

**Validation signal**

**33.V1 · Outcome reached**
- **Given** Watch officers at the allied stakeholders who could not see 2 NWS's status changes, named by the product owner
- **When** Over the sample period after the change, we ask them how they got each of 2 NWS's status changes
- **Then** They read them in their own products from the published dataset
- **If not** Ask them what still stops them, and change the epic

**33.V2 · A44**
- **Given** 2 NWS's reports published since the change, from the product's data (see case 33.1)
- **When** Over the sample period, we count those whose report classification still carries the NOFORN caveat
- **Then** None does. Close A44 as confirmed
- **If not** Close A44 as disproved. Ask the product owner whether to start Epic 29, *Default my report's classification to its reportable's*, in backlog.md, sooner. Its default would start 2 NWS's new reports at their reportable's classification

Tested by discovery items: none. Item 57, *Does the order release what the two units reported before it?*, is done. Its answer: the order covers every status change, including earlier ones, and leaves reports as they are. This epic has no *Problem is real* item. Allied stakeholders could not see 10 SOPS's or 2 NWS's reportables or status changes, and the order to release 2 NWS confirms the problem for it. So 33.V1 measures the outcome directly, without a baseline.

**Test cases**

**33.1 · Success · A reportable released to FVEY is seen by allied users**
- **Given** Unit A's System 1 is classified SECRET with the NOFORN caveat, and the order names Unit A
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter records a status change of System 1 and submits its report classified SECRET with the REL TO FVEY caveat
- **Then** A user from an allied stakeholder reading the published dataset sees System 1, the status change and the report fields. The report is published with its own classification and its status change's

**33.3 · Failure · A NOFORN report on a released reportable hides its fields**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The reporter submits a report for System 1 classified SECRET with the NOFORN caveat, and a user from an allied stakeholder reads the published dataset
- **Then** They see System 1 and its status change, but not the report fields

**33.4 · In progress · A draft recorded before release takes the new classification**
- **Given** A draft for Unit A's System 1 was recorded before the change
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat, then the reporter submits the draft classified SECRET with the REL TO FVEY caveat
- **Then** Its status change takes the new classification, and a user from an allied stakeholder sees it and the report fields

**33.5 · Empty · A released reportable with no status changes shows nothing**
- **Given** Unit A's System 2 has never had a status change
- **When** The product team changes System 2 to SECRET with the REL TO FVEY caveat, and a user from an allied stakeholder reads the published dataset
- **Then** There is no status change or report of System 2 for them to see

**33.6 · Success · Release reclassifies earlier status changes, not their reports**
- **Given** Unit A's System 1 has status changes whose reports were published before the change, classified SECRET with the NOFORN caveat
- **When** The product team changes System 1 to SECRET with the REL TO FVEY caveat
- **Then** Every earlier status change of System 1 takes the new classification, so a user from an allied stakeholder sees System 1's reported status. Each report keeps its own classification and every version is unchanged, so they do not see those reports' fields

**33.7 · Success · The test squad's system is released alongside and stays closed**
- **Given** The test squad's System 9 is classified SECRET with the NOFORN caveat, and Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat
- **When** The product team changes System 9 to SECRET with the REL TO FVEY caveat
- **Then** System 9 and its status changes have the same classification as System 1, and the test squad is still open only to the product team

**33.8 · Success · Units the order doesn't name stay NOFORN**
- **Given** Unit B's System 3 is classified SECRET with the NOFORN caveat, and the order does not name Unit B
- **When** The product team changes Unit A's reportables to SECRET with the REL TO FVEY caveat
- **Then** System 3 and its status changes keep the NOFORN caveat, and a user from an allied stakeholder reading the published dataset sees neither System 3 nor its status changes

**33.9 · Reverted · Release undone restores NOFORN everywhere**
- **Given** Unit A's System 1 has been changed to SECRET with the REL TO FVEY caveat, and has status changes from before and after the change
- **When** The product team changes System 1 back to SECRET with the NOFORN caveat
- **Then** System 1 and every one of its status changes carry the NOFORN caveat again, so a user from an allied stakeholder sees neither. Each report keeps its own classification and every version is unchanged

---

# Looking back

Every published report, and every version of it, is kept, so what was reported and when can be reconstructed later.

---

## Epic 5 — Look back at what was reported

**As a** unit reporter, **I want** the full history of my unit's reports, **so that** when I take over a shift I know what the unit has already reported.

**Problem**
At shift handover, what the unit has reported lives in the outgoing reporter's inbox, chat and memory. The incoming reporter has to ask them or search for it. So they may report a change again, or not know a reportable's reported status. We believe this, but haven't confirmed it with users.

**Output**
- On the unit page, the *Reportable Events* panel has three tabs: *Unreported* for the unit's drafts, *Reported* for its history, and *Dismissed* for its dismissed drafts (see Epic 7, *Hold a status change until it's confirmed*). The panel marks the open tab, so the reporter can tell which one they are reading.
- The history lists every report, newest submission first. Each report shows its latest version, with its reportable, status, time of incident, report fields, reporter and submission time. The history names each value the same way a report's versions do (see Epic 12, *See every version of a report*). It labels the report's status *Status*, the status reason *Status Reason* and the user who changed the status *Status Changed By*. It labels the latest version's submitter *Submitted By* and that version's submission time *Updated At*. It labels the report's submission time *Originally Submitted At*.
- An invalidated report stays in the list, marked invalid (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md).
- Selecting a report shows every version of it (see Epic 12, *See every version of a report*).

**User outcome**
At handover, the incoming reporter reads what the unit has reported from its history, instead of asking the outgoing reporter or searching email and chat.

**Impact**
Each status change is reported once across shifts, so subscribers get neither repeats nor gaps at shift changes.

**Validation signal**

**5.V1 · Outcome reached**
- **Given** Shift handovers at several units named by the product owner
- **When** We shadow the handovers over the sample period
- **Then** Incoming reporters learn what was reported from the history, without asking the outgoing reporter or searching email and chat
- **If not** Ask them what they use instead, and why. Ask the product owner whether Epic 5 should stay

Tested by discovery items: none. Epic 5 was in use before anyone measured its problem. So 5.V1 measures handovers directly, without a baseline.

**Test cases**

**5.1 · Success · History lists every report, newest first**
- **Given** Unit A has submitted several reports
- **When** The reporter opens Unit A's history
- **Then** Every report is listed newest submission first, with reportable, status, time of incident, report fields, reporter and submission time

**5.2 · Success · A corrected report shows once, at its latest version**
- **Given** A reporter has corrected an earlier report
- **When** The history is viewed
- **Then** The report is listed once, showing its latest version, in the place its submission time gives it

**5.3 · Empty · History of a unit that never reported**
- **Given** Unit B has never reported
- **When** Its history is opened
- **Then** The page says there are no reports for Unit B

**5.4 · Failure · History that cannot load says so**
- **Given** Unit A's history cannot be loaded
- **When** The reporter opens it
- **Then** They are told it could not be loaded. Nothing is shown as if it were the full history

**5.5 · In progress · History shown as loading while it loads**
- **Given** Unit A's history is still loading
- **When** The reporter is waiting
- **Then** It is shown as loading, not as having no reports

**5.6 · Success · An invalidated report stays in the history, marked invalid**
- **Given** A reporter has invalidated one of Unit A's reports
- **When** The reporter opens Unit A's history
- **Then** The report is still listed, marked invalid

**5.7 · Success · History uses the same field labels as the published dataset**
- **Given** User 1 recorded a status change of System 1 of Unit A. User 2 submitted its report with a status reason, and User 3 later corrected it
- **When** The reporter opens Unit A's history
- **Then** The status reason shows under *Status Reason* and User 1 under *Status Changed By*, the same as in the published dataset. User 3 shows under *Submitted By*, the correction's submission time under *Updated At*, and User 2's under *Originally Submitted At*. The report's status shows under *Status*. No label reads *Status Changed Due To*, *Current As Of*, *Report Submitted By* or *Reported Status*

**5.8 · Success · The open history tab is marked**
- **Given** The reporter has Unit A's page open
- **When** They open the *Unreported*, *Reported* and *Dismissed* tabs in turn
- **Then** Each time, the tab they opened is marked as open and the other two are not

---

## Epic 12 — See every version of a report

**As a** unit reporter, **I want** to see every version of a report, **so that** when a command or HQ asks what my unit reported, I can tell them what each version said and when.

**Problem**
A unit's history shows each report as its latest version (see Epic 5, *Look back at what was reported*). A command or HQ asks the unit what it reported and when. Often they ask about a decision made on a version that was later corrected. The reporter has to search email and chat to find what the report said at the time. We believe this, but haven't confirmed it with users.

**Output**
- Selecting a report in a unit's history lists every version of it, newest submission first. Each version shows its report fields, reporter and submission time. As in the unit's history, each version labels its submitter *Submitted By* and its submission time *Updated At*. The report's status change labels the user who changed the status *Status Changed By*. The report's status and the status change's own status are both labelled *Status*. Each one appears with the report or status change it belongs to. They are kept apart because recording a status change doesn't report it.
- The latest version is marked as the one subscribers see. An invalidation shows as the latest version (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md).

**User outcome**
The reporter answers what the unit reported from the report's versions in the product, instead of searching email and chat.

**Impact**
Commands and HQ get an exact answer about what the unit reported at each point, so questions about what was known are settled from the record.

**Validation signal**

**12.V1 · Outcome reached**
- **Given** Reporters at several units named by the product owner
- **When** Over the sample period, we ask them how they answered each question about what their unit reported
- **Then** They answered from the product's versions, without searching email and chat
- **If not** Ask them what they used instead and why. Ask the product owner whether Epic 12 should stay, because subscribers have every version in the published dataset

Tested by discovery items: none. Epic 12 was in use before anyone measured its problem. So 12.V1 measures answers directly, without a baseline.

**Test cases**

**12.1 · Success · A report's versions are listed newest first**
- **Given** A report in Unit A's history has been corrected twice
- **When** The reporter selects it
- **Then** Three versions are listed newest submission first, each with its report fields, reporter and submission time, and the latest is marked as the one subscribers see

**12.2 · Success · The invalidation is listed as the latest version**
- **Given** A report in Unit A's history has been invalidated
- **When** The reporter selects it
- **Then** The invalidation is listed first, as the latest version, with every earlier version below it

**12.3 · Empty · An uncorrected report has one version**
- **Given** A report has never been corrected
- **When** The reporter selects it
- **Then** One version is listed, and the report says it has not been corrected

**12.4 · Failure · Versions that cannot load say so**
- **Given** A report's versions cannot be loaded
- **When** The reporter selects it
- **Then** They are told the versions could not be loaded. Nothing is shown as if the report had only one version

**12.5 · In progress · Versions shown as loading while they load**
- **Given** A report's versions are still loading
- **When** The reporter is waiting
- **Then** They are shown as loading

**12.6 · Success · Versions use the same field labels as the published dataset**
- **Given** User 2 submitted a report in Unit A's history, and User 3 later corrected it
- **When** The reporter selects it
- **Then** The correction shows User 3 under *Submitted By* and the first version shows User 2, each with its own submission time under *Updated At*. The report shows its status under *Status*, and the status change shows its own status, also under *Status*, and the user who recorded it under *Status Changed By*. No label reads *Created By*, *Updated By* or *Reported Status*

---

# Reading a unit's status

Watch officers read units' status in their own commands' products. From there, they reach the detail they need.

---

## Epic 40 — Open the OPSCAP dashboard at the tab I need

**As a** watch officer at CSpOC, **I want** a link from my command's products that opens the OPSCAP dashboard at the tab and subtab I need, **so that** I reach the detail of a unit's status without navigating through the dashboard each time.

**Problem**
CSpOC's watch officers read units' status in their own products, OPS 360 and BLUESTAT. BLUESTAT links to the OPSCAP dashboard for forces that aren't sensors. The dashboard has one address, and it opens the main page. So a watch officer who follows a link must navigate through tabs and subtabs to the detail they need, every time. Dustin at CSpOC, who is building OPS 360, asked for links that open the dashboard at one section or tab.

**Output**
- The dashboard's address names the tab and subtab it shows. The address changes as the user moves between them. So the user can copy, save or share it, and a subscriber's product can link to it.
- Opening an address that names a tab and subtab opens the dashboard there.
- Some addresses have a tab or subtab part that is malformed, wrongly encoded or out of date, or that names a tab the dashboard doesn't have. These open the dashboard's main page, never an error page.
- The base address opens the main page as before, and moving between tabs works as before.
- A link changes only which tab opens. Each user sees the same content they would see by navigating there, whatever they are cleared for. Nothing is added to the published dataset, nothing is written, and no permission changes.
- If the change goes wrong, the product team restores the dashboard's last revision from before the change. Every link then opens the main page again.
- The dashboard stays as the product team built it, for its own purposes. The product team builds no view on it for one subscriber (see *What subscribers build* in spec.md).

**User outcome**
The CSpOC watch officer goes from their own product straight to the dashboard tab they need, instead of navigating to it from the main page.

**Impact**
CSpOC's watch officers reach the detail behind a unit's status sooner. CSpOC's own view in OPS 360 also reads the published dataset.

**Validation signal**

**40.V1 · Outcome reached**
- **Given** CSpOC's watch officers and OPS 360's developer, named by the product owner
- **When** Over the sample period after the release, we ask them how they reach the dashboard tab they need
- **Then** They open it from a link in their own products, at the tab they need
- **If not** Ask them what stops them. If they read the detail in a view of their own in OPS 360 instead, ask the product owner whether the epic should stay

The epic has no open discovery items. CSpOC built its own view on Maven from the published dataset. That closed A66, *CSpOC builds its own view of the reports*, as confirmed. The epic has no *Problem is real* item. CSpOC asked for the links, which confirms the problem. So 40.V1 measures the outcome directly, without a baseline.

**Test cases**

**40.1 · Success · A dashboard address opens at its tab and subtab**
- **Given** The dashboard has Tab 1, with Subtab A and Subtab B
- **When** A user opens the dashboard's address naming Tab 1 and Subtab B
- **Then** The dashboard opens at Subtab B of Tab 1, showing its content

**40.2 · Success · The tab survives a refresh and a copied address**
- **Given** A user has the dashboard open at Subtab B of Tab 1
- **When** They refresh the page, then copy its address and open it in a new session
- **Then** Both open at Subtab B of Tab 1

**40.3 · In progress · Back and forward move between tabs**
- **Given** A user opened the dashboard at Subtab B of Tab 1 from a link
- **When** They move to Subtab C of Tab 2, then use the browser's back and then forward
- **Then** While Subtab C is shown the address names Tab 2 and Subtab C. Back returns to Subtab B of Tab 1, and forward to Subtab C of Tab 2

**40.4 · Failure · An unknown or malformed tab opens the main page**
- **Given** The dashboard has no Tab 9
- **When** A user opens an address naming Tab 9, or one whose tab part is malformed or wrongly encoded
- **Then** The dashboard opens at its main page, not an error page

**40.5 · Empty · The base address opens the main page as before**
- **Given** The dashboard's base address names no tab
- **When** A user opens the base address
- **Then** The dashboard opens at its main page, as before, and moving between tabs works as before

**40.6 · Success · A linked tab still hides what the user isn't cleared for**
- **Given** A user from an allied stakeholder is cleared for REL TO FVEY only. Subtab B of Tab 1 shows Unit A, whose reportables are REL TO FVEY, and Unit B, whose reportables are NOFORN
- **When** They open the address naming Tab 1 and Subtab B
- **Then** They see Unit A's status and not Unit B's, the same as when they navigate there from the main page

**40.7 · Reverted · The restored dashboard ignores tab addresses**
- **Given** The product team has restored the dashboard's revision from before the change
- **When** A user opens the address naming Tab 1 and Subtab B, and then the base address
- **Then** Both open at the main page, and moving between tabs works as before

---

# Keeping the product working

The product itself tells the product team about faults that stop reports reaching subscribers, before reporters or watch officers have to report them. Changes to the product are checked before they reach reporters.

---

## Epic 30 — Get a failed submission fixed without reporting it

**As a** unit reporter, **I want** the product team to be told when submitting or correcting a report fails, **so that** it gets fixed without my having to report it.

**Problem**
When submitting a draft or correcting a published report fails, the report doesn't reach subscribers. The product team finds out only if the reporter tells them. Before this epic, when submitting broke, reporters did tell the product team through the feedback tool. But only one person with access to Warp Core Secret checked it, two days a week, so the fault took several days to find. Meanwhile, each reporter who met the fault had to fall back to phone or email.

**Output**
- When submitting a report fails, the product team is notified of the failure and when it happened. This covers submitting one draft (see Epic 1, *Report once, reach every subscriber*) and submitting several drafts at once (see Epic 28, *Report an incident's status changes together*). It also covers correcting a published report (see Epic 8, *Correct a report I got wrong*).
- A feature flag on the test squad makes saving its reports fail on purpose. This lets the product team check that the notification still works after a change (see *Test squad* in the glossary). Only the product team turns the flag on, during full regression testing. It turns the flag off once it has checked. While the flag is on, each report submitted on the test squad fails to save, whether submitted on its own or with other drafts at once. The product team is then notified as for any failed submission. The flag is in Secret production, so it applies only to the test squad, and only while it is on. While it is on, every other unit can still record status changes and submit reports for its reportables. If the product cannot check whether the flag is on, the test squad's reports save as usual.
- The product doesn't monitor recording a status change (see Epic 10, *Record a status change*), whether on its own or in one go with submitting its report. In one go, the product saves the status changes first and then submits their reports. So only a failure in submitting is notified. The product refuses a time of incident in the future only once the whole form is sent (case 10.2, *a time of incident in the future is refused*). Monitoring sees that refusal as a failure, so the product team would be notified of every one. To tell a refusal apart from a fault, the product would need a first step that checks the time of incident before the rest of the form. That adds a step to every status change the reporter records. It is also unclear what monitoring would add, because the activity dashboards already show the reports that arrive (see Epic 31, *Keep reports reaching my command's network*). Instead, a reporter whose status change fails tells the product team through the feedback tool (see A38, *reporters report a failed status change through the feedback tool*).
- The product doesn't notify any failure in recording several status changes and submitting their reports in one go (see Epic 28). There, the product checks the time of incident only once the whole form is sent. So each refused time of incident in the future notified the product team of a failure, even though nothing had failed. Instead, the activity dashboard catches a real fault (see Epic 31, *Keep reports reaching my command's network*). If many reports go in one go, a fault there shows on the dashboard as a drop in activity. If few reports go in one go, reporters can still record each status change and submit its report the regular way, so reporting goes on.
- The product doesn't monitor invalidating a report, alone or with a replacement, once it is delivered (see Epic 11, *Invalidate a report whose status change was wrong*, in backlog.md).
- Saving a report and publishing it are one step. So a report that fails to publish fails to submit, and the product team is notified as above. If reports stop reaching the TOP SECRET network, the activity dashboard shows it (see Epic 31, *Keep reports reaching my command's network*).

**User outcome**
When a submission or correction fails, the reporter leaves the fault to the product team. The reporter keeps reporting through the product, instead of reporting the fault or going back to phone and email.

**Impact**
Faults in submitting and correcting are fixed before most reporters meet them, so status keeps reaching subscribers through the published dataset.

**Validation signal**

**30.V1 · Outcome reached**
- **Given** The product team's failure notifications (see cases 30.1 and 30.2), the feedback tool's problems, and reporters at units named by the product owner
- **When** Over the sample period, we match each reported problem about a failed submission or correction to a notification, except problems with recording and submitting in one go. We also ask the reporters whether a failed submission or correction made them send any report by phone or email
- **Then** Every such problem had already been notified, and no report went by phone or email because of a failure
- **If not** Find the failures monitoring missed and add them. Ask the product owner whether Epic 30 should stay

**30.V2 · A38**
- **Given** The feedback tool's problems, and reporters at units named by the product owner
- **When** Over the sample period, we ask the reporters whether recording a status change ever failed for them. We look for each failure in the feedback tool
- **Then** Every failure they name is in the feedback tool. Close A38 as confirmed
- **If not** Close A38 as disproved. Add an epic to the roadmap that tells a refused time of incident apart from a fault when recording a status change

Tested by discovery items: none. Epic 30 was in use before its problem was measured. So 30.V1 measures failures directly, without a baseline.

**Test cases**

**30.1 · Success · The product team notified of a failed submission, on its own or with other drafts**
- **Given** Every required report field filled in for System 1 of Unit A
- **When** The reporter submits its draft on its own, or submits it with System 2's draft at once (one case each), and saving a report fails
- **Then** The product team is notified that a submission failed, and when

**30.2 · Success · The product team notified of a failed correction**
- **Given** A published report for System 1 of Unit A
- **When** The reporter submits a correction, and saving it fails
- **Then** The product team is notified that a correction failed, and when

**30.3 · Failure · No notification when a future time of incident is refused**
- **Given** The time of incident is later than now
- **When** The reporter records a status change on its own, or records it and submits its report in one go (one case each), and it is refused (see cases 10.2 and 28.10)
- **Then** The product team is not notified

**30.4 · Failure · No notification when recording fails for another reason**
- **Given** Recording a status change fails for another reason
- **When** The reporter records it on its own, or records it and submits its report in one go (one case each)
- **Then** The product team is not notified. The feedback tool is still offered on Unit A's page

**30.5 · In progress · No notification while saving is under way**
- **Given** The reporter has submitted a draft, and saving it has not finished
- **When** The product waits for it
- **Then** No notification is sent

**30.6 · Empty · No notification when every save succeeds**
- **Given** Every submission and correction on Unit A succeeds
- **When** The reporter submits and corrects reports
- **Then** The product team gets no notification

**30.7 · Failure · No notification when recording and submitting in one go fails**
- **Given** Every required report field filled in for System 1 and System 2 of Unit A, and a time of incident in the past
- **When** The reporter records both and submits their reports in one go, and saving a report fails
- **Then** The product team is not notified

**30.8 · Success · The test squad's flag makes a submission fail and notify**
- **Given** The test squad's feature flag is on, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits its draft on its own, or submits it with System 2's draft at once (one case each)
- **Then** Saving the report fails, nothing reaches the published dataset, and the product team is notified that a submission failed, and when

**30.9 · Failure · The test squad's flag doesn't affect real units**
- **Given** The test squad's feature flag is on
- **When** A reporter at Unit A records a status change of System 1, then submits its draft on its own, or with System 2's draft at once (one case each)
- **Then** The status change is recorded, each report is saved and published as usual, and the product team is not notified

**30.10 · Failure · No forced failure when the test squad's flag can't be checked**
- **Given** Every required report field is filled in for System 1 of the test squad, and the product cannot check whether the test squad's feature flag is on
- **When** A member of the product team submits its draft
- **Then** The report is saved and published as usual, and the product team is not notified

**30.11 · Reverted · No forced failure once the test squad's flag is off**
- **Given** The test squad's feature flag was on and has been turned off, and every required report field is filled in for System 1 of the test squad
- **When** A member of the product team submits its draft
- **Then** The report is saved and published as usual, and the product team is not notified

---

## Epic 31 — Keep reports reaching my command's network

**As a** watch officer, **I want** the product team to catch and fix a stop in the reports reaching my network, **so that** the unit status in my command's products is never out of date without anyone knowing.

**Problem**
Reports reach the TOP SECRET network only through the diode. Nothing comes back down it, so neither the unit nor the product can tell when reports stop arriving there. If publishing stops on either network, the watch officer's products keep showing an old status that looks current. This lasts until someone notices and calls a unit. It has happened: data stopped publishing to Warp Core Top Secret, and the activity dashboard caught it (see 31.V1).

**Output**
- An activity dashboard on Warp Core Secret and another on Warp Core Top Secret. Each tracks the reports from each unit that arrive in the published dataset on its network. It rolls them up to the command with tactical control of the unit, such as CSpOC or NSDC. It does this over a short and a long rolling window. This lets the product team see whether each command's activity is nominal.
- The short window shows a stop or a recovery clearly. The long window shows it too, but more slowly and with more noise, because it still holds the activity from before the change.
- It shows activity, not single reports. A report that fails to publish fails to submit, and the product team is notified of that, unless it was submitted in one go (see Epic 30, *Get a failed submission fixed without reporting it*). The diode retries a report that fails to cross it.

**User outcome**
The watch officer keeps relying on the unit status in their command's products, instead of calling units when it looks out of date.

**Impact**
A fault that stops reports reaching a network is fixed before watch officers act on old status, so commands keep one reliable source of unit status.

**Validation signal**

**31.V1 · Outcome reached**
- **Given** The product team's record of each fault the dashboards caught, and watch officers at CSpOC and NSDC
- **When** Over the sample period, we ask the watch officers each time they found unit status out of date in their products. We match it with the faults the dashboards caught
- **Then** A dashboard caught every one first
- **If not** Find what the dashboards missed and change them. Ask the product owner whether Epic 31 should stay

Tested by discovery items: none. Epic 31 was in use before its problem was measured, so 31.V1 measures directly, without a baseline.

31.V1 confirmed once: the Warp Core Top Secret dashboard showed that the published reports had stopped arriving there. The cause was a hidden character in a report's fields that could not cross the diode. The published reports were down for 2 months, until the product team filtered the character out. The published reportables hold no text that reporters type, so they kept arriving. NSDC is the only command that reads the published dataset there. It reads only the published reportables and their reported status, so its unit status stayed up to date.

**Test cases**

**31.1 · Success · Each network's dashboard shows activity by command**
- **Given** Command 1 has tactical control of Unit A and Unit B, and both units' reports have reached the published dataset on both networks within the short window
- **When** The product team opens each network's dashboard
- **Then** Each shows the activity of both units under Command 1, in the short and the long window

**31.2 · Failure · Reports that stop reaching Top Secret show as a gap**
- **Given** Reports for Command 1 are published on Warp Core Secret but stop reaching Warp Core Top Secret
- **When** The product team opens both dashboards
- **Then** Warp Core Secret shows Command 1's activity, and Warp Core Top Secret shows none for Command 1 in the short window, so the stop can be seen

**31.3 · Empty · No reports shows no activity, not an error**
- **Given** No reports were published in the long window
- **When** The product team opens a dashboard
- **Then** It shows no activity in either window, not an error

**31.4 · In progress · Recovery shows clearly in the short window**
- **Given** Reports for Command 1 reach Warp Core Top Secret again after a stop
- **When** The product team opens its dashboard
- **Then** Both windows show Command 1's activity again. The short window shows only activity since the recovery, while the long window mixes it with the gap, so the recovery is clear in the short window and less conclusive in the long one

---

## Epic 34 — Get changes to the product without waiting on manual testing

**As a** unit reporter, **I want** each change to the product checked automatically before it reaches me, **so that** fixes and new features reach me sooner, and I can still submit and correct my reports.

**Problem**
Before a change reached reporters, the product team tested the main reporting workflows by hand. That took hours for every change. So each fix or new feature reached reporters hours later than it could have, and reached watch officers later too, through the reporters' reports. The product team confirmed this by doing the testing.

**Output**
- End-to-end tests run on the copy of the product on NIPR, using placeholder data. They check the most important workflows the way a reporter would. They record one status change, which makes its draft (see Epic 10, *Record a status change*). They submit one draft (see Epic 1, *Report once, reach every subscriber*). They record several status changes at once, submit several drafts at once, and record several status changes and submit their reports in one go (see Epic 28, *Report an incident's status changes together*). They also correct a published report (see Epic 8, *Correct a report I got wrong*).
- After those workflows, the tests open the OPSCAP dashboard on the NIPR copy and check its list of reports, the way a reader would. A draft not yet submitted is not listed. Each submitted report is listed once, at its latest version. The tests also check that the report state of every published report is one of its four values (see *Published dataset* in the glossary).
- The tests do not cover other workflows, such as dismissing a draft, invalidating a report (alone or with a replacement), and the checks on unit permission and classification.
- They run on a government-furnished Windows machine, so the team taking over the product can run them without Rise8's machines (see A46, *the team taking over can run the end-to-end tests*).
- They do not run in Warp Core Secret, where the product runs. So they miss a change that breaks a workflow only there. Item 59, *Can the end-to-end tests run in Warp Core Secret?*, in discovery.md, covers whether they can run there (see A45, *end-to-end tests can run in Warp Core Secret*).

**User outcome**
The reporter gets each fix and new feature sooner after the product team makes it. It does not wait for hours of manual testing.

**Impact**
Changes reach reporters and watch officers sooner. The product can also keep changing safely after handoff, so it keeps up with the units it serves.

**Validation signal**

**34.V1 · Outcome reached**
- **Given** The product team's record of each change, showing when it was ready and when it reached reporters; the problems reported through the feedback tool; and the failure notifications from Epic 30, *Get a failed submission fixed without reporting it*
- **When** Over the sample period, we compare when each change was ready with when it reached reporters. We also look for any fault in a covered workflow that reached reporters after the end-to-end tests passed
- **Then** No change waited on hours of manual testing of the covered workflows, and no fault in a covered workflow reached reporters
- **If not** Find what still holds changes up, or what the tests missed, and cover it. Ask the product owner whether Epic 34 should stay

**34.V2 · A46**
- **Given** The team taking over the product, once it is named, on a government-furnished Windows machine
- **When** During the handover period, we ask them to run the end-to-end tests on each change they make, without Rise8
- **Then** They run them on every change and read the results without Rise8. Close A46 as confirmed
- **If not** Close A46 as disproved. Ask the product owner to decide whether Rise8 writes a guide to running the tests, or the team taking over goes back to testing by hand

Tested by discovery items in discovery.md: Item 59, *Can the end-to-end tests run in Warp Core Secret?* (A45). Epic 34 was in use before its problem was measured, and the product team took on the hours of manual testing themselves. So it has no *Problem is real* item, and 34.V1 measures directly, without a baseline.

**Test cases**

**34.1 · Success · The end-to-end tests run and list every covered workflow**
- **Given** A change on the copy of the product on NIPR that leaves every covered workflow working
- **When** The product team runs the end-to-end tests as part of checking the change, and the person who signs off the change reads the result
- **Then** The result lists every covered workflow, with the case it checks, as run and passed: one status change recorded, making its draft (case 10.1); one draft submitted (case 1.1); several status changes recorded at once (case 28.1); several drafts submitted at once (case 28.2); several status changes recorded and their reports submitted in one go (case 28.8); a published report corrected (case 8.1). The person signing off checks that each of these is still listed and its test still runs that workflow the way a reporter would, not only that the run passed. A run that passes without one of them is not a pass

**34.2 · Failure · The end-to-end tests fail and name a broken workflow**
- **Given** A change that stops a draft from being submitted
- **When** The product team runs the end-to-end tests
- **Then** They fail and name the workflow that broke, and the change does not reach reporters until it is fixed

**34.3 · Success · The end-to-end tests give the same results on a government machine**
- **Given** The end-to-end tests on a government-furnished Windows machine
- **When** The product team runs them there on the same change as on its own machines
- **Then** They give the same results

**34.4 · In progress · A partial end-to-end run isn't shown as passed**
- **Given** A run of the end-to-end tests has checked some of the covered workflows but not all
- **When** The product team reads its result
- **Then** The run is not shown as passed until every covered workflow has been checked

**34.5 · Empty · The end-to-end tests make their own placeholder data**
- **Given** Unit A on NIPR has no drafts and no published reports
- **When** The product team runs the end-to-end tests
- **Then** They make, from placeholder data, the status changes, drafts and reports each workflow needs, and pass

**34.6 · Empty · The end-to-end tests pass with no reports on the dashboard**
- **Given** Unit A on NIPR has a status change recorded and its draft not yet submitted, and no published reports
- **When** The product team runs the end-to-end tests
- **Then** They open the OPSCAP dashboard on the NIPR copy, find no report from Unit A in its list, and pass

**34.7 · Success · The end-to-end tests check the OPSCAP dashboard's list of reports**
- **Given** A change on the copy of the product on NIPR that leaves the OPSCAP dashboard's list of reports working
- **When** The product team runs the end-to-end tests
- **Then** A draft they submit is listed once on the dashboard. After they correct it twice, it is listed once, at its third version (case 8.11). Every report state they publish is one of the three

**34.8 · Failure · The end-to-end tests catch a broken dashboard list or report state**
- **Given** A change that drops a corrected report from the OPSCAP dashboard's list, or that publishes a report state other than the three (one case each)
- **When** The product team runs the end-to-end tests
- **Then** They fail and name what broke, and the change does not reach reporters until it is fixed
