---
name: scenario-detail-design
description: >-
  Turn a service idea, spec or prototype into a detail design written as GitHub issues, one scenario at a time,
  with tests designed before code. Defines request/response, DTOs and entities, then controller, service, domain,
  gateway and repository as loosely coupled lanes with parent and blocked-by links, so work runs in parallel. Each
  scenario carries one set of synthetic test data for its UI, API, component, integration and unit tests, with a
  fake API, Bruno flows and Playwright page objects. Use for "detail design", a design or plan broken into GitHub
  issues with dependencies, "scenario by scenario", "one path at a time", microservice testing or layered design,
  test data designed before code, or shaping a stub scenario into lanes, even if they do not name this skill. Not
  for slicing one existing issue into small subtasks, or for writing a design document or an ADR.
---

# Scenario detail design

Write the detail design of a service as GitHub issues that people (or agents) can pick up in parallel. The design
is cut two ways at once:

- **By scenario.** One path through the system at a time, with test data that walks that path.
- **By lane.** Inside a scenario, one issue per layer (contract, fake API, UI, domain rule, repository, gateway,
  service), linked with *blocked by* so everyone knows what can start now.

No code is written. The issues are the deliverable.

The test levels follow the microservice-testing article on martinfowler.com.

## The team's own rules win

Where the target repo or the team has rules for issue titles, body sections, labels,
estimates or who approves a post, follow them and change the drafts, not the rules. One thing to settle before
posting: this skill starts a title with the draft's key (`SC-02a · …`) and links scenario to lane as parent to
sub-issue. If the team's cards use another title format or hierarchy, ask which one this design follows.

## Why it is shaped this way

Keep these in mind; they decide the hard cases better than any rule below.

- **Contracts first means nobody waits.** Once the request, response, messages and test data of a scenario are
  fixed, the fake API, the UI, the domain rule, the repository and the service can all be built at the same time,
  each against the contract and never against another lane's code. So the contract lane is the *only* gate.
- **Test data belongs to a scenario and runs at every level.** A scenario is one walk path; its data sets are the
  rows that walk it (same steps, different values, chosen by equivalence partitioning, boundary values and state
  transitions). The unit, repository, component, API and UI tests all run the same data sets, seeded and cleaned up
  in the way each level needs. If each level invents its own data, they drift, and a green build stops meaning the
  path works.
- **Every issue can be done alone.** Whoever picks up a lane writes both the tests and the code from that issue: its
  scenario's data sets, the expected values, and how to seed and clean up are copied into its body, not left behind
  a link.
- **Test data is worked out by hand, before code.** A deadline, a total or a level computed on paper is a real
  expectation. A value copied from the code's output is not a test.
- **A fake of our own API** lets the UI and the API flows be finished and trusted before the backend exists, and the
  same tests later run against the real service unchanged. A difference is then a bug in the service or a contract
  change, never a reason to edit the test.
- **Undecided things become decision issues**, not guesses. A design that can start before the language or the
  database is chosen is worth more than one that quietly assumes them.

## Workflow

### 1. Read what exists

Read the prototype, specs, notes and any existing issues in the target repo. Read the project's own instructions
(`CLAUDE.md`, contribution notes) for rules about data, privacy and where things go; they win over this skill.
Collect: the user-visible paths, the business rules (with where each is written), the outside systems, the data kept.

### 2. Settle the open choices

Ask only what the conversation and the sources do not already answer. Ask in one batch, with a recommended option.

| Choice | Typical options |
|---|---|
| Scope | which part first (for example the live path before the reports) |
| Service boundary | self-contained service, or part of an existing one |
| Backend language and framework | chosen, or "spec first, choose later" |
| Store | chosen, or compare candidates later |
| Frontend | framework, or none |
| Slicing | scenario parent + lane sub-issues (default), or one issue per scenario for small work |
| Batch | which scenarios get full detail now; the rest become short stubs |
| Target repo, and who answers each open decision | |

Anything left open becomes a **decision issue** that blocks only the issues that truly need the answer. When the
language is open, write every interface language-neutrally (names, inputs, outputs, tables), and the contract,
fake-API and UI lanes stay unblocked.

