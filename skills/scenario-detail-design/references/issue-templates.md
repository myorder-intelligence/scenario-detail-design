# Issue body templates

Templates, not forms: keep the sections a reader needs, drop the ones with nothing to say. Every issue should be
doable from the issue alone. Prefer tables for fields, operations and test cases. Short sentences.

## Contents

Epic (index) · Decision · Foundation · Scenario parent · Lane a–h · Stub

## Epic (index)

One per body of work. It holds the rules every other issue follows, so the other issues can stay short.

```markdown
<One paragraph: what is being built and what this issue is.>

Status: **detail design, <date>. No code yet.** *decided* = from <who> on <date>; *proposed* = this design suggests
it and it can change; *to confirm* = needs someone else's answer.

## Decided
| Topic | Decision |   ← scope, boundary, language, store, frontend, way of working; link open ones to [[D1]]…

## How the service is built
<Mermaid flowchart of controllers → services → domain / repositories / gateways, then the layer table with the
real unit names and one rule per layer.>
Three contracts are fixed before code: HTTP ([[F1]]), messages ([[F1]]), ports ([[F7]]).

## Folder layout (*proposed*)

## Test strategy
<The table from layers-and-tests.md with this project's tools.>

## Way of working
<Scenario by scenario; one scenario file feeds every test level; the lanes of a scenario with the dependency
diagram; "the collection and the spec are not edited to make the real run pass".>

## Proposed, to confirm
<Everything this design chose on its own, as a list the user can tick or change.>

## Index
<!-- index -->
```

## Decision

```markdown
**Question.** <one sentence> <what is known today and where it is written>

**Blocks.** [[F7]], [[F8]] and every lane `d` to `h`. It does **not** block <what stays free>.

| Option | For | Against |
|---|---|---|

**Criteria to score.** <numbered, concrete: who builds and runs it, cost of porting, libraries for the test levels,
load figures with their source>

**Proposed meanwhile.** <a default that lets work continue, if there is a safe one>

**Who answers.** <person or team>

**Done when** the choice and its reasons are written here, the `blocked:…` label is removed from what it unblocks,
and <the issue that must record it> is updated.
```

Labels: `decision`, plus `shaping`. A decision is not blocked by anything unless it truly needs an earlier answer.

## Foundation

```markdown
<One or two sentences: what this sets up and why it lets others work.>

## Produce
<Files and folders as a tree, or a list. Name the commands (`fake-api/generate`, `contracts/validate`).>

## Rules
<The conventions this harness enforces: numbered, each one checkable.>

## Facts checked
- <tool fact> (*read from <docs site>, <date>*)
- **To confirm:** <what could not be confirmed, and what changes if the answer is no>

## Done when
- <an example scenario runs through it from the command line / in CI>
```

## Scenario parent

```markdown
**Path.** <trigger> → <what the service does> → <what the user sees>. Every data set below walks this path.

## Test data

<!-- include: data/SC-03.md#Data sets -->

Full values, records, partitions, boundaries, state transitions, seed and cleanup: [[SC-03-data]].

## Lanes

| Lane | Issue | Layer |
|---|---|---|
| a | [[SC-03a]] | `BookingRequest`, `BookingDetail`, `Booking` entity; the scenario file |
| b | [[SC-03b]] | stubs, Bruno collection |
| … | | |

<Which lanes this scenario does not have, and why.>

## Done when

All lanes are closed and every data set passes at every test level.
```

Labels: `scenario`. Parent: the epic. Blocked by: nothing (its lanes carry the links). The data file's sections are
described in `test-data.md`; write them first, then the lanes. The parent's `## Test data` includes only
`data/SC-03.md#Data sets` and links to the test-data issue.

## Test-data issue (`SC-03-data`)

```markdown
---
key: SC-03-data
title: SC-03 · Test data: <scenario name>
type: data
parent: SC-03
labels: test-data
milestone: <scenario's milestone>
---

The test data of [[SC-03]], in one place. Every lane runs every data set below. Start with **At a glance**, then open
the card of the data set you are working on. To change the data, edit this issue and say so in a comment.

## Data sets
<!-- include: data/SC-03.md#Data sets -->
### Each data set in full
<!-- include: data/SC-03.md#Data set details -->
## Records: how each one is stored and how it is seen
<!-- include: data/SC-03.md#Records -->
## Equivalence partitions / ## Boundary values / ## State transitions / ## Seed and cleanup at each level
<!-- one include each -->

## Done when

[[SC-03a]] has merged `contracts/scenarios/SC-03-<name>.json` with every data set here and the validator passes.
Close this issue with a link to that file.
```

