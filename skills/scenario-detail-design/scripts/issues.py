#!/usr/bin/env python3
"""Check a detail design written as issue drafts, preview it, and post it to GitHub.

    issues.py check    <design-dir>            validate, write out/manifest.json and out/plan.md      (no network)
    issues.py preview  <design-dir>            check, then render every issue as it would be posted   (no network)
    issues.py setup    <design-dir>            create the labels and milestones                       (GitHub)
    issues.py create   <design-dir> [KEY ...]  create issues in dependency order, parents and blockers linked (GitHub)
    issues.py finalize <design-dir>            rewrite bodies with real issue numbers, fill the index (GitHub)
    issues.py verify   <design-dir>            compare what is on GitHub with the design              (GitHub, read only)

The design directory holds `design.json` and `issues/<KEY>.md` (see references/design-format.md).
Only the standard library is used. `gh` 2.95 or later is needed for the GitHub commands.
"""
import json
import os
import pathlib
import re
import subprocess
import sys
import time

REF = re.compile(r"\[\[([A-Za-z0-9][A-Za-z0-9._-]*)\]\]")
FENCE = re.compile(r"(```.*?```|~~~.*?~~~)", re.S)
TYPES = ("epic", "decision", "foundation", "scenario", "lane", "stub", "data")
# Lanes a scenario may have, and what each normally waits for inside its own scenario.
LANE_EXPECTS = {"b": ["a"], "c": ["b"], "d": ["a"], "e": ["a"], "f": ["a"], "g": ["a", "d"],
                "h": ["c", "e", "f", "g"]}
DRAFT = "<!-- draft: links to other issues are filled in by finalize -->"
PAUSE = float(os.environ.get("ISSUES_PAUSE", "1.2"))  # seconds between GitHub writes
SAFE_MAIL = re.compile(r"@(example\.(com|org|net)|[\w.-]+\.(test|invalid|example))$", re.I)


def fail(msg):
    print(msg)
    sys.exit(1)


# ---------------------------------------------------------------- loading

