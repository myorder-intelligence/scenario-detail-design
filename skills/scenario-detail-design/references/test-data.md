# Test data: scenario-scoped data sets, used at every test level

Read this before writing any scenario or lane. The test data is not an appendix of the design; it is the design of
the tests, and the tests come before the code.

## Contents

1. The rules
2. A scenario is one walk path; its data sets are the rows that walk it
3. Choosing the data sets: equivalence partitioning, boundary values, state transitions
4. Synthetic data that looks real
5. The data file of a scenario
6. Seed and cleanup at each level
7. How each level runs every data set
8. Keeping the copies the same: includes
9. Checklist

## 1. The rules

- **Test data is scenario-scoped.** Each scenario owns its data. Nothing of one scenario's data is used by another
  scenario's tests; shared reference data (rooms, stations, price lists) is a fixture, named as such.
- **One scenario, one walk path, one or more data sets.** All data sets of a scenario go through the same steps and
  end in the same kind of outcome; only the values differ. When a value takes a different path (refused instead of
  accepted, pending instead of matched), it belongs to the scenario of that path.
- **Every data set runs at every test level.** The unit test, the repository test, the component test, the Bruno
  flow, the fake API and the Playwright spec all run the same data sets. That is what "the same data on each layer"
  means, and it is cheap because the steps do not change between rows.
- **Backend and frontend in one row.** Each record shows its stored form (row, message, outside answer) *and* how it
  appears outside (API field values, words on screen). The UI and the backend agree by construction.
- **One home for the full data, a summary everywhere.** The scenario's test-data issue holds every value. Each lane
  carries the "at a glance" table (every data set, why, the key input and result) and its own seed and cleanup, and
  links to the test-data issue for the full cards. One click, never a hunt across issues.
- **Test first.** The lane's tests are written from the data sets, seen to fail, then the code is written.

## 2. A scenario is one walk path; its data sets are the rows that walk it

Think of a scenario as an outline and its data sets as the examples table:

```
Scenario SC-03 · A booking that does not overlap is confirmed
  Steps:   seed the room and the existing bookings → POST /v1/bookings → 201 confirmed → the day shows it taken
  Data sets (same steps, different values):
    TD-SC-03-1  free day                          16:00–17:00, nothing booked
    TD-SC-03-2  touching the end of another       15:00–16:00 after 14:00–15:00        (boundary: on)
    TD-SC-03-3  one minute after another ends     15:01–16:00 after 14:00–15:00        (boundary: just after)
    TD-SC-03-4  same time in another room         14:00–15:00 in TESTROOM-A            (partition: other room)

Scenario SC-04 · An overlapping booking is refused
  Steps:   seed → POST /v1/bookings → 409 BOOKING_OVERLAP → nothing saved, no calendar call
  Data sets:
    TD-SC-04-1  partial overlap                   14:30–15:30 vs 14:00–15:00
    TD-SC-04-2  one minute before the end         14:59–16:00 vs 14:00–15:00           (boundary: just before)
    TD-SC-04-3  inside                            14:15–14:45 vs 14:00–15:00           (partition: inside)
```

The boundary between the two scenarios (15:00) is tested on both sides, each value in the scenario whose path it
walks. Nothing is lost when a technique turns up a value of another path: write it into that scenario's data, or
into a stub's "Data sets to add" if that scenario is not detailed yet.

How to tell "same path": the same steps are called in the same order, the same kind of answer comes back (same
status code and same shape), and the same things are stored or not stored. Different values in the answer are fine.

## 3. Choosing the data sets

The techniques decide *which* rows a scenario needs. Each data set row says which technique chose it.

### Equivalence partitioning (EP)

For each input the rule reads, split its values into classes the rule treats alike. One data set per class is
enough, because any other value of the class behaves the same. Classes that walk this scenario's path become data
sets here; classes that walk another path go to that scenario.

| Input | Class | Path | Representative | Where |
|---|---|---|---|---|
| requested interval vs existing booking | no overlap, same room | confirmed | 16:00–17:00 | TD-SC-03-1 |
| same | same time, other room | confirmed | 14:00–15:00 in `TESTROOM-A` | TD-SC-03-4 |
| same | partial overlap | refused | 14:30–15:30 | SC-04 (TD-SC-04-1) |
| same | inside | refused | 14:15–14:45 | SC-04 (TD-SC-04-3) |

Also partition what can break the input: empty, missing, unknown id, wrong format, another time zone. Those are
usually their own "rejected input" scenario (a 400 path), with one data set per class.

### Boundary value analysis (BV)

