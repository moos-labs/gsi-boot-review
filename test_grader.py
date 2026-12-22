#!/usr/bin/env python3
"""Grader verdict tests. Fixtures are halt-ready.json documents per contract:
branches = only ready branches, missing = [{source, reason}],
guest_captures verbatim. PASS = declared present AND missing empty."""
import json, unittest
from unittest import mock

import grader

RUN = "51073649246"
SOURCES = ["serial-hvc1", "logcat", "dmesg", "tombstone-anr",
           "qemu", "actions", "heartbeat", "loki"]
BRANCHES = [f"logs/{RUN}/{s}" for s in SOURCES]
REFS = {b: "a" * 40 for b in BRANCHES}


def halt(branches, missing, guest_captures=None):
    doc = {"run": RUN, "branches": branches, "missing": missing,
           "guest_captures": guest_captures}
    return grader.parse_halt_ready({"halt-ready.json": json.dumps(doc)})


def verdict(h, refs=REFS):
    run_logs = {b: refs[b] for b in h["declared_log_branches"]
                if b in refs and b.startswith("logs/")}
    return grader.decide(h["declared_log_branches"], refs,
                         h["missing"], run_logs, h["run_id"])


class TestGrader(unittest.TestCase):
    def test_full_handover_passes(self):
        h = halt(BRANCHES, [], {"logcat": "ready", "dmesg": "ready"})
        v, reason = verdict(h)
        self.assertEqual(v, "PASS", reason)
        self.assertEqual(h["guest_captures"], {"logcat": "ready", "dmesg": "ready"})

    def test_partial_missing_fails_naming_sources(self):
        ready = [b for b in BRANCHES if not b.endswith("/dmesg")]
        h = halt(ready, [{"source": "dmesg", "reason": "never ready"}],
                 {"dmesg": "missing"})
        v, reason = verdict(h)
        self.assertEqual(v, "FAIL")
        self.assertIn("dmesg", reason)
        self.assertIn("never ready", reason)
        self.assertEqual(h["missing"],
                         [{"source": "dmesg", "reason": "never ready"}])

    def test_declared_but_absent_fails(self):
        refs = dict(REFS); del refs[BRANCHES[0]]
        v, reason = verdict(halt(BRANCHES, []), refs)
        self.assertEqual(v, "FAIL")
        self.assertIn(BRANCHES[0], reason)

    def test_fewer_than_eight_ready_missing_empty_fails(self):
        v, reason = verdict(halt(BRANCHES[:7], []))
        self.assertEqual(v, "FAIL")
        self.assertIn("7/8", reason)

    def test_precontract_guest_captures_partial_fails(self):
        doc = {"run": RUN, "branches": BRANCHES,
               "guest_captures": {"dmesg": "missing", "logcat": "ready"}}
        h = grader.parse_halt_ready({"halt-ready.json": json.dumps(doc)})
        v, reason = verdict(h)
        self.assertEqual(v, "FAIL")
        self.assertIn("dmesg", reason)

    def test_malformed_missing_fails(self):
        h = halt(BRANCHES, "dmesg")
        v, reason = verdict(h)
        self.assertEqual(v, "FAIL")
        self.assertIn("malformed", reason)

    def test_pick_halt_ready_ref_newest_run(self):
        refs = {"ins/halt-ready": "x", "ins/halt-ready/111111": "y",
                "ins/halt-ready/222222": "z"}
        self.assertEqual(grader.pick_halt_ready_ref(refs),
                         "ins/halt-ready/222222")
        self.assertEqual(grader.pick_halt_ready_ref({"ins/halt-ready": "x"}),
                         "ins/halt-ready")
        self.assertIsNone(grader.pick_halt_ready_ref({}))

    def test_halt_ready_refs_every_run_oldest_first(self):
        refs = {"ins/halt-ready/333333": "c", "ins/halt-ready/111111": "a",
                "ins/halt-ready/222222": "b", "logs/111111/logcat": "d"}
        self.assertEqual(
            grader.halt_ready_refs(refs),
            [("111111", "ins/halt-ready/111111"),
             ("222222", "ins/halt-ready/222222"),
             ("333333", "ins/halt-ready/333333")])
        self.assertEqual(grader.halt_ready_refs({"ins/halt-ready": "x"}),
                         [(None, "ins/halt-ready")])
        self.assertEqual(grader.halt_ready_refs({}), [])

    def test_ungraded_skips_current_regrades_moved_and_new(self):
        refs = {"ins/halt-ready/111111": "a", "ins/halt-ready/222222": "b2",
                "ins/halt-ready/333333": "c"}
        existing = {"111111": {"halt_ready_sha": "a"},      # current: skip
                    "222222": {"halt_ready_sha": "b1"}}     # moved: regrade
        self.assertEqual(
            grader.ungraded(grader.halt_ready_refs(refs), refs, existing),
            [("222222", "ins/halt-ready/222222"),
             ("333333", "ins/halt-ready/333333")])
        # Unreadable existing verdict record also regrades.
        self.assertEqual(
            grader.ungraded([("111111", "ins/halt-ready/111111")], refs,
                            {"111111": None}),
            [("111111", "ins/halt-ready/111111")])

    def _multi_refs(self, runs):
        refs = {}
        for run in runs:
            refs[f"ins/halt-ready/{run}"] = f"halt-{run}"
            for s in SOURCES:
                refs[f"logs/{run}/{s}"] = "a" * 40
        return refs

    def _halt_doc(self, run, missing=()):
        branches = [f"logs/{run}/{s}" for s in SOURCES
                    if s not in [m["source"] for m in missing]]
        return grader.parse_halt_ready({"halt-ready.json": json.dumps(
            {"run": run, "branches": branches, "missing": list(missing)})})

    def test_grade_all_grades_every_ungraded_run_in_one_pass(self):
        runs = ["111111", "222222", "333333"]
        refs = self._multi_refs(runs)
        docs = {"ins/halt-ready/222222": self._halt_doc("222222"),
                "ins/halt-ready/333333": self._halt_doc(
                    "333333", [{"source": "dmesg", "reason": "never ready"}])}
        existing = {"111111": {"halt_ready_sha": "halt-111111"}}
        with mock.patch.object(grader, "read_halt_ready",
                               side_effect=lambda ref: docs[ref]), \
             mock.patch.object(grader, "branch_has_parent", return_value=True):
            records, _ = grader.grade_all(refs=refs, existing=existing,
                                          prev_latest=None)
        self.assertEqual([(r["run_id"], r["verdict"]) for r in records],
                         [("222222", "PASS"), ("333333", "FAIL")])
        self.assertIn("dmesg", records[1]["reason"])

    def test_grade_all_nothing_new_when_all_graded(self):
        refs = self._multi_refs(["111111"])
        existing = {"111111": {"halt_ready_sha": "halt-111111"}}
        records, _ = grader.grade_all(refs=refs, existing=existing,
                                      prev_latest=None)
        self.assertEqual(records, [])

    def test_grade_all_no_handover_is_inconclusive(self):
        records, _ = grader.grade_all(refs={}, existing={}, prev_latest=None)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["verdict"], "INCONCLUSIVE")
        self.assertIsNone(records[0]["run_id"])

    def test_publish_plan_per_run_and_latest(self):
        recs = [{"run_id": "222222"}, {"run_id": "333333"}]
        per_run, latest = grader.publish_plan(recs, {"run_id": "111111"})
        self.assertEqual(per_run, recs)
        self.assertEqual(latest["run_id"], "333333")
        # Backfilled older run must not replace a newer latest.
        per_run, latest = grader.publish_plan([{"run_id": "222222"}],
                                              {"run_id": "333333"})
        self.assertEqual([r["run_id"] for r in per_run], ["222222"])
        self.assertIsNone(latest)
        self.assertEqual(grader.publish_plan([], None), ([], None))


if __name__ == "__main__":
    unittest.main()
