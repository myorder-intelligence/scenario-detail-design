# Layers, contracts and tests

The structure follows Toby Clemson, "Testing Strategies in a Microservice Architecture" (martinfowler.com). If the
article page shows only the slide deck, the full text is at `…/articles/microservice-testing/fallback.html`.

## Contents

1. Layers and their rules
2. Three contracts fixed before code
3. Test strategy
4. Test-control endpoints and the clock
5. Folder layout
6. Foundations (the set-up issues)
7. Decisions that usually stay open

## 1. Layers and their rules

One folder per layer. Names are the user's; the article's names are in brackets.

| Layer | Holds | Rule |
|---|---|---|
| **Controller** (resources) | HTTP resources; message consumers; scheduled jobs | Validate, map DTO to domain and back, call one service. No business rule |
| **Service** | Use cases, one per thing the system does for someone | Coordinates domain, repositories and gateways. Depends on **ports** (interfaces) only, never on an adapter |
| **Domain** | Entities and pure rules | No I/O. Time is an argument, never read from the system clock |
| **Gateway** | Everything outside the service: other services, queues, third parties, the clock | One port and one adapter each. Outside field names stop here; fields we must not keep are dropped here |
| **Repository** | Reading and writing our own data, one per aggregate | The port is store-neutral. One adapter per store; an in-memory double for tests |
| **Query builder** | Lists, filters, summaries | Pure: a filter object in, a statement and its parameters out. One dialect per store |

Give every unit a name in the index (`OrderIntakeService`, `RefundRule`, `PaymentGateway`, `OrderRepository`,
`OrderListQuery`), so lanes can refer to them before they exist.

When one codebase runs in more than one role (for example an HTTP app and a message worker), say which controllers
belong to which role.

Loose coupling test: could two people build two neighbouring units on the same day without talking? If one needs
the other's code and not just its interface, a contract is missing.

## 2. Three contracts fixed before code

| Contract | Form | Owner |
|---|---|---|
| HTTP | OpenAPI: paths, request and response DTOs, error model | the contract foundation, extended by each scenario's lane `a` |
| Messages | JSON Schema per message, in **our own shape** with an envelope (`message_id`, `type`, `occurred_at`, `source`, `payload`) | the same |
| Ports | interface per gateway and repository: operation, in, out, errors | the backend skeleton foundation, extended by lanes |

Write each as tables while the language is open:

- **Request / response DTO:** field, type, required, note; then one worked JSON example taken from the scenario's data.
- **Entity:** field, type, note; which fields form the key; which are set by which scenario.
- **Port:** operation, in, out, error cases.

Upstream systems rarely send our shape. The gateway maps theirs to ours; a decision issue asks the owning team for
the real field names, and nothing else waits for that answer.

## 3. Test strategy

Put this table in the index issue, with the project's tools filled in.

| Test | Covers | Test doubles | Typical tool |
|---|---|---|---|
| Unit, sociable | Domain rules, query builders | none | the backend's test runner |
| Unit, solitary (mockist) | Services, controllers, gateway mappers: anything whose collaborators are a database or a third party | mocks for repositories, gateways and the clock; the domain stays real | the same |
| Integration: persistence | Repository + query builder | none: a real database in a container | a **repository contract suite**: the same tests run on the in-memory double and on each store adapter |
| Integration: gateway | Each gateway adapter: success, error, timeout, malformed answer | an emulator for queues; Mountebank plays the remote service | |
| Component, in-process | The whole service, message or request in to response out, one scenario file at a time | in-memory repositories, fake gateways, fixed clock | a scenario runner |
| Component, out-of-process | The built artefact with real adapters | real database, queue emulator, Mountebank for outbound calls | the same runner |
| Contract | The fake API and the real service answer alike | | the **same Bruno collection** against both; responses checked against OpenAPI |
| API flow | One collection per flow; data file apart from the script | | Bruno CLI |
| UI | The screens with the fake API; the same specs later with the real service | Mountebank | Playwright with page objects |

Solitary or sociable: use mocks when the unit's collaborators reach a database, a queue or a third party; use the
real thing when the collaborators are pure. A service test therefore mocks its repositories and gateways but lets
the real domain rule run.

The in-memory repository double is only trustworthy because the contract suite runs on it too. Say this in the
harness foundation.

## 4. Test-control endpoints and the clock

So the same API flow and UI test can drive both the fake and the real service, the service in test mode offers a
few endpoints (propose them; the user confirms):

| Endpoint | Does | On the fake |
|---|---|---|
| `POST /internal/test/reset` | empties the store, loads the reference fixtures | answers 204 |
| `POST /internal/test/seed` | writes one data set's records through the real repositories (idempotent) | 204 |
| `DELETE /internal/test/data?prefix=…` | deletes the records of one data set, by id prefix (idempotent) | 204 |
| `PUT /internal/test/clock` | sets the fixed time | 204 |
| `POST /internal/test/messages` | hands in the scenario's `given` messages | 204 |
| `POST /internal/test/<job>` | runs a scheduled job once | 204 |

They exist only when test mode is on, and a test proves they are absent otherwise. Time comes from a `Clock`
gateway everywhere; nothing reads the system clock, so a scenario can say "it is now Wednesday 14:00".

## 5. Folder layout (propose, adapt to the stack)

```
contracts/    openapi.yaml · messages/*.schema.json · scenarios/SC-xx-*.json · fixtures/*.json
backend/      controller/ service/ domain/ gateway/ repository/ query_builder/ · tests/{unit,integration,component}
frontend/     the UI
fake-api/     Mountebank config, generated from contracts/scenarios
api-tests/    Bruno, one collection per flow
ui-tests/     Playwright: pages/ (page objects) · specs/
```

## 6. Foundations (the set-up issues)

Pick what the project needs; each is one issue under the epic.

| Foundation | Needs the backend language? |
|---|---|
| Contract base: OpenAPI skeleton, error model, conventions, message envelope | no |
| Scenario data format, shared fixtures, validator | no |
| Fake API harness: Mountebank imposters generated from the scenario files | no |
| API test workspace: Bruno, one collection per flow, `fake` and `local` environments, generated data files | no |
| UI shell and an API client generated from OpenAPI | no |
| UI test harness: Playwright, page-object base, scenario fixture | no |
| CI: one stage per test level | no (stages are added as lanes land) |
| Backend skeleton: layers, ports, clock, composition root, test-control resources | yes |
| Integration and component harness: database container, queue emulator, repository contract suite, scenario runner | yes |
| Port of existing rules from a prototype, with the prototype's tests as the reference | yes |
| Reference data: the tables the rules read | yes (the loader), store decision for the adapter |

Everything marked "no" can start on day one. That is the point of writing the spec first.

## 7. Decisions that usually stay open

Each is a decision issue (template in `issue-templates.md`): backend language and framework; store (compare
candidates with the repository contract suite as the test bed; propose one reference store so work is not blocked);
the real field names of upstream messages; the reading of an ambiguous business rule; where reference data or
baselines come from; sign-in and roles.
