#!/usr/bin/env python3
"""Grader verdict tests. Fixtures are halt-ready.json documents per contract:
branches = only ready branches, missing = [{source, reason}],
guest_captures verbatim. PASS = declared present AND missing empty."""
import json, unittest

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


if __name__ == "__main__":
    unittest.main()
