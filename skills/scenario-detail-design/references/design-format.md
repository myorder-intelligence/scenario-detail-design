# The design directory

```
<design-dir>/
  design.json          written by you
  issues/<KEY>.md      written by you, one per issue
  data/<SC-KEY>.md     written by you, one per detailed scenario: data sets, records, EP, BV, ST, seed and cleanup
  created.json         written by `create`: key → issue number (keep it; it makes re-runs safe)
  out/                 written by `check` and `preview`: manifest.json, plan.md, preview/, commands.txt
```

## design.json

```json
{
  "repo": "owner/name",
  "epic": "E0",
  "labels": {
    "epic":             ["5319e7", "Index of a body of work"],
    "scenario":         ["0e8a16", "One user path, designed and tested end to end"],
    "foundation":       ["1d76db", "Set-up that scenarios build on"],
    "decision":         ["fbca04", "A question to answer; blocks named issues"],
    "shaping":          ["d4c5f9", "Not ready to start: needs shaping or an answer"],
    "lane:contract":    ["c5def5", "Contract and test data"],
    "lane:fake-api":    ["c5def5", "Fake API and API flows"],
    "lane:ui":          ["c5def5", "UI and UI tests"],
    "lane:domain":      ["c5def5", "Domain rules and their unit tests"],
    "lane:repository":  ["c5def5", "Repositories, query builders, persistence tests"],
    "lane:gateway":     ["c5def5", "Gateways and their integration tests"],
    "lane:service":     ["c5def5", "Services, controllers, component tests"],
    "lane:e2e":         ["c5def5", "Runs against the real service"],
    "blocked:language": ["b60205", "Waits for the backend language decision"]
  },
  "existing_labels": [],
  "milestones": {
    "M0 Foundations": "Decisions and set-up every scenario builds on",
    "M1 Core": "The scenarios detailed in this batch"
  },
  "rules": {
    "must_not_depend": [
      { "lanes": ["a", "b", "c"], "keys": ["F1", "F2", "F3", "F4", "F5", "F6"],
        "on": ["D1", "F7", "F8"], "forbid_labels": ["blocked:language"],
        "why": "contracts, fake API and UI need no backend language" }
    ],
    "must_depend": [
      { "lanes": ["d", "e", "f", "g", "h"], "on": ["D1"], "label": "blocked:language",
        "why": "backend code waits for the language decision" }
    ],
    "deny": [
      { "pattern": "\\bORD\\d{6,}\\b", "allow": "^TESTORD", "why": "order id without the TEST prefix" }
    ]
  }
}
```

- `labels`: created (or updated) by `setup`. `existing_labels`: labels the repo already has that issues may use.
  Check the repo first (`gh label list`) and reuse a label that already means the same thing.
- `milestones`: created by `setup` if missing. Stubs go in later milestones.
- `rules` are optional and are how the design's promises get proved:
  - `must_not_depend`: the selected issues (lanes by letter, plus any keys) must not be blocked, even through other
    issues, by any key in `on`, and must not carry `forbid_labels`.
  - `must_depend`: the selected issues must be blocked, directly or through others, by every key in `on`, and carry
    `label` if given. Drop this rule when the language is already chosen.
  - `deny`: a regular expression that must not appear in any body, with an optional `allow` for the test form.
    Use it for identifiers that look real and for the project's personal-data field names.

## issues/<KEY>.md

```markdown
---
key: SC-02a
title: SC-02a · Contract + test data: a return inside the window
type: lane
lane: a
parent: SC-02
blocked_by: SC-01a, F2
labels: lane:contract
milestone: M1 Core
---

Part of [[SC-02]]. Lane `a`.

…body…
```

| Field | Values |
|---|---|
| `key` | short and stable: `E0`; `D1`…; `F1`…; `SC-01`…; lanes `SC-01a`… |
| `title` | begins with the key, then ` · `, then the lane prefix and what it is about. The epic's title needs no key |
| `type` | `epic` · `decision` · `foundation` · `scenario` · `lane` · `stub` · `data` (a scenario's test-data issue). A scenario that is only listed, not detailed, is a `stub` |
| `lane` | lanes only: the single letter `a` to `h`. The names are labels: `lane: h` with label `lane:e2e` |
| `parent` | the epic for decisions, foundations, scenarios and stubs; the scenario for lanes |
| `blocked_by` | keys, comma-separated; direct blockers only |
| `labels`, `milestone` | names from `design.json` |

The front matter is read line by line (`name: value`); values are plain text, lists are comma-separated. No YAML
features beyond that.

In bodies:

- `[[KEY]]` becomes `#number` when posted. Not replaced inside fenced code blocks, so Mermaid shapes are safe.
- `<!-- include: data/SC-03.md#Data sets -->` is replaced by that `##` section of the file (without the heading
  line); `<!-- include: data/SC-03.md -->` by the whole file. Expanded before every check and when posting. Sections and their contents: `references/test-data.md`.
- `<!-- index -->` in the epic is replaced by the generated index: decisions, foundations, a scenario × lane table
  (with a "Test data" column when there are test-data issues),
  stubs, and two Mermaid dependency graphs.

## What `check` enforces

Errors (nothing is written until they are gone): duplicate or missing keys; unknown parent, blocker, label,
milestone or `[[reference]]`; an issue with no parent; a cycle; a bare `@mention` or bare `#number` outside code; an
email address that is not at `example.com` or a `.test` / `.invalid` domain; a `deny` pattern; a lane or foundation
with no "Done when"; a scenario with no lanes, or with lanes but no lane `a`; a lane not blocked by its lane `a`;
any broken `must_depend` / `must_not_depend` rule.

Test data (errors): an include whose file or heading is missing; a scenario with no data set id (`TD-SC-03-1`) or
without the "Equivalence partitions", "Boundary values" or "State transitions" sections; a lane without a
`## Test data` section, or whose section names no data set of its scenario or says nothing about seeding and
cleanup; a lane that names a data set of another scenario; a data set of the issue's own scenario that no data set
table defines; a data file not named after a scenario, or defining a data set of another scenario.

Warnings (fix or be able to explain): a decision without "Question", "Blocks" or "Who answers"; a scenario without
"Test data" or "Done when"; a lane missing its usual in-scenario blocker (`c` on `b`; `g` on `d`; `h` on `c`, `e`,
`f`, `g`); a lane `g` that waits for `e` or `f`.

It also removes blockers already implied by another blocker, and works out the creation order.

## Commands

| Command | Network | Does |
|---|---|---|
| `check <dir>` | no | validates; writes `out/manifest.json` and `out/plan.md` (table of all issues, what can start today, dependency graphs) |
| `preview <dir> [--start N]` | no | renders every issue as it would be posted into `out/preview/NNN-KEY.md`, with placeholder numbers, and lists the `gh` commands in `out/commands.txt`. This is the dry run |
| `setup <dir>` | GitHub | labels and milestones |
| `create <dir> [KEY…]` | GitHub | creates what is not in `created.json`, in order, with parent and blocked-by links |
| `finalize <dir>` | GitHub | rewrites every body with real numbers and fills the index |
| `verify <dir>` | GitHub, read only | titles, labels, milestones, sub-issues, blocked-by and leftover draft markers against the design |

`ISSUES_PAUSE` (seconds, default 1.2) is the pause between writes; leave it unless GitHub rate-limits.