def parse_issue(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{path.name}: no front matter (the file must start with ---)")
    head, sep, body = text[4:].partition("\n---\n")
    if not sep:
        fail(f"{path.name}: front matter is not closed with ---")
    meta = {}
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        name, colon, value = line.partition(":")
        if not colon:
            fail(f"{path.name}: front matter line without a colon: {line!r}")
        value = value.strip()
        if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[name.strip()] = value

    def many(name):
        return [v.strip() for v in meta.get(name, "").split(",") if v.strip()]

    return {
        "key": meta.get("key") or path.stem,
        "title": meta.get("title", ""),
        "type": meta.get("type", ""),
        "lane": meta.get("lane", ""),
        "parent": meta.get("parent") or None,
        "blocked_by": many("blocked_by"),
        "labels": many("labels"),
        "milestone": meta.get("milestone") or None,
        "body": body.strip() + "\n",
        "file": path.name,
    }


def load(design_dir):
    d = pathlib.Path(design_dir)
    cfg_path = d / "design.json"
    if not cfg_path.exists():
        fail(f"{cfg_path} not found")
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    files = sorted((d / "issues").glob("*.md"))
    if not files:
        fail(f"no issue drafts in {d / 'issues'}")
    issues = [parse_issue(f) for f in files]
    for i in issues:
        i["raw_body"] = i["body"]
        i["body"], i["include_errors"] = expand_includes(i["body"], d)
    return d, cfg, issues


INCLUDE = re.compile(r"<!--\s*include:\s*([^#\s>]+)(?:#([^>]*?))?\s*-->")


def section(text, heading):
    """The body of the `## heading` section (without its heading line), or None."""
    lines, out, inside = text.splitlines(), [], False
    for line in lines:
        if re.match(r"##\s", line):
            if inside:
                break
            inside = line[2:].strip().lower() == heading.strip().lower()
            continue
        if inside:
            out.append(line)
    return "\n".join(out).strip("\n") if inside or out else None


def expand_includes(body, d):
    """Replace <!-- include: file#heading --> with that section of a file in the design directory."""
    errors = []

    def sub(m):
        rel, heading = m.group(1), (m.group(2) or "").strip()
        f = (d / rel).resolve()
        if d.resolve() not in f.parents or not f.exists():
            errors.append(f"include {rel}: file not found in the design directory")
            return m.group(0)
        text = f.read_text(encoding="utf-8").strip("\n")
        if not heading:
            return text
        part = section(text, heading)
        if part is None:
            errors.append(f"include {rel}#{heading}: no such ## heading")
            return m.group(0)
        return part
    return INCLUDE.sub(sub, body), errors


TD_ID = re.compile(r"\bTD-([A-Z][A-Z0-9]*-\d+)-(\d+)\b")


def outside_fences(body):
    return FENCE.sub("", body)


# ---------------------------------------------------------------- checks

def check(cfg, issues):
    errors, warnings = [], []
    by_key = {}
    for i in issues:
        if i["key"] in by_key:
            errors.append(f"{i['key']}: duplicate key ({i['file']} and {by_key[i['key']]['file']})")
        by_key[i["key"]] = i
    epic = cfg.get("epic")
    labels, milestones = cfg.get("labels", {}), cfg.get("milestones", {})
    rules = cfg.get("rules", {})
    if not cfg.get("repo") or "/" not in cfg.get("repo", ""):
        errors.append("design.json: repo must be owner/name")
    if epic not in by_key:
        errors.append(f"design.json: epic {epic!r} has no issue draft")

    for i in issues:
        k = i["key"]
        if not i["title"]:
            errors.append(f"{k}: no title")
        if i["type"] not in TYPES:
            errors.append(f"{k}: type must be one of {', '.join(TYPES)}")
        if k != epic and not i["parent"]:
            errors.append(f"{k}: no parent (everything hangs under the epic or a scenario)")
        if i["parent"] and i["parent"] not in by_key:
            errors.append(f"{k}: unknown parent {i['parent']}")
        for b in i["blocked_by"]:
            if b == k:
                errors.append(f"{k}: blocked by itself")
            elif b not in by_key:
                errors.append(f"{k}: blocked by unknown {b}")
        for lab in i["labels"]:
            if lab not in labels and lab not in cfg.get("existing_labels", []):
                errors.append(f"{k}: label {lab!r} is not in design.json (labels or existing_labels)")
        if i["milestone"] and i["milestone"] not in milestones:
            errors.append(f"{k}: milestone {i['milestone']!r} is not in design.json")

        prose = outside_fences(i["body"])
        for r in REF.findall(prose):
            if r not in by_key:
                errors.append(f"{k}: reference [[{r}]] matches no issue")
        no_code = re.sub(r"`[^`\n]*`", "", prose)
        for m in re.findall(r"(?<![\w/`])@[A-Za-z][\w-]*", no_code):
            errors.append(f"{k}: bare mention {m} would notify a GitHub user; put it in backticks")
        for m in re.findall(r"(?<![\w&=/])#\d+\b", no_code):
            errors.append(f"{k}: bare issue number {m}; write [[KEY]] so the real number is filled in")
        for m in re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", i["body"]):
            if not SAFE_MAIL.search(m):
                errors.append(f"{k}: looks like a real email address ({m}); use example.com")
        for rule in rules.get("deny", []):
            for m in re.findall(rule["pattern"], i["body"]):
                hit = m if isinstance(m, str) else m[0]
                if rule.get("allow") and re.search(rule["allow"], hit):
                    continue
                errors.append(f"{k}: {rule.get('why', 'denied pattern')} ({hit})")

        # sections a reader needs before picking the issue up
        if i["type"] in ("lane", "foundation", "scenario", "data") and not re.search(r"done when", i["body"], re.I):
            (warnings if i["type"] == "scenario" else errors).append(f"{k}: no \"Done when\"")
        if i["type"] == "decision":
            for word in ("Question", "Blocks", "Who answers"):
                if word.lower() not in i["body"].lower():
                    warnings.append(f"{k}: decision without \"{word}\"")
        for e in i["include_errors"]:
            errors.append(f"{k}: {e}")
        # test data: scenario-scoped data sets, techniques, seed and cleanup in every lane
        own = i["key"] if i["type"] in ("scenario", "stub") else (i["parent"] if i["type"] in ("lane", "data") else None)
        for scen, _n in TD_ID.findall(i["raw_body"]):
            if i["type"] in ("lane", "data") and scen != own:
                errors.append(f"{k}: names data set TD-{scen}-{_n} of another scenario; a lane runs only its own "
                              "scenario's data sets")
        if i["type"] == "data":
            p = by_key.get(i["parent"] or "")
            if p and p["type"] != "scenario":
                errors.append(f"{k}: a test-data issue's parent must be a scenario, {p['key']} is a {p['type']}")
        if i["type"] == "scenario":
            # the full data lives in the scenario, or in its own test-data issue (type: data)
            homes = [i] + [j for j in issues if j["type"] == "data" and j["parent"] == k]
            if len(homes) > 2:
                errors.append(f"{k}: more than one test-data issue")
            home = homes[-1]
            body_l = home["body"].lower()
            if not TD_ID.search(home["body"]):
                errors.append(f"{home['key']}: no data sets (TD-{k}-1 …); include data/{k}.md#Data sets or write them here")
            for heading in ("Equivalence partitions", "Boundary values", "State transitions"):
                if heading.lower() not in body_l:
                    errors.append(f"{home['key']}: no \"{heading}\" section (write \"Not applicable: <why>\" if "
                                  "there is nothing to test)")
        if i["type"] == "lane":
            td = section(i["body"], "Test data")
            if td is None:
                errors.append(f"{k}: no \"## Test data\" section; a lane carries its scenario's data sets itself")
            else:
                if not TD_ID.search(td):
                    errors.append(f"{k}: \"## Test data\" names no data set of {i['parent']}")
                if "seed" not in td.lower() or "clean" not in td.lower():
                    errors.append(f"{k}: \"## Test data\" does not say how this level seeds and cleans up "
                                  "(say \"none, because …\" where that is the answer)")
        if i["type"] == "lane":
            p = by_key.get(i["parent"] or "")
            if p and p["type"] != "scenario":
                errors.append(f"{k}: a lane's parent must be a scenario, {p['key']} is a {p['type']}")
            if not re.fullmatch(r"[a-z]", i["lane"]):
                errors.append(f"{k}: a lane needs `lane: <letter>`")

    if errors:
        return errors, warnings, None

    # cycles, and an order in which parents and blockers come first
    order, state = [], {}

    def visit(k, path):
        if state.get(k) == 2:
            return
        if state.get(k) == 1:
            errors.append("cycle: " + " -> ".join(path + [k]))
            return
        state[k] = 1
        i = by_key[k]
        for dep in list(i["blocked_by"]) + ([i["parent"]] if i["parent"] else []):
            visit(dep, path + [k])
        state[k] = 2
        order.append(k)

    for i in issues:
        visit(i["key"], [])
    if errors:
        return errors, warnings, None

    def blockers(k, seen=None):
        seen = seen if seen is not None else set()
        for b in by_key[k]["blocked_by"]:
            if b not in seen:
                seen.add(b)
                blockers(b, seen)
        return seen

    # lanes: a is the only gate inside a scenario
    lanes = {}
    for i in issues:
        if i["type"] == "lane":
            lanes.setdefault(i["parent"], {})[i["lane"]] = i["key"]
    for i in issues:
        if i["type"] == "scenario" and i["key"] not in lanes:
            errors.append(f"{i['key']}: scenario with no lanes (make it a stub, or add lane a)")
    for sc, have in lanes.items():
        if "a" not in have:
            errors.append(f"{sc}: no lane a (contract + test data); the other lanes have nothing to code against")
            continue
        for letter, key in have.items():
            if letter == "a":
                continue
            up = blockers(key)
            if have["a"] not in up:
                errors.append(f"{key}: not blocked by its lane a ({have['a']})")
            for want in LANE_EXPECTS.get(letter, []):
                if want in have and have[want] not in up:
                    warnings.append(f"{key}: lane {letter} normally waits for lane {want} ({have[want]})")
            if letter == "g":
                early = [have[x] for x in ("e", "f") if x in have and have[x] in up]
                if early:
                    warnings.append(f"{key}: lane g waits for {', '.join(early)}; it can start on test doubles and leave "
                                    "the real adapters to lane h")

    def selected(rule, i):
        return (i["type"] == "lane" and i["lane"] in rule.get("lanes", [])) or i["key"] in rule.get("keys", [])

    for rule in rules.get("must_not_depend", []):
        for i in issues:
            if not selected(rule, i):
                continue
            bad = sorted(blockers(i["key"]) & set(rule["on"]))
            if bad:
                errors.append(f"{i['key']}: must not wait for {', '.join(bad)} ({rule.get('why', 'rule')})")
            for lab in rule.get("forbid_labels", []):
                if lab in i["labels"]:
                    errors.append(f"{i['key']}: must not carry label {lab} ({rule.get('why', 'rule')})")
    for rule in rules.get("must_depend", []):
        for i in issues:
            if not selected(rule, i):
                continue
            missing = sorted(set(rule["on"]) - blockers(i["key"]))
            if missing:
                errors.append(f"{i['key']}: must wait for {', '.join(missing)}, directly or through another issue "
                              f"({rule.get('why', 'rule')})")
            if rule.get("label") and rule["label"] not in i["labels"]:
                errors.append(f"{i['key']}: must carry label {rule['label']} ({rule.get('why', 'rule')})")
    if errors:
        return errors, warnings, None

    # keep only the blockers that another blocker does not already imply
    for i in issues:
        direct = list(i["blocked_by"])
        i["blocked_by"] = [b for b in direct if not any(b in blockers(o) for o in direct if o != b)]
    return errors, warnings, order


def check_data_files(d, issues):
    """Data files are named after their scenario and define only that scenario's data sets."""
    errors, defined = [], set()
    by_key = {i["key"]: i for i in issues}
    row_id = re.compile(r"^\|\s*`?(TD-[A-Z][A-Z0-9]*-\d+-\d+)`?\s*\|", re.M)
    for f in sorted((d / "data").glob("*.md")) if (d / "data").is_dir() else []:
        owner = by_key.get(f.stem)
        if not owner or owner["type"] not in ("scenario", "stub"):
            errors.append(f"data/{f.name}: name it after its scenario (data/SC-03.md); {f.stem} is not a scenario")
        for m in row_id.findall(f.read_text(encoding="utf-8")):
            defined.add(m)
            if not m.startswith(f"TD-{f.stem}-"):
                errors.append(f"data/{f.name}: defines {m}, which belongs to another scenario")
    for i in issues:
        if i["type"] in ("scenario", "data"):
            defined.update(row_id.findall(i["body"]))
    for i in issues:
        if i["type"] in ("lane", "scenario", "data"):
            own = i["key"] if i["type"] == "scenario" else i["parent"]
            for scen, n in set(TD_ID.findall(i["body"])):
                if scen == own and f"TD-{scen}-{n}" not in defined:
                    errors.append(f"{i['key']}: data set TD-{scen}-{n} is not defined in a data set table")
    return errors


def run_check(design_dir, quiet=False):
    d, cfg, issues = load(design_dir)
    errors, warnings, order = check(cfg, issues)
    errors += check_data_files(d, issues)
    if not quiet:
        for w in warnings:
            print("warning:", w)
    if errors:
        print("\n".join("error: " + e for e in errors))
        print(f"\n{len(errors)} error(s). Nothing was written.")
        sys.exit(1)
    out = d / "out"
    out.mkdir(exist_ok=True)
    by_key = {i["key"]: i for i in issues}
    manifest = {"repo": cfg["repo"], "epic": cfg["epic"], "order": order,
                "issues": [{k: v for k, v in i.items() if k not in ("body", "raw_body", "file", "include_errors")} for i in issues]}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "plan.md").write_text(plan_md(cfg, issues, order, by_key), encoding="utf-8")
    if not quiet:
        counts = {}
        for i in issues:
            counts[i["type"]] = counts.get(i["type"], 0) + 1
        print(f"ok: {len(issues)} issues", counts)
        print(f"can start today: {', '.join(k for k in order if is_free(by_key, k)) or 'none'}")
        print(f"wrote {out / 'manifest.json'} and {out / 'plan.md'}")
    return d, cfg, issues, order


