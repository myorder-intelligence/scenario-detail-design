# scenario-detail-design

An agent skill that turns a service idea, spec or prototype into a **detail design written as GitHub issues**: one
scenario at a time, tests designed before code, and every issue linked so people (or agents) can work in parallel.

It writes no code. The issues are the result.

## What you get

- **An index issue** with the architecture, the test strategy and what is still undecided.
- **One parent issue per scenario** (one path through the system), with one sub-issue per layer: contract, fake API,
  UI, domain rule, repository, gateway, service, and a final run on the real service.
- **One set of synthetic test data per scenario**, used unchanged by the unit, integration, component, API and UI tests.
  Values are chosen with equivalence partitioning, boundary values and state transitions.
- **"Blocked by" links** that a script checks, and a list of what can start today.

```
a contract + test data ─┬─► b fake API + Bruno ──► c UI + Playwright ───┐
                        ├─► d domain rule ──► g service + controller ───┤
                        ├─► e repository + query builder ───────────────┼─► h real service run
                        └─► f gateway ──────────────────────────────────┘
```

## Install

The skill is the folder `skills/scenario-detail-design`. Copy it to where your agent looks for skills. For Claude Code:

```bash
git clone https://github.com/myorder-intelligence/scenario-detail-design.git
cp -R scenario-detail-design/skills/scenario-detail-design ~/.claude/skills/
```

Needs Python 3.9 or later. Posting to GitHub also needs the `gh` command line tool, 2.95 or later.

## Use

Point the agent at a spec and ask, for example:

> Do the detail design for this service as GitHub issues in owner/repo. The spec is in spec.md. Detail the first two
> scenarios and leave the rest as stubs. Dry run: write the drafts to files so I can review them first.

The skill drafts the issues as files, checks them, and shows you a preview. It posts to GitHub only after you say yes.

The script also works without an agent:

```bash
python3 skills/scenario-detail-design/scripts/issues.py check <design-dir>     # validate; no network
python3 skills/scenario-detail-design/scripts/issues.py preview <design-dir>   # render every issue; no network
```

## Learn the method

**Slides:** [`slides/`](slides/) is a course of 78 slides in English and Thai, with speaker notes, for teaching the ideas behind the
skill.

**Videos:** nine short episodes in Thai, with Thai subtitles you can turn on. The voice is a computer copy of the author's
voice.

| | Episode | In English | Length |
|---|---|---|---|
| 1 | [หนึ่งวินาทีที่ทีมเข้าใจไม่ตรงกัน](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-1.th.mp4) | The one second we disagree about | 2:38 |
| 2 | [แบ่งงาน](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-2.th.mp4) | Cut the work | 2:15 |
| 3 | [ตกลงกันก่อน](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-3.th.mp4) | Agree first | 2:13 |
| 4 | [ข้อมูลก่อนโค้ด](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-4.th.mp4) | Data before code | 4:03 |
| 5 | [บอกสิ่งที่ยังไม่รู้](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-5.th.mp4) | Say what you don't know | 1:54 |
| 6 | [เบื้องหลัง: เล็กและมีเทสต์](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-6.th.mp4) | Behind the scenes: small and tested | 2:59 |
| 7 | [เบื้องหลัง: รวมบ่อยและเฝ้าดู](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-7.th.mp4) | Behind the scenes: joined and watched | 2:02 |
| 8 | [มองไปข้างหน้า](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-8.th.mp4) | Looking ahead | 2:00 |
| 9 | [ลงมือใช้](https://github.com/myorder-intelligence/scenario-detail-design/releases/download/videos-v1/episode-9.th.mp4) | Use it | 2:11 |

## Tests

```bash
python3 -B -m unittest discover -s skills/scenario-detail-design/scripts -p 'test_issues.py'
```

## Credits

The layers and test levels follow Toby Clemson,
[Testing Strategies in a Microservice Architecture](https://martinfowler.com/articles/microservice-testing/).

## Licence

[MIT](LICENSE)
