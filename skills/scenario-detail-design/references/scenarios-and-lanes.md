# Scenarios and lanes

## Contents

1. Choosing scenarios
2. The scenario file
3. Reference fixtures and how to choose data
4. Lanes
5. Dependency rules
6. Fake API (Mountebank)
7. API flows (Bruno)
8. UI tests (Playwright, page objects)
9. The real service run

## 1. Choosing scenarios

A scenario is **one walk path**: the same steps in the same order, the same kind of outcome (same status code and
answer shape, the same things stored or not stored). Name it for what happens ("A booking that does not overlap is
confirmed"), not for a layer ("Add the booking table"). Different values that walk the same path are **data sets of
one scenario**, not separate scenarios; a value that walks another path is another scenario (`references/test-data.md`).

Order that works:

1. **Walking skeleton.** The thinnest path that goes in at one edge and out at the other (a thing is created; it can
   be read back). It has almost no rule, and proves every layer and every test level connects.
2. **The main rule**, path by path: the accepted path, then the refused path. The boundary between them is tested
   on both sides, each value in the scenario whose path it walks.
3. **The whole happy journey.**
4. **The other paths** (late, over the limit, each state transition). A path seen at several moments in time is one
   scenario with several steps.
5. **Untidy input:** rejected input, duplicates, events out of order, unknown codes, an outside system slow or down.

Every later scenario depends on the skeleton's service lane; apart from that, keep scenarios independent of each
other wherever the paths really are independent, and say which are.

Scenarios you are not detailing now become **stubs**: path, what exists already, what is new, what must be shaped,
and "Data sets to add" (values the techniques turned up for this path while detailing other scenarios). A stub is
still an issue, so the idea is not lost and its dependencies show on the graph.

## 2. The scenario file

One file per scenario, in `contracts/scenarios/`. It is the machine-readable form of the scenario's data file
(`data/SC-xx.md` in the design): the steps once, with variables, and the data sets that fill them. Every test level
reads it.

```json
{
  "id": "SC-03",
  "title": "A booking that does not overlap is confirmed",
  "actor": "employee",
  "fixtures": ["office-lisbon", "rooms-basic"],
  "steps": [
    {
      "name": "booked",
      "clock": "${clock}",
      "seed": "${seed}",
      "given": { "messages": [] },
      "job": false,
      "checks": [
        {
          "when": { "method": "POST", "path": "/v1/bookings",
                    "headers": { "X-User-Id": "${user}" },
                    "body": { "room_id": "TESTROOM-B", "start": "${start}", "end": "${end}", "attendees": 3 } },
          "then": {
            "http": 201,
            "body": { "state": "confirmed", "booking_id": "${expected_id}" },
            "screen": { "confirmation": "Booked", "slot": "${expected_slot_text}" }
          }
        }
      ]
    }
  ],
  "data_sets": [
    { "id": "TD-SC-03-1", "chosen_by": "EP: no overlap",
      "vars": { "clock": "2030-06-10T11:00:00+01:00", "seed": { "bookings": [] }, "user": "TESTUSER-031",
                "start": "2030-06-11T16:00:00+01:00", "end": "2030-06-11T17:00:00+01:00",
                "expected_id": "TESTBKG-0311", "expected_slot_text": "Tue 11 Jun 2030, 16:00–17:00" } },
    { "id": "TD-SC-03-2", "chosen_by": "BV: on the end of another booking",
      "vars": { "clock": "2030-06-10T11:00:00+01:00",
                "seed": { "bookings": [ { "booking_id": "TESTBKG-0320", "room_id": "TESTROOM-B",
                                          "start": "2030-06-11T14:00:00+01:00", "end": "2030-06-11T15:00:00+01:00",
                                          "state": "confirmed" } ] },
                "user": "TESTUSER-032", "start": "2030-06-11T15:00:00+01:00", "end": "2030-06-11T16:00:00+01:00",
                "expected_id": "TESTBKG-0321", "expected_slot_text": "Tue 11 Jun 2030, 15:00–16:00" } }
  ]
}
```

- Every data set runs through every step. A step runs in this order: set `clock`; seed the step's `seed`; hand over
  `given.messages`; run the scheduled job when the step asks; then each check.
- `then.body` is a **partial match**: listed fields must be equal, others are free. A later scenario can then add a
  field without breaking an earlier one.
- `then.screen` holds the words the UI test looks for, keyed by the page object's method name.
- Adapt the shape to the service (a service with no messages has no `given.messages`), but keep the ideas: steps once,
  data sets many; given, when, then; partial match; one file read by every level.

Who reads it (each reader iterates over `data_sets`):

| Reader | Takes |
|---|---|
| Fake API generator | one stub per data set and check, picked by `X-Scenario`, `X-Scenario-Step`, `X-Scenario-Data` |
| Bruno data file | one row per data set (and check) |
| Playwright fixture | `then.screen` with the variables filled, one test per data set |
| Component test (scenario runner) | everything, in step order, once per data set |
| Unit, repository and gateway tests | the data sets' values, through a generated `TestData` module or the data file's tables |

## 3. Reference fixtures and how to choose data

Scenario data is scenario-scoped (`references/test-data.md`). Only **reference fixtures** are shared:

- **Small and shared.** One office, one route, one price list that all scenarios can read. Put them in the
  scenario-format foundation as tables; `reset` loads them. A scenario that needs something different defines it in
  its own data, with its own ids.
- **Made up, and marked so.** Reference numbers that are not real statistics say "test fixture, not real".
- **Easy sums.** Choose values so that a person can check the expectation in their head, and write the sum in the
  issue ("2 working days from Tue 09:10 → Thu 23:59:59").
- **Fix the calendar.** Name the week the scenarios happen in, with the time zone. Check the weekday of every date
  you write; a wrong weekday makes the whole table suspect.
- **Where two readings of a rule give the same answer, say so**, and add a data set where they differ. Open
  readings go to a decision issue; the fixtures carry one profile per reading so either answer is already tested.
- **Recompute before posting.** Go through every expected number once more against the rule. Mistakes here are the
  most expensive ones in the whole design.

## 4. Lanes

| Lane | Title prefix | Label | Produces | Tests it owns |
|---|---|---|---|---|
| `a` | Contract + test data | `lane:contract` | DTOs, messages and entities field by field; one worked JSON example per data set; the scenario file with its data sets; the generated `TestData` module; seed records for the test endpoints | the validator passes |
| `b` | Fake API + Bruno flow | `lane:fake-api` | generated stubs; one Bruno collection for the flow; the generated data file | API flow on the fake; responses match OpenAPI |
| `c` | UI + Playwright | `lane:ui` | the screen or the change to it; page-object methods; one spec | UI test on the fake; formatter unit tests |
| `d` | Domain rule | `lane:domain` | the rule: operations (in, out) | sociable unit tests, table-driven over the scenario's data sets |
| `e` | Repository + query builder | `lane:repository` | port operations, the double, the reference-store adapter, migration, query builder | repository contract suite on the double and the real store; query-builder unit tests |
| `f` | Gateway | `lane:gateway` | port and adapter for one outside system; the mapping from their shape to ours | mapper unit tests; integration: success, error, timeout, malformed, and a proof that fields we must not keep are dropped |
| `g` | Service + controller | `lane:service` | the use case as numbered steps; the controller | solitary unit tests (repositories, gateways, clock mocked; domain real); in-process component test from the scenario file |
| `h` | Real service run | `lane:e2e` | composition root with real adapters | out-of-process component test; the Bruno collection from `b` and the spec from `c`, **unchanged**, on the real service |

A scenario only gets the lanes it changes. Say in the scenario parent which lanes it has and what each touches.

**Every lane runs all of its scenario's data sets.** Its `## Test data` section has the "at a glance" table, a link
to the scenario's test-data issue for the full cards, and how its level seeds and cleans up
(`references/test-data.md` §5). The person who takes the lane writes the tests from the data sets, then the code.

## 5. Dependency rules

```
a contract + test data ─┬─► b fake API + Bruno ──► c UI + Playwright ──────────────┐
                        ├─► d domain rule ──► g service + controller ──────────────┤
                        ├─► e repository + query builder ──────────────────────────┼─► h real service run
                        └─► f gateway ─────────────────────────────────────────────┘
```

- `a` is the only gate inside a scenario. Every other lane is blocked by it, directly or through another lane.
- `c` waits for `b` (it needs the fake to run against).
- `g` waits for `a` and for its rule `d`, **not** for `e` or `f`: it codes against the ports with test doubles. The
  real adapters meet the service in `h`.
- `h` waits for `c` (or `b` when there is no UI), `e`, `f`, `g`, and the skeleton scenario's `h`.
- **Across scenarios:** each later scenario's `a` waits for the earlier `a` it extends; each `g` waits for the
  skeleton's `g`. Scenarios whose paths are independent have no link between them.
- **Foundations:** `a` waits for the contract base and the scenario format; `b` for the fake-API and Bruno
  harnesses; `c` for the UI shell and the Playwright harness; `d`–`g` for the backend skeleton; `e`, `f`, `h` for
  the integration harness.
- **Decisions:** block the smallest set. An open backend language blocks the backend skeleton (and so lanes
  `d`–`h` through it) and must not reach `a`, `b`, `c`. Encode both as rules in `design.json` so `check` proves it.
  An open store blocks only the adapters, and not even those if a reference store is proposed.
- List only the direct blockers; the script removes the ones already implied.

## 6. Fake API (Mountebank)

A fake of **our own** API, generated from the scenario files and never written by hand.

- **Stateless.** A test says where it is with three request headers, `X-Scenario`, `X-Scenario-Step` and
  `X-Scenario-Data` (the data set id). One stub per data set and check: predicates on method, path, query and the
  headers; the response is `then.http` and the full example body with that data set's values. The real service
  ignores the headers. Headers, not a shared clock in the fake, so UI tests can run in
  parallel and no injected script is needed.
- The test-control endpoints (reset, seed, clock, messages, job, data cleanup) answer 204, so the same flow runs on
  the fake and on the real service.
- A default stub answers `501` with the method and path, so a missing stub is obvious.
- Every stub body is checked against OpenAPI when generated.
- Mountebank also plays **remote** services in gateway integration tests and out-of-process component tests.
- Check the current package, repository and config options in Mountebank's docs before writing them into the
  harness issue, with the date; note what could not be confirmed.

## 7. API flows (Bruno)

- **One collection per scenario**, `api-tests/SC-xx-<name>/`: seed (with the data set), clock, given, job, the request
  under test, then cleanup (delete by the data set's id prefix).
- **The script holds no data.** Requests and assertions use variables only; the values come from a data file
  generated from the scenario file, **one row per data set**, so `bru run` iterates over the data sets. No literal
  identifier, time or expected value in a `.bru`.
- **Two environments, one collection:** `fake` (Mountebank) and `local` (the real service in test mode). The same
  run with a different `--env`.
- Check the `bru run` flags for data files and environments in Bruno's docs, with the date.

## 8. UI tests (Playwright, page objects)

1. **Specs never call Playwright directly.** No locators, clicks or waits in a spec; only page-object methods, so a
   spec reads as the steps a person takes:

   ```
   for (const data of scenario('SC-02').dataSets) {
     test(`SC-02 a return inside the window is approved: ${data.id}`, async ({ app, seed }) => {
       await seed(data);                                   // test endpoints, never the UI; cleaned up after
       const page = await app.returns.request(data.orderId);
       await page.expectState(data.screen.state);
       await page.expectRefund(data.screen.refund);
     });
   }
   ```
2. **Page objects use `data-testid` only** and expose what the user sees (`expectState`), not how it is built.
3. **Expected words come from the scenario file** (`then.screen`), not from the spec.
4. **Two targets, one suite.** `TARGET=fake`: UI + Mountebank, tests in parallel. `TARGET=real`: UI + the service
   in test mode; the `seed` fixture calls reset, seed, clock, messages and job before each test and cleans up
   after it, tests in series.

Each UI lane lists the new page-object methods by name. A lint rule or review check rejects a spec that imports
Playwright's `page` API.

## 9. The real service run

Lane `h` closes a scenario: the composition root is wired with the real adapters, the scenario runner drives the
built artefact, and the Bruno collection and Playwright spec written against the fake run against the real service
without a change. Write the rule into every `h` issue: a difference is fixed in the service, or goes back to lane
`a` as a contract change; the collection and the spec are not edited to make the real run pass.