If the request is large and the user has not seen an outline yet, show a short plan (scenario list, issue count,
what gets created where) before drafting dozens of issues.

### 3. Design the skeleton

Fix what every scenario shares: the layers and their rules, the three contracts (HTTP, messages, ports), the folder
layout, the test strategy, the foundations. Read `references/layers-and-tests.md` now. This becomes the epic (index)
issue and the foundation issues.

### 4. Choose the scenarios and their test data

One scenario is one walk path a user or an upstream system takes: the same steps, the same kind of outcome. Start
with the thinnest path that touches every layer (the walking skeleton), then the main rule, then the other paths,
then the untidy cases (duplicate, out of order, unknown, outside system down).

Then give each detailed scenario its **data sets**, in `data/<scenario>.md`: one row per equivalence class and
boundary side that walks this path, the from-states of its state transition, each row complete (seeded records,
input, expected API answer, expected screen or message) and computed by hand. A value that walks another path goes
to that scenario. Read `references/test-data.md` now: it has the techniques, the data file, seed and cleanup per
level, and how each level runs every data set. `references/scenarios-and-lanes.md` has the scenario file format.

### 5. Cut each scenario into lanes and link them

Lanes and their rules are in `references/scenarios-and-lanes.md`. A scenario only gets the lanes it changes: no new
rule, no domain lane; no screen, no UI lane; no outside system, no gateway lane. Lane `b` (fake API and Bruno flow) stays
whenever the service answers over HTTP, also when there is no screen, and always when the user asked for it.

### 6. Write the drafts

Make a design directory (a working folder outside the repo unless the user wants the drafts kept in it):

```
<design-dir>/
  design.json          repo, epic key, labels, milestones, dependency rules
  issues/<KEY>.md      one draft per issue: small front matter, then the body
  data/<SC-KEY>.md     one per detailed scenario: its data sets, records, techniques, seed and cleanup
```

Issues pull the data in with `<!-- include: data/SC-03.md#Data sets -->`, so the data is written once. Each detailed
scenario gets its own **test-data issue** (`SC-03-data`, `type: data`, a sub-issue of the scenario) that holds the data
in full: one card per data set, records, partitions, boundaries, state transitions, seed and cleanup. The scenario and
its lanes carry only the "at a glance" table and a link to it, so the lanes stay short.

The format is in `references/design-format.md`; the body templates for each kind of issue are in
`references/issue-templates.md`. Refer to other issues as `[[KEY]]`; real numbers are filled in after creation.
Begin every title with its key (`SC-02a · …`) so an issue can be found again by key.

**A scenario you do not detail in this batch is `type: stub`, not `type: scenario`.** `scenario` promises data sets and
lanes, and the check refuses it without them; a stub is a few lines: the path, why it is separate, what is still open.

Write each issue so that a newcomer can do it from the issue alone, tests and code: what to produce, the interface
(fields, types, operations), a `## Test data` section with its scenario's data sets and how this level seeds and
cleans up, the tests to write first, and "Done when".

### 7. Check, preview, and confirm before posting

Run both commands every time, **also for a dry run**: they use no network and never call GitHub. The drafts are not
finished until `check` prints `ok:`, because a wrong type, a missing data set or a broken link is invisible when
reading and stops the posting later. Run the script for real and report what it printed. Never write its output from
memory and never call a design validated when the script did not run; if you cannot run it, say exactly that.

```bash
python3 <skill-dir>/scripts/issues.py check <design-dir>     # validate; writes out/manifest.json, out/plan.md
python3 <skill-dir>/scripts/issues.py preview <design-dir>   # renders every issue as posted; no network
```

Fix every error. Read the warnings; each is either fixed or a choice you can explain. Then read two or three
rendered issues in `out/preview/` end to end as a newcomer would.

Creating issues is outward-facing and awkward to undo. Unless the user has already said to post, show them the
count, the list of what can start today and where the preview is, and wait for a yes. **When the user asks for a dry
run or a review first, stop here**: the preview folder and `out/plan.md` are the deliverable, and no `gh` command
that writes is run.

### 8. Post