For each limit (a number, a time, a length, a count, a date), take the value **on** the limit and **just past it on
each side**, with the smallest step the input has (1 minute, 1 cent, 1 metre, 1 second); write the step down, it is
part of the rule. Usually the two sides walk different paths, so the boundary values are spread over two scenarios:
that is expected, and each scenario's data says which side it holds.

**Every other rule must still hold for the value.** A boundary value that breaks a second rule walks that rule's path, and
its expected answer changes. If the spec allows starts only on 15-minute marks, the step is 15 minutes and "just after
15:00" is 15:15; 15:01 is a rejected input. The table below is for a service with a 1-minute step: take the step, the
limits and the values from your own spec, never from the examples on this page.

| Limit | Value | Side | Path | Where |
|---|---|---|---|---|
| new start vs existing end 15:00 (step 1 minute) | 14:59 | just before | refused | SC-04 (TD-SC-04-2) |
| same | 15:00 | on | confirmed | TD-SC-03-2 |
| same | 15:01 | just after | confirmed | TD-SC-03-3 |

Where the source is unclear about a limit ("until 2 h before": inclusive?), the boundary data set is where it shows:
put it in the scenario of the proposed reading, mark it *to confirm*, and point at the decision issue.

### State transition (ST)

When an entity has a lifecycle (booking, order, quote, payment, parcel), draw its states and events once, in the
index or the contract foundation, and number the transitions. Each scenario says which transition(s) it walks; its
data sets put the entity in the "from" state through the seed.

```mermaid
stateDiagram-v2
    [*] --> confirmed: T1 book
    confirmed --> cancelled: T2 cancel ≥ 2 h before
    confirmed --> cancelled_late: T3 cancel < 2 h before
    confirmed --> started: T4 start time passes
```

| Transition | From | Event | To | Scenario |
|---|---|---|---|---|
| T1 | (none) | book | confirmed | SC-03 |
| T2 | confirmed | cancel, 2 h or more before | cancelled | SC-08 |
| T3 | confirmed | cancel, less than 2 h before | cancelled_late | SC-09 |
| refused | cancelled | cancel | (unchanged), 409 | SC-10 |
| refused | started | cancel | (unchanged), 409 | SC-10 |

Fill the state × event table: every cell is a transition, "refused" (with the answer) or "impossible". Valid
transitions are one scenario each; refused events that share a path (409, nothing changes) can be one scenario with
one data set per from-state. In the scenario's data file, the State transitions section names the transition, the
from-state each data set seeds, and the to-state it expects. When the entity in the scenario has no lifecycle (a pure
calculation), write "Not applicable: <why>" under the heading; keep the heading.

### How many data sets

One per equivalence class and one per boundary side that walk this path, plus one per from-state for a transition.
A branch of the rule that today's real values never reach (rounding that the current prices never trigger, a cap no
real order hits) still gets a data set, on a clearly labelled test price list or profile: the branch is code, and
code nobody tests breaks the day the prices change.
Add a row only when it can fail differently from the rows already there. Three to six rows per scenario is typical;
more usually means two paths are hiding in one scenario.

## 4. Synthetic data that looks real

Tests never use real data: not a copy, not a masked copy, not one row "just to try". Every record is made for the test. It
must still look real, or the tests pass on data the system will never see. The rule: **real in everything except identity.**

| Part | Rule |
|---|---|
| Fields | the real names, types, lengths and empty values |
| Codes and places | ones that exist (public reference data): status codes, postcodes, currencies |
| Order | a history that can happen, in the order it happens |
| Times | gaps that can happen, the right weekday, the time zone |
| Mess | what the real source does wrong: duplicates, late or out-of-order messages, missing fields |
| Amount | only for load tests: the known totals per day and in the busiest hour |
| **Identity** | **plainly fake**: `TEST…` ids, "Test customer 01", `example.com`; leave out what the system does not keep |

The steps, with their names in test data management:

1. **Learn the shape** (profiling) from the source's documents, schema, code lists and totals. Look at groups, never at one
   person's record. What the documents do not say goes into the design as *to confirm*.
2. **Choose the values** with the techniques of section 3.
3. **Generate.** Scenario data by hand, with expected values worked out on paper. Load-test data with a generator and a fixed
   random seed, so every run gives the same rows. Never feed real rows to a generator or an AI to get "similar" ones.
4. **Share reference data** as one named fixture, from an official list.
5. **Check it** with the same format rules a real message passes, and against real-looking ids: put the pattern of a real id
   in `rules.deny` (for example `\\bORD\\d{6,}\\b`), so a pasted one fails `check`.
6. **Version it** in the repository beside the contract. A format change in the source changes the data in the same pull request.
7. **Set up and clean up** per data set (section 6).