def is_free(by_key, k):
    i = by_key[k]
    return i["type"] not in ("epic", "scenario", "stub", "data") and not i["blocked_by"]


def plan_md(cfg, issues, order, by_key):
    lines = [f"# Issue plan for {cfg['repo']}", "", f"{len(issues)} issues. Order below is the order of creation.", "",
             "| Key | Type | Title | Parent | Blocked by | Labels | Milestone |", "|---|---|---|---|---|---|---|"]
    for k in order:
        i = by_key[k]
        cells = [k, i["type"] + (f" {i['lane']}" if i["lane"] else ""), i["title"].replace("|", "\\|"), i["parent"] or "–",
                 ", ".join(i["blocked_by"]) or "–", ", ".join(i["labels"]) or "–", i["milestone"] or "–"]
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "## Can start today (nothing blocks them)", ""]
    lines += [f"- {k}: {by_key[k]['title']}" for k in order if is_free(by_key, k)] or ["- none"]
    lines += ["", "## Waves (quote these; do not describe the order from memory)", "",
              "Wave 1 can start today. An issue is in wave n when its latest blocker is in wave n − 1, so everything "
              "in one wave can run in parallel. \"Waits for\" lists every direct blocker.", "",
              "| Wave | Issue | Waits for |", "|---|---|---|"]
    wave = {}
    for k in order:
        i = by_key[k]
        if i["type"] in ("epic", "scenario", "stub"):
            continue
        wave[k] = 1 + max([wave.get(b, 0) for b in i["blocked_by"]] or [0])
    for k in sorted(wave, key=lambda x: (wave[x], order.index(x))):
        lines.append(f"| {wave[k]} | {by_key[k]['title'].replace('|', '/')} | {', '.join(by_key[k]['blocked_by']) or '–'} |")
    lines += ["", "## What blocks what", ""] + graphs(issues, by_key, lambda k: k)
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- index and graphs