```bash
python3 <skill-dir>/scripts/issues.py setup <design-dir>      # labels and milestones
python3 <skill-dir>/scripts/issues.py create <design-dir>     # in dependency order; parent and blocked-by linked
python3 <skill-dir>/scripts/issues.py finalize <design-dir>   # real numbers into every body; index into the epic
python3 <skill-dir>/scripts/issues.py verify <design-dir>     # GitHub compared with the design
```

`create` records each key and number in `<design-dir>/created.json` after every issue, so if it stops (rate limit,
network), run it again and it carries on. For a large set, try `create <design-dir> EPIC D1 F1` first and look at
one issue on GitHub before the rest. Needs `gh` 2.95 or later (`--parent`, `--blocked-by`).

### 9. Report and leave a trail

Take every statement about order and parallel work from the "Waves" table in `out/plan.md` (and blockers from the
drafts), not from memory: a report that says "after X, Y can start" when Y also waits for Z sends people to the
wrong issue. Tell the user: how many issues, the link to the index issue, what can start today, what waits on which decision,
what you proposed that they have not confirmed, and anything you could not verify. If the project keeps a worklog
or notes, add an entry. Quote the last `ok:` line of `check`; if it still shows errors, say that instead of calling
the design finished. Do not write extra summary files that repeat `out/plan.md`, and do not add time estimates nobody
gave you. Say where the design directory is; it is needed to add scenarios later.

## Rules that hold everywhere

- **Mark what is known.** In the index and in decisions, mark statements as *decided* (by whom, when), *proposed*
  (this design suggests it), *to confirm* (someone else must answer), and facts as *read from code*, *read from the
  docs on <date>* or *assumption*. A reader must be able to tell a decision from a suggestion.
- **Check tool facts in the tool's own docs** (CLI flags, package names, config options) before writing them into an
  issue, with the date. What could not be confirmed goes into the issue as "to confirm", not as fact.
- **Test data is scenario-scoped and synthetic, never real.** Not copied, not masked, not "just one row". It looks
  real in format, codes, order, times and mess, and plainly fake in identity (`references/test-data.md`, section 4).
  Ids carry an obvious test prefix plus the scenario and data set (`TESTBKG-0320`), so scenarios run in parallel and
  cleanup deletes only its own rows; no real customer, order, phone, address or email. If the project has a deny-list
  of personal fields, or its real ids have a known format, put both in `design.json` (`rules.deny`) and in the
  validator foundation issue.
- **No bare `@name` and no bare `#123`** in a body: the first notifies a stranger, the second links the wrong
  issue. Package names such as `@scope/pkg` go in backticks. The script rejects both.
- **Language-neutral until the language is chosen.** Tables of operations (name, in, out), not code.
- **Do not edit a test to make the real service pass.** Say so in every "real service run" lane.

## Variations

- **Shape a stub into a scenario later.** Change the stub's `type` to `scenario`, write its lanes, run `check`,
  `create` (only the new issues are created), then `finalize` and `verify`. The stub's own issue keeps its number;
  edit its body through `finalize`.
- **Add a scenario to a posted design.** Same: add drafts to the same design directory and run the four commands.
  If the directory is lost, rebuild `created.json` from the issue titles (each begins with its key).
- **No UI**, or **no store**, or **only a worker**: drop the lanes and foundations that have nothing to do; keep the
  contract lane, the fake of whatever others call, and the scenario file.
- **Small piece of work** (two or three scenarios, one person): one issue per scenario with the lanes as a
  checklist inside it is enough. Keep the scenario data and the test levels.
- **Another tracker.** The drafts and `check` / `preview` work without GitHub; only the last four commands are
  GitHub-specific.

## Reference files

| File | Read it when |
|---|---|
| `references/layers-and-tests.md` | designing the skeleton: layer rules, the three contracts, test strategy, folder layout, foundations |
| `references/test-data.md` | giving a scenario its data sets: EP, BV, state transitions, synthetic data that looks real, the data file, seed and cleanup per level |
| `references/scenarios-and-lanes.md` | choosing scenarios; the scenario file; cutting lanes; fake API, Bruno and Playwright conventions |
| `references/issue-templates.md` | writing the bodies: epic, decision, foundation, scenario parent, each lane, stub |
| `references/design-format.md` | writing `design.json` and the front matter; what `check` enforces |