No blockers; not a work item for a lane, so it never shows under "can start today".

## The `## Test data` section of every lane

Every lane has it. It holds:

1. One line: "All data sets of SC-03 run in this lane; write their tests first."
2. `<!-- include: data/SC-03.md#Data sets -->` (path, steps, at a glance), then "**Full values: [[SC-03-data]].**"
   Lane `a` also says it writes that issue into the scenario file and closes it.
3. **Seed** and **Cleanup** at this lane's level, made concrete (which records, through what, rolled back or deleted
   how). Where the answer is "none", say why ("none: values are built in memory").

The lane templates below show only what differs.

## Lane a · Contract + test data

```markdown
Part of [[SC-03]]. Lane `a`.

## Request `BookingRequest` / Response `BookingDetail` (`contracts/openapi.yaml`)
| Field | Type | Required | Note |

<one worked JSON example per data set, the values from the data set>

## Message `<Name>` (`contracts/messages/<name>.schema.json`)      ← if the scenario has one
| Field | Type | Required | Note |

## Entity `<Name>`: fields added
| Field | Type | Note |        ← say which fields are the key

<Rules a reader of the DTO must know: rounding, units, null meaning, ordering, error codes.>

## Test data
All data sets of SC-03 are produced in this lane; every other lane runs them.
<!-- include: data/SC-03.md#Data sets -->
Full values: [[SC-03-data]].
Seed: none here; this lane writes the seed records (`contracts/scenarios/SC-03-*.json`, `data_sets[].vars.seed`)
that the test endpoints load. Cleanup: none; the ids carry the prefix `TEST…03` that cleanup deletes by.

## Produce
- The schemas, the OpenAPI paths and one example per data set, any new reference fixture.
- `contracts/scenarios/SC-03-<name>.json`: the steps once, `data_sets` with every value and expected result,
  `then.screen` words.
- The generated `TestData` module (or tables) the unit and repository tests read.

## Done when
The validator from [[F2]] passes, and every data set's example matches the OpenAPI schema.
```

## Lane b · Fake API + Bruno flow

```markdown
Part of [[SC-03]]. Lane `b`.

Make the scenario answerable before the backend exists, and write its API flow once for both targets.

## Test data
All data sets of SC-03 run in this lane; write the flow against them first.
<!-- include: data/SC-03.md#Data sets -->
Seed: the collection's first request, `POST /internal/test/seed` with the data set id (204 on the fake).
Cleanup: the last request, `DELETE /internal/test/data?prefix=<data set prefix>`, run even after a failure.

## Produce
- Stubs for every data set and check, generated by [[F3]] (picked by `X-Scenario`, `X-Scenario-Step`,
  `X-Scenario-Data`). Nothing written by hand.
- `api-tests/SC-03-<name>/`: seed, clock, request, cleanup; `data/SC-03.json` generated from the scenario file, one
  row per data set.

## Done when
- The run with `--env fake` iterates over every data set and is green; every response matches `contracts/openapi.yaml`.
- The collection holds no literal identifier, time or expected value.
- The same collection is ready to run with `--env local` in [[SC-03h]] without a change.
```

## Lane c · UI + Playwright

```markdown
Part of [[SC-03]]. Lane `c`.

## Test data
All data sets of SC-03 run in this lane: one test per data set.
<!-- include: data/SC-03.md#Data sets -->      ← each card's **Screen** line is what the page must show
Seed: the `seed` fixture calls the test endpoints before each test (on the fake: sets the three headers);
never through the UI. Cleanup: the fixture deletes the data set's records after each test.

## Produce
- On `<Page>`: <what appears, in the user's words>.
- Formatting in one shared place: <dates, money, durations, with one example each, taken from the data sets>.
- Page object, new methods: `expectState(text)`, `expectSlot(text)`.
- Spec `ui-tests/specs/SC-03-<name>.spec`: a loop over the data sets, page-object calls only.

## Done when
- Every data set's test passes with `TARGET=fake`.
- The formatters have their own unit tests over the same data sets, including <the awkward case>.
```

## Lane d · Domain rule

```markdown
Part of [[SC-03]]. Lane `d`.

<Where the rule comes from: the spec section, the prototype file. What changes from it.>

## `<RuleName>`
| Operation | In | Out |

## Test data
All data sets of SC-03 run in this lane as a table-driven sociable unit test (no doubles); write it first.
<!-- include: data/SC-03.md#Data sets -->
Full values: [[SC-03-data]].
Seed: none; each test builds its values from `TestData.SC03`. Cleanup: none.

## Done when
Every data set is a passing test, and the module reads no file and no system clock.
```