def node_id(k):
    return re.sub(r"[^A-Za-z0-9]", "", k)


def graphs(issues, by_key, show):
    """Two Mermaid graphs: decisions and foundations; scenarios (lane links folded up to their scenario)."""
    base = [i["key"] for i in issues if i["type"] in ("decision", "foundation")]
    scen = [i["key"] for i in issues if i["type"] in ("scenario", "stub")]
    out = []
    if base:
        out += ["Decisions and foundations:", "", "```mermaid", "flowchart LR"]
        out += [f'    {node_id(k)}["{show(k)}"]' for k in base]
        for k in base:
            out += [f"    {node_id(b)} --> {node_id(k)}" for b in by_key[k]["blocked_by"] if b in base]
        out += ["```", ""]
    if scen:
        def home(k):
            i = by_key[k]
            return i["parent"] if i["type"] == "lane" else (k if i["type"] in ("scenario", "stub") else None)
        edges = set()
        for i in issues:
            a = home(i["key"])
            for b in i["blocked_by"]:
                h = home(b)
                if a and h and a != h:
                    edges.add((h, a))

        def reach(a, seen=None):
            seen = seen if seen is not None else set()
            for x, y in edges:
                if x == a and y not in seen:
                    seen.add(y)
                    reach(y, seen)
            return seen
        out += ["Scenarios (an arrow means \"must come first\"; no arrow between two means they run in parallel):", "",
                "```mermaid", "flowchart LR"]
        out += [f'    {node_id(k)}["{show(k)}"]' for k in scen]
        for a, b in sorted(edges):
            if not any(b in reach(c) for (x, c) in edges if x == a and c != b):
                arrow = "-.->" if by_key[b]["type"] == "stub" else "-->"
                out.append(f"    {node_id(a)} {arrow} {node_id(b)}")
        out += ["```", ""]
    return out