**Why not mask or cut down a production copy?** Those are test data management techniques too, but the record still belongs to a
real person, it seldom holds the value on the limit, nobody worked out its right answer, and it cannot live in the
repository. If a project already does this, record it as a decision issue with an owner, not as a default.

**When a fake id has another shape than a real one** (a different length, no check digit), say so in the scenario that tests the
id's format, and make a decision issue: a length rule or a fixed-width column would refuse the test data.

## 5. The data file of a scenario

One file per detailed scenario in the design directory, named after the scenario: `data/SC-03.md`. Ids of its data
sets start with `TD-<scenario key>-` (`TD-SC-03-2`); the check script rejects a data set id from another scenario.
Keep these headings, because includes and the check use them:

Readers open these sections in every lane issue, so each must be easy to scan. A wide table whose cells hold a whole
response joined with "·" is hard to read; put one fact in each cell instead. The layout:

````markdown
## Data sets

**Path.** Seed → POST /v1/bookings → 201 confirmed → the day shows it taken.

Techniques: **EP** = equivalence partition, **BV** = boundary value, **ST** = state transition.

**Steps** (the same for every data set)

1. Seed the data set (`POST /internal/test/seed`); clock Mon 10 Jun 2030 11:00 +01:00 (Europe/Lisbon).
2. `POST /v1/bookings` with the data set's input.
3. Read `GET /v1/rooms/TESTROOM-B/day/2030-06-11`.

**At a glance**

| Data set | Why | Input | Status | State |
|---|---|---|---|---|
| TD-SC-03-1 | EP: no overlap | B 16:00–17:00, 3 people | 201 | confirmed |
| TD-SC-03-2 | BV: on (touching) | B 15:00–16:00 | 201 | confirmed |

<details><summary><b>TD-SC-03-2</b> · touching an earlier booking → confirmed</summary>

**Given** `TESTBKG-0320` B 14:00–15:00 confirmed.
**When** `TESTUSER-032` books B 15:00–16:00.

| Read | Field | Expected |
|---|---|---|
| POST answer | status | 201 |
| | `state` | `confirmed` |
| | `id` | `TESTBKG-0321` |
| day view | slots taken | 14:00–15:00, 15:00–16:00 |

**Screen:** "Booked" · "15:00–16:00".

</details>

## Records

| Id | Entity | Used in |
|---|---|---|
| `TESTROOM-B` | Room (reference fixture) | all |
| `TESTBKG-0320` | Booking | TD-SC-03-2, -3 |

- **`TESTBKG-0320`**: stored as `booking(TESTBKG-0320, TESTROOM-B, 2030-06-11 14:00+01, 15:00+01, confirmed)`;
  seen as "14:00–15:00 Booked".

## Equivalence partitions
## Boundary values
## State transitions
## Seed and cleanup
````

- **At a glance first**: one row per data set, short cells only, so a reader sees the whole set in one screen.
- **One card per data set** in `<details>`, with **Given**, **When**, a `Read | Field | Expected` table (one field per
  row) and a **Screen** line. Leave a blank line after `<summary>` and before `</details>`, or GitHub shows raw
  Markdown.
- **Write shared records once** (a small table above the cards); a card says only what differs.
- **Cells under about 80 characters.** Anything longer goes into a card, a list or its own small table.
- **Every value in full in its card**, never "as TD-1": a reader opens one card, not two.
- Use `###` or bold text inside a section, never `##`: includes cut the section at the next `##`.

Rules for the records:

- **Ids say what, which scenario and which data set**: `TESTBKG-0320` = booking 0 of data set 2 of SC-03. Ids never
  collide across scenarios, so scenarios run in parallel and cleanup deletes by prefix.
- **Synthetic, never real** (section 4). No real customer, order, phone, address or email. The identity is plainly fake; the
  rest looks like the real source.
- **Each data set is complete**: everything it needs is seeded by it (or is a named reference fixture). No data set
  relies on what another data set or scenario left behind.
- **Fixed time** per data set, with the time zone, at every level. Check the weekday of every date.
- **Both forms filled in.** With no UI, the **Screen** line becomes the outgoing message or the read API's answer.
- **Expected values worked out by hand**, with the sum in the scenario issue, and recomputed once before posting.

## 6. Seed and cleanup at each level

Every lane issue states how its tests put a data set in place and take it away. Use these unless the project already
has its own way:

| Level | Seed before each data set | Cleanup after | Isolation |
|---|---|---|---|
| Unit, domain | build the values from the data set constants (`TestData.SC03[1]`); no I/O | nothing | each test builds its own |
| Unit, service (mockist) | mocks return the data set's records; the clock mock returns its time | nothing | fresh mocks per test |
| Integration, repository | insert the data set's records through the repository (or a SQL fixture generated from the data file) inside a transaction | roll back; for tests that must commit (concurrency), delete by the data set's id prefix | no test reads rows it did not write |
| Integration, gateway | load a Mountebank imposter built from the data set's outside answers | delete the imposter | one port per test file |
| Component, in-process | fresh in-memory repositories filled with the data set; fixed clock | discard them | new service instance per data set |
| Component, out-of-process | `POST /internal/test/reset`, then `POST /internal/test/seed` with the data set | `POST /internal/test/reset` | data sets in series against one instance |
| API flow (Bruno) | first request of the iteration: `POST /internal/test/seed` with the data set id; clock set | last request: `DELETE /internal/test/data?prefix=<data set prefix>` (runs even after a failed step) | prefix per data set; on the fake both answer 204 |
| UI (Playwright) | the fixture seeds through the same test endpoints before each test, **never through the UI** | the fixture cleans up after each test | on the fake, headers pick the stubs; on the real service, tests in series |

- **Idempotent.** Seeding twice gives the same state; cleaning twice is harmless; a failed run does not poison the next.
- **Cleanup removes only this data set's records**, by id prefix. Reference fixtures are loaded by `reset` and shared.
- **Seed through the system's own edge at the outer levels** (test endpoints that call the real repositories), not by
  writing to the database behind the service, so the seed path is itself tested.
- The test endpoints exist only in test mode, and a test proves they are absent otherwise.

## 7. How each level runs every data set

The steps are written once; the data sets are iterated:

| Level | How it iterates |
|---|---|
| Unit, domain | a table-driven test over the data sets (`for each TD-SC-03-n`) |
| Unit, service | the same, mocks set from each data set |
| Integration, repository | the same, one transaction per data set |
| Component | the scenario runner runs the steps once per data set |
| Fake API | one stub per data set and check; a third header `X-Scenario-Data: TD-SC-03-2` picks the data set |
| API flow (Bruno) | one collection per scenario; the data file has one row per data set, so `bru run` iterates over them |
| UI (Playwright) | one spec per scenario; `for (const data of scenario('SC-03').dataSets) test(data.id, …)`; page-object calls only |

The scenario file (`contracts/scenarios/SC-03-*.json`) holds the steps once with variables, and a `data_sets` list
with the values and expected results; every reader above takes the data sets from it.

## 8. Keeping the copies the same: includes

The data is written once, in `data/SC-03.md`, and copied into issues when they are posted, so no copy can drift.
The data file has a `## Data sets` section (path, steps, shared records, **at a glance**) and a `## Data set details`
section (the cards and the notes on how numbers are worked out), then Records, the three technique sections and Seed
and cleanup.

- The **test-data issue** `SC-03-data` (`type: data`, parent the scenario, label `test-data`) includes every section.
  Its "Done when": lane `a` has merged the scenario file with every data set; then the issue is closed with a link to
  the file, which is the source of truth from then on.
- The **scenario parent** and **every lane** include only `## Data sets`, then a link to the test-data issue.

In a lane draft:

```markdown
## Test data

All data sets of [[SC-03]] run in this lane; write their tests first.

<!-- include: data/SC-03.md#Data sets -->

**Full values: [[SC-03-data]].** Open the card of the data set you are working on.

### Seed and cleanup at this level

<the row of section 6 for this lane, made concrete>
```

`<!-- include: <file>#<heading> -->` inserts that `##` section without its heading line; `<!-- include: <file> -->`
inserts the whole file.

`check` fails when an included file or heading is missing; when a scenario (or its test-data issue, if it has one)
has no data sets, or lacks the Equivalence partitions, Boundary values or State transitions heading; when a lane has no `## Test data` section or
that section says nothing about seeding and cleanup; and when an issue names a data set id of another scenario.

## 9. Checklist

- [ ] Each detailed scenario is one walk path; its data sets differ only in values.
- [ ] Every data set says which technique chose it; EP, BV and ST sections present ("Not applicable: <why>" allowed).
- [ ] Values that walk another path are written into that scenario (or its stub), not dropped.
- [ ] Each data set is complete: seeded records, input, expected API answer, expected screen or message.
- [ ] Ids prefixed per scenario and data set; no record is copied or masked from a real one.
- [ ] The data looks real except its identity: existing codes, a possible order, possible times, and at least one data set
      with the mess of the real source where the path can meet it.
- [ ] Each detailed scenario has one test-data issue with every card; every lane's `## Test data` has the glance
  table, the link and its own seed and cleanup.
- [ ] Every expected value recomputed once more before posting, against **all** the rules of the spec, not only the one tested.