The values on the other side of a boundary belong to the scenario of the other path; its domain lane tests them.
If that scenario is still a stub, add them to its "Data sets to add".

## Lane e · Repository + query builder

```markdown
Part of [[SC-03]]. Lane `e`.

## Test data
All data sets of SC-03 run in the repository contract suite, on the double and on the reference store.
<!-- include: data/SC-03.md#Data sets -->
Full values: [[SC-03-data]].
Seed: each test inserts its data set's records through the repository inside a transaction.
Cleanup: rollback; the concurrency test commits and then deletes by the data set's id prefix.

## Produce
- `<Repo>.<operation>(in) → out`, in the double and in the reference-store adapter.
- The migration for <tables / columns>.
- `<Name>Query`: filter object → statement + parameters. <Or: "No query builder yet: a key lookup.">

## Tests (per data set)
| Test | Expect |
| save the data set's records, read back in a new transaction | equal, timestamps to the second with their offset |
| <the scenario's query> | <rows of that data set only, in order> |

## Done when
The tests pass for every data set on the double and on the reference store.
```

## Lane f · Gateway

```markdown
Part of [[SC-03]]. Lane `f`.

## Port `<Name>Gateway`
| Operation | In | Out | Errors |

## Mapping (their field → ours)
| Theirs | Ours | Note |      ← fields we must not keep: "dropped"

## Test data
All data sets of SC-03 run here: each one's outside answer becomes a Mountebank imposter.
<!-- include: data/SC-03.md#Data sets -->
Seed: load the imposter built from the data set before the test. Cleanup: delete the imposter after it.

## Tests
| Level | Case | Expect |
| unit (mapper) | each data set's upstream message | our message, without <dropped fields> |
| integration | each data set's answer; then one test each: not found (404), server error (5xx), timeout, nonsense | result, retry or error as designed |

## Done when
The integration tests pass against Mountebank as the remote, and a test proves the dropped fields never leave the
adapter.
```

## Lane g · Service + controller

```markdown
Part of [[SC-03]]. Lane `g`.

## Produce
| Layer | Unit | Does |
| Controller | `<Resource>.post` | checks the request, calls the service, maps the answer |
| Service | `<Service>.<use_case>(…)` | the steps below |

`<use_case>`, in order:
1. …
The service asks `Clock` for the time and passes it to the domain.

## Test data
All data sets of SC-03 run here, at two levels.
<!-- include: data/SC-03.md#Data sets -->
Full values: [[SC-03-data]].
- Unit, solitary: mocks return each data set's records, the clock mock returns its time. Seed: none. Cleanup: none.
- Component, in-process: fresh in-memory repositories filled with the data set; cleanup: discard them.

## Unit tests, solitary (repositories, gateways and clock mocked; the domain is real)
| Test (per data set) | Expect |
| the scenario's call | saved with <the data set's expected values>; <collaborator> called once |

## In-process component test
The scenario file through the scenario runner, once per data set; earlier scenarios still pass.

## Done when
The unit tests and the component runs pass for every data set.
```

## Lane h · Real service run

```markdown
Part of [[SC-03]]. Lane `h`.

Close the scenario: the real adapters replace the doubles, and the tests written against the fake run against the
real service.

## Test data
All data sets of SC-03 run against the real service.
<!-- include: data/SC-03.md#Data sets -->
Seed: `POST /internal/test/reset`, then `POST /internal/test/seed` per data set (through the real repositories).
Cleanup: `DELETE /internal/test/data?prefix=…` after each data set; `reset` at the end.

## Produce
- Composition root wired with the real adapters: <which>.
- Out-of-process component test: the scenario runner drives the built artefact, once per data set.
- Bruno with `--env local`: the collection from [[SC-03b]], unchanged.
- Playwright with `TARGET=real`: the spec from [[SC-03c]], unchanged.

## Rule
A difference between the fake and the real service is fixed in the service, or goes back to [[SC-03a]] as a contract
change. The collection and the spec are not edited to make the real run pass.

## Done when
- All three pass for every data set on the real service in CI, and the same Bruno collection still passes on the fake.
```

## Stub

```markdown
**Path.** <trigger> → <outcome>.

**Exists already.** <what the prototype or an earlier scenario gives>

**New here.** <new endpoint, new entity, first write from the UI, first aggregate…> <links to decisions it needs>

**Data sets to add.** <values the techniques turned up for this path while other scenarios were detailed>

**To shape.** <open questions>

_This is a stub. Shape it into a scenario with lanes like [[SC-01]] before work starts._
```

Labels: `scenario`, `shaping`. Blocked by the scenario it builds on.