def index_md(issues, by_key, ref):
    lines = []
    groups = [("decision", "Decisions (open questions)"), ("foundation", "Foundations")]
    for t, title in groups:
        keys = [i["key"] for i in issues if i["type"] == t]
        if keys:
            lines += [f"### {title}", ""] + [f"- {ref(k)}" for k in keys] + [""]
    scen = [i["key"] for i in issues if i["type"] == "scenario"]
    if scen:
        letters = sorted({i["lane"] for i in issues if i["type"] == "lane"})
        data = {i["parent"]: i["key"] for i in issues if i["type"] == "data"}
        dcol = ["Test data"] if data else []
        lines += ["### Scenarios: parent, then its lanes", "",
                  "| Scenario | " + " | ".join(dcol + letters) + " |", "|---|" + "---|" * (len(letters) + len(dcol))]
        for s in scen:
            have = {i["lane"]: i["key"] for i in issues if i["type"] == "lane" and i["parent"] == s}
            dcell = [ref(data[s]) if s in data else "–"] if data else []
            lines.append("| " + " | ".join([ref(s)] + dcell + [ref(have[x]) if x in have else "–" for x in letters]) + " |")
        lines += [""] + [f"- {ref(s)}" for s in scen] + [""]
    stubs = [i["key"] for i in issues if i["type"] == "stub"]
    if stubs:
        lines += ["### Later scenarios (stubs to shape)", ""] + [f"- {ref(k)}" for k in stubs] + [""]
    lines += ["### What blocks what", ""] + graphs(issues, by_key, lambda k: f"{k} {ref(k)}")
    lines.append("The exact links are on each issue (\"blocked by\").")
    return "\n".join(lines)


