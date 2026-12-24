"""Tests for issues.py: what `check` refuses, and what `check` and `preview` write. No network, no gh.

Run with:  python3 -B -m unittest discover -s scripts -p 'test_issues.py'   (or: pytest scripts/test_issues.py)
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("issues.py")

sys.path.insert(0, str(SCRIPT.parent))
import issues  # noqa: E402

DATA = """# SC-01 data

## Data sets

| Data set | Input | Expected |
|---|---|---|
| TD-SC-01-1 | 30 minutes | booked |

## Seed and clean up

Seed one room; clean up by deleting `TESTROOM-01`.
"""

SCENARIO = """A visitor books a room.

<!-- include: data/SC-01.md#Data sets -->

## Equivalence partitions
One class: free slot.

## Boundary values
Not applicable: covered by SC-02.

## State transitions
none to booked.

Done when every lane is closed.
"""

LANE = """Part of [[SC-01]].

## Test data
Runs TD-SC-01-1. Seed: one room. Clean up: delete it.

Done when the tests pass.
"""


def lane(letter: str, blocked_by: str, body: str = LANE) -> dict:
    return {"type": "lane", "lane": letter, "parent": "SC-01", "blocked_by": blocked_by, "body": body}


def valid_design() -> dict:
    """The smallest design `check` accepts: one epic, decision, foundation and scenario with three lanes."""
    return {
        "E0": {"type": "epic", "body": "Index.\n\n<!-- index -->"},
        "D1": {"type": "decision", "parent": "E0", "body": "Question: which language? Blocks: d. Who answers: the team."},
        "F1": {"type": "foundation", "parent": "E0", "body": "API conventions.\n\nDone when agreed."},
        "SC-01": {"type": "scenario", "parent": "E0", "body": SCENARIO},
        "SC-01a": lane("a", "F1"),
        "SC-01b": lane("b", "SC-01a"),
        "SC-01d": lane("d", "SC-01a, D1"),
    }


class DesignCase(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.drafts = valid_design()
        self.config = {"repo": "example/booking", "epic": "E0"}
        self.data = {"SC-01": DATA}

    def run_script(self, command: str, *args: str) -> subprocess.CompletedProcess[str]:
        (self.dir / "issues").mkdir(exist_ok=True)
        (self.dir / "data").mkdir(exist_ok=True)
        (self.dir / "design.json").write_text(json.dumps(self.config), encoding="utf-8")
        for name, text in self.data.items():
            (self.dir / "data" / f"{name}.md").write_text(text, encoding="utf-8")
        for key, draft in self.drafts.items():
            head = [f"key: {key}", f"title: {key} · Draft"]
            head += [f"{name}: {value}" for name, value in draft.items() if name != "body"]
            text = "---\n" + "\n".join(head) + "\n---\n\n" + draft["body"]
            (self.dir / "issues" / f"{key}.md").write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, "-B", str(SCRIPT), command, str(self.dir), *args],
                              capture_output=True, text=True)

    def assert_refused(self, message: str) -> None:
        result = self.run_script("check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout)
        self.assertFalse((self.dir / "out").exists(), "a refused design must write nothing")


class CheckAccepts(DesignCase):
    def test_valid_design_lists_only_unblocked_work_as_startable(self) -> None:
        result = self.run_script("check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("ok: 7 issues", result.stdout)
        self.assertIn("can start today: D1, F1\n", result.stdout)

    def test_order_puts_parents_and_blockers_first(self) -> None:
        self.run_script("check")
        manifest = json.loads((self.dir / "out" / "manifest.json").read_text(encoding="utf-8"))
        order = manifest["order"]
        for issue in manifest["issues"]:
            for earlier in issue["blocked_by"] + ([issue["parent"]] if issue["parent"] else []):
                self.assertLess(order.index(earlier), order.index(issue["key"]))

    def test_blocker_implied_by_another_is_dropped(self) -> None:
        self.drafts["SC-01b"]["blocked_by"] = "SC-01a, F1"
        self.run_script("check")
        manifest = json.loads((self.dir / "out" / "manifest.json").read_text(encoding="utf-8"))
        blocked = {i["key"]: i["blocked_by"] for i in manifest["issues"]}
        self.assertEqual(blocked["SC-01b"], ["SC-01a"])

    def test_waves_show_what_runs_in_parallel(self) -> None:
        self.run_script("check")
        plan = (self.dir / "out" / "plan.md").read_text(encoding="utf-8")
        self.assertIn("| 2 | SC-01a · Draft | F1 |", plan)
        self.assertIn("| 3 | SC-01b · Draft | SC-01a |", plan)
        self.assertIn("| 3 | SC-01d · Draft | SC-01a, D1 |", plan)


class CheckRefusesBrokenLinks(DesignCase):
    def test_unknown_blocker(self) -> None:
        self.drafts["SC-01b"]["blocked_by"] = "SC-01a, F9"
        self.assert_refused("SC-01b: blocked by unknown F9")

    def test_missing_parent(self) -> None:
        del self.drafts["F1"]["parent"]
        self.assert_refused("F1: no parent")

    def test_cycle(self) -> None:
        self.drafts["F1"]["blocked_by"] = "SC-01b"
        self.assert_refused("cycle: ")

    def test_unknown_reference_in_a_body(self) -> None:
        self.drafts["F1"]["body"] += " See [[F9]]."
        self.assert_refused("F1: reference [[F9]] matches no issue")

    def test_lane_that_skips_the_contract(self) -> None:
        self.drafts["SC-01b"]["blocked_by"] = "F1"
        self.assert_refused("SC-01b: not blocked by its lane a")

    def test_scenario_without_a_contract_lane(self) -> None:
        del self.drafts["SC-01a"]
        self.drafts["SC-01b"]["blocked_by"] = "F1"
        self.drafts["SC-01d"]["blocked_by"] = "F1"
        self.assert_refused("SC-01: no lane a")


class CheckRefusesUnsafeText(DesignCase):
    def test_bare_mention_but_not_one_in_backticks(self) -> None:
        self.drafts["F1"]["body"] += " Install `@scope/pkg`, ask @someone."
        self.assert_refused("F1: bare mention @someone")

    def test_bare_issue_number(self) -> None:
        self.drafts["F1"]["body"] += " Like #12."
        self.assert_refused("F1: bare issue number #12")

    def test_mail_address_outside_reserved_domains(self) -> None:
        # Built from parts so the repo's own personal-data check does not see an address here.
        self.drafts["F1"]["body"] += " Mail visitor@" + "mail-provider.co and visitor@example.com."
        result = self.run_script("check")
        self.assertIn("looks like a real email address (visitor@" + "mail-provider.co)", result.stdout)
        self.assertNotIn("(visitor@example.com)", result.stdout)

    def test_deny_rule_with_an_allowed_test_form(self) -> None:
        self.config["rules"] = {"deny": [{"pattern": r"\b(?:TEST)?ORD\d{6}\b", "allow": "^TESTORD", "why": "real order id"}]}
        self.drafts["F1"]["body"] += " Orders ORD123456 and TESTORD654321."
        result = self.run_script("check")
        self.assertIn("F1: real order id (ORD123456)", result.stdout)
        self.assertNotIn("654321", result.stdout)


class CheckRefusesLooseTestData(DesignCase):
    def test_lane_using_another_scenarios_data(self) -> None:
        self.drafts["SC-01b"]["body"] += " Also runs TD-SC-02-1."
        self.assert_refused("SC-01b: names data set TD-SC-02-1 of another scenario")

    def test_lane_without_test_data(self) -> None:
        self.drafts["SC-01b"]["body"] = "Done when the tests pass."
        self.assert_refused('SC-01b: no "## Test data" section')

    def test_lane_that_does_not_say_how_to_clean_up(self) -> None:
        self.drafts["SC-01b"]["body"] = "## Test data\nRuns TD-SC-01-1. Seed: one room.\n\nDone when green."
        self.assert_refused("does not say how this level seeds and cleans up")

    def test_data_set_no_table_defines(self) -> None:
        self.drafts["SC-01b"]["body"] = LANE.replace("TD-SC-01-1", "TD-SC-01-7")
        self.assert_refused("SC-01b: data set TD-SC-01-7 is not defined")

    def test_scenario_without_boundary_values(self) -> None:
        self.drafts["SC-01"]["body"] = SCENARIO.replace("## Boundary values", "## Other")
        self.assert_refused('SC-01: no "Boundary values" section')

    def test_include_that_points_nowhere(self) -> None:
        self.drafts["SC-01"]["body"] += "\n<!-- include: data/SC-01.md#No such heading -->"
        self.assert_refused("include data/SC-01.md#No such heading: no such ## heading")

    def test_include_cannot_leave_the_design_directory(self) -> None:
        self.drafts["SC-01"]["body"] += "\n<!-- include: ../secret.md -->"
        self.assert_refused("include ../secret.md: file not found in the design directory")


class DependencyRules(DesignCase):
    def test_must_not_depend_sees_indirect_blockers(self) -> None:
        self.config["rules"] = {"must_not_depend": [{"lanes": ["b"], "on": ["D1"], "why": "needs no language"}]}
        self.drafts["F1"]["blocked_by"] = "D1"
        self.assert_refused("SC-01b: must not wait for D1 (needs no language)")

    def test_must_depend(self) -> None:
        self.config["rules"] = {"must_depend": [{"lanes": ["b"], "on": ["D1"], "why": "needs the language"}]}
        self.assert_refused("SC-01b: must wait for D1")


class Preview(DesignCase):
    def test_renders_numbers_and_shared_data_and_sends_nothing(self) -> None:
        result = self.run_script("preview", "--start", "40")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Nothing was sent to GitHub.", result.stdout)
        order = json.loads((self.dir / "out" / "manifest.json").read_text(encoding="utf-8"))["order"]
        number = {key: 40 + n for n, key in enumerate(order)}
        pages = self.dir / "out" / "preview"
        lane_a = (pages / f"{number['SC-01a']:03d}-SC-01a.md").read_text(encoding="utf-8")
        self.assertIn(f"Part of #{number['SC-01']}.", lane_a)
        scenario = (pages / f"{number['SC-01']:03d}-SC-01.md").read_text(encoding="utf-8")
        self.assertIn("| TD-SC-01-1 | 30 minutes | booked |", scenario)
        self.assertFalse((self.dir / "created.json").exists())


class Render(unittest.TestCase):
    def test_references_inside_code_fences_stay(self) -> None:
        body = "See [[F1]].\n\n```mermaid\nA[[F1]]\n```\n"
        out = issues.render({"body": body}, {"F1": 7}, [], {}, final=True)
        self.assertEqual(out, "See #7.\n\n```mermaid\nA[[F1]]\n```\n")


if __name__ == "__main__":
    unittest.main()