def render(issue, numbers, issues, by_key, final):
    """Replace [[KEY]] with #N outside code fences; fill the index marker in the epic."""
    def ref(k):
        if k in numbers:
            return f"#{numbers[k]}"
        return f"[[{k}]]" if final else f"**{k}**"
    parts = FENCE.split(issue["body"])
    for n in range(0, len(parts), 2):
        parts[n] = REF.sub(lambda m: ref(m.group(1)), parts[n])
    body = "".join(parts)
    if "<!-- index -->" in body:
        body = body.replace("<!-- index -->", index_md(issues, by_key, ref) if final else "_The index is filled in "
                            "when every issue exists._")
    return body


# ---------------------------------------------------------------- commands

def cmd_preview(design_dir, start=1):
    d, cfg, issues, order = run_check(design_dir)
    by_key = {i["key"]: i for i in issues}
    numbers = {k: start + n for n, k in enumerate(order)}
    out = d / "out" / "preview"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.md"):
        old.unlink()
    log = [f"# Dry run for {cfg['repo']}. Nothing below was sent to GitHub.",
           f"# Numbers start at {start} for the preview only; the real ones come from GitHub.", ""]
    for name, (color, desc) in cfg.get("labels", {}).items():
        log.append(f"gh label create {name!r} -R {cfg['repo']} --color {color} --description {desc!r} --force")
    for title in cfg.get("milestones", {}):
        log.append(f"gh api repos/{cfg['repo']}/milestones -f title={title!r}")
    log.append("")
    for k in order:
        i = by_key[k]
        (out / f"{numbers[k]:03d}-{k}.md").write_text(
            f"# {i['title']}\n\n> labels: {', '.join(i['labels']) or '–'} · milestone: {i['milestone'] or '–'} · "
            f"parent: {i['parent'] or '–'} · blocked by: {', '.join(i['blocked_by']) or '–'}\n\n"
            + render(i, numbers, issues, by_key, final=True), encoding="utf-8")
        line = f"gh issue create -R {cfg['repo']} --title {i['title']!r} --body-file out/preview/{numbers[k]:03d}-{k}.md"
        line += "".join(f" --label {lab!r}" for lab in i["labels"])
        if i["milestone"]:
            line += f" --milestone {i['milestone']!r}"
        if i["parent"]:
            line += f" --parent <{i['parent']}>"
        if i["blocked_by"]:
            line += " --blocked-by " + ",".join(f"<{b}>" for b in i["blocked_by"])
        log.append(line)
    (d / "out" / "commands.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    print(f"preview: {len(order)} rendered issues in {out}, commands in {d / 'out' / 'commands.txt'}")
    print("Nothing was sent to GitHub.")


def gh(*args, check=True):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        fail("FAILED: gh " + " ".join(args[:6]) + " ...\n" + r.stderr.strip())
    return r


def need_gh():
    helptext = gh("issue", "create", "--help").stdout
    if "--parent" not in helptext or "--blocked-by" not in helptext:
        fail("This gh has no --parent / --blocked-by on `gh issue create` (needs 2.95 or later). Upgrade gh.")


def state(d):
    f = d / "created.json"
    return f, (json.loads(f.read_text()) if f.exists() else {})


def cmd_setup(design_dir):
    d, cfg, issues, order = run_check(design_dir, quiet=True)
    repo = cfg["repo"]
    for name, (color, desc) in cfg.get("labels", {}).items():
        gh("label", "create", name, "-R", repo, "--color", color, "--description", desc, "--force")
    have = {m["title"] for m in json.loads(gh("api", f"repos/{repo}/milestones?state=all&per_page=100").stdout)}
    for title, desc in cfg.get("milestones", {}).items():
        if title not in have:
            gh("api", f"repos/{repo}/milestones", "-f", f"title={title}", "-f", f"description={desc}")
    print("labels and milestones ready")


def cmd_create(design_dir, only):
    d, cfg, issues, order = run_check(design_dir, quiet=True)
    need_gh()
    by_key = {i["key"]: i for i in issues}
    state_f, created = state(d)
    tmp = d / "out" / "tmp_body.md"
    for key in order:
        if key in created or (only and key not in only):
            continue
        i = by_key[key]
        missing = [x for x in ([i["parent"]] if i["parent"] else []) + i["blocked_by"] if x not in created]
        if missing:
            fail(f"{key}: create {', '.join(missing)} first")
        tmp.write_text(render(i, created, issues, by_key, final=False) + "\n" + DRAFT + "\n", encoding="utf-8")
        args = ["issue", "create", "-R", cfg["repo"], "--title", i["title"], "--body-file", str(tmp)]
        for lab in i["labels"]:
            args += ["--label", lab]
        if i["milestone"]:
            args += ["--milestone", i["milestone"]]
        if i["parent"]:
            args += ["--parent", str(created[i["parent"]])]
        if i["blocked_by"]:
            args += ["--blocked-by", ",".join(str(created[b]) for b in i["blocked_by"])]
        url = gh(*args).stdout.strip().splitlines()[-1]
        created[key] = int(url.rstrip("/").split("/")[-1])
        state_f.write_text(json.dumps(created, indent=1))  # after every issue, so a re-run skips what exists
        print(key, "->", created[key], flush=True)
        time.sleep(PAUSE)
    left = [k for k in order if k not in created]
    print("all created; run finalize next" if not left else f"{len(left)} not created yet: {', '.join(left)}")


def cmd_finalize(design_dir):
    d, cfg, issues, order = run_check(design_dir, quiet=True)
    by_key = {i["key"]: i for i in issues}
    state_f, created = state(d)
    left = [k for k in order if k not in created]
    if left:
        fail(f"not created yet: {', '.join(left)}. Run create first.")
    tmp = d / "out" / "tmp_body.md"
    for key in order:
        tmp.write_text(render(by_key[key], created, issues, by_key, final=True), encoding="utf-8")
        gh("issue", "edit", str(created[key]), "-R", cfg["repo"], "--body-file", str(tmp))
        print("edited", key, flush=True)
        time.sleep(PAUSE / 2)
    print("bodies now carry real issue numbers; run verify next")


def cmd_verify(design_dir):
    d, cfg, issues, order = run_check(design_dir, quiet=True)
    repo = cfg["repo"]
    by_key = {i["key"]: i for i in issues}
    _, created = state(d)
    problems = [f"{k}: not created" for k in order if k not in created]
    live = {}
    for row in json.loads(gh("issue", "list", "-R", repo, "--state", "all", "--limit", "1000",
                             "--json", "number,title,labels,milestone,body").stdout):
        live[row["number"]] = row
    children, blocked = {}, {}
    for k in order:
        if k not in created:
            continue
        i, n = by_key[k], created[k]
        row = live.get(n)
        if not row:
            problems.append(f"{k}: issue {n} not found")
            continue
        if row["title"] != i["title"]:
            problems.append(f"{k}: title differs")
        if sorted(x["name"] for x in row["labels"]) != sorted(i["labels"]):
            problems.append(f"{k}: labels are {sorted(x['name'] for x in row['labels'])}")
        if ((row.get("milestone") or {}).get("title")) != i["milestone"]:
            problems.append(f"{k}: milestone is {(row.get('milestone') or {}).get('title')}")
        if DRAFT in row["body"] or REF.search(outside_fences(row["body"])):
            problems.append(f"{k}: body is still the draft, without links to the other issues (run finalize)")
        if i["parent"]:
            children.setdefault(i["parent"], set()).add(n)
        if i["blocked_by"]:
            got = gh("api", f"repos/{repo}/issues/{n}/dependencies/blocked_by", "--paginate", "--jq", ".[].number").stdout
            blocked[k] = sorted(int(x) for x in got.split())
            want = sorted(created[b] for b in i["blocked_by"] if b in created)
            if blocked[k] != want:
                problems.append(f"{k}: blocked by {blocked[k]}, expected {want}")
    for parent, want in children.items():
        if parent not in created:
            continue
        got = gh("api", f"repos/{repo}/issues/{created[parent]}/sub_issues", "--paginate", "--jq", ".[].number").stdout
        have = {int(x) for x in got.split()}
        if have != want:
            problems.append(f"{parent}: sub-issues differ (missing {sorted(want - have)}, extra {sorted(have - want)})")
    print("\n".join(problems) if problems else f"verified: {len(created)} issues match the design")
    sys.exit(1 if problems else 0)


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("check", "preview", "setup", "create", "finalize", "verify"):
        fail(__doc__)
    cmd, design_dir, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == "check":
        run_check(design_dir)
    elif cmd == "preview":
        start = int(rest[rest.index("--start") + 1]) if "--start" in rest else 1
        cmd_preview(design_dir, start)
    elif cmd == "setup":
        cmd_setup(design_dir)
    elif cmd == "create":
        cmd_create(design_dir, rest)
    elif cmd == "finalize":
        cmd_finalize(design_dir)
    elif cmd == "verify":
        cmd_verify(design_dir)


if __name__ == "__main__":
    main()
