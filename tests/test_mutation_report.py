import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "mutation_report.py")
sys.path.insert(0, os.path.dirname(SCRIPT))
from mutation_report import load  # noqa: E402


def fixture(name):
    with open(os.path.join(HERE, "fixtures", name), encoding="utf-8") as f:
        return f.read()


def stryker(mutants, tests=(), **config):
    return {
        "schemaVersion": "1.0",
        "config": config,
        "files": {"src/a.js": {"mutants": mutants}},
        "testFiles": {"a.test.js": {"tests": [{"id": i, "name": n} for i, n in tests]}},
    }


def mutant(status, **extra):
    return {"id": "1", "mutatorName": "M", "status": status,
            "location": {"start": {"line": 3, "column": 1}}, **extra}


class Reports(unittest.TestCase):
    def text(self, content):
        return content if isinstance(content, str) else json.dumps(content)

    def run_script(self, report, **env):
        return subprocess.run([sys.executable, SCRIPT], input=report.encode("utf-8"),
                              capture_output=True, env={**os.environ, **env})


class RealReports(Reports):
    def test_stryker(self):
        r = load(fixture("stryker.json"))
        self.assertEqual(r["score"], 37.5)
        self.assertEqual(len(r["survivors"]), 5)
        self.assertIn('src/ship.js:4 StringLiteral -> "" (survived)', r["survivors"])
        self.assertEqual(r["idle"], ["tests/ship.test.js > does not throw"])
        self.assertEqual(r["untouched"], ["tests/ship.test.js > OldShipping stays deleted"])
        self.assertFalse(r["partial"])

    def test_pit(self):
        r = load(fixture("pit.xml"))
        self.assertEqual(r["score"], 75)
        self.assertEqual(r["survivors"], ["shop.Ship:4 changed conditional boundary (survived)"])
        self.assertEqual(len(r["idle"]), 1)
        self.assertIn("[method:runs()]", r["idle"][0])
        self.assertFalse(r["partial"])

    def test_gremlins(self):
        r = load(fixture("gremlins.json"))
        self.assertEqual(r["score"], 100)
        self.assertEqual(r["idle"], ["shop.TestRuns"])
        self.assertTrue(r["partial"])


class EdgeCases(Reports):
    def test_bail_makes_the_kill_list_partial(self):
        report = self.text(stryker([mutant("Killed", killedBy=["0"], coveredBy=["0", "1"])],
                                  [("0", "a"), ("1", "b")]))
        self.assertTrue(load(report)["partial"])
        self.assertIn(b"run each one alone", self.run_script(report).stdout)

    def test_idle_test_covers_but_never_kills(self):
        report = self.text(stryker([mutant("Killed", killedBy=["0"], coveredBy=["0", "1"])],
                                  [("0", "a"), ("1", "b")], disableBail=True))
        self.assertEqual(load(report)["idle"], ["a.test.js > b"])

    def test_same_name_in_two_files_stays_two_tests(self):
        report = stryker([mutant("Killed", killedBy=["0"], coveredBy=["0", "1"])],
                         [("0", "works")], disableBail=True)
        report["testFiles"]["b.test.js"] = {"tests": [{"id": "1", "name": "works"}]}
        self.assertEqual(load(self.text(report))["idle"], ["b.test.js > works"])

    def test_several_killers_do_not_prove_bail_was_off(self):
        report = stryker([mutant("Killed", killedBy=["0", "1"], coveredBy=["0", "1", "2"])])
        del report["config"]
        self.assertTrue(load(self.text(report))["partial"])

    def test_null_config_and_test_files(self):
        report = stryker([mutant("Killed")])
        report["config"] = report["testFiles"] = None
        self.assertEqual(load(self.text(report))["score"], 100)

    def test_gremlins_timeouts_and_errors_are_shown_but_not_scored(self):
        def m(status):
            return {"line": 1, "type": "T", "status": status}
        report = self.text({"go_module": "x", "files": [{"file_name": "a.go", "mutations": [
            m("KILLED"), m("LIVED"), m("TIMED OUT"), m("RUN TIMED OUT"), m("ERRORED"), m("ERRORED")]}]})
        self.assertEqual(load(report)["score"], 50)
        self.assertIn(b"not counted: 4 (ERRORED x2, RUN TIMED OUT x1, TIMED OUT x1)",
                      self.run_script(report).stdout)

    def test_pit_run_error_and_timeout_are_detected(self):
        report = self.text("<mutations><mutation status='RUN_ERROR'/><mutation status='TIMED_OUT'/>"
                          "</mutations>")
        self.assertEqual(load(report)["score"], 100)

    def test_mutant_without_test_lists(self):
        r = load(self.text(stryker([mutant("Survived")])))
        self.assertEqual(r["survivors"], ["src/a.js:3 M (survived)"])

    def test_uncovered_mutant_is_a_survivor(self):
        r = load(self.text(stryker([mutant("NoCoverage"), mutant("Killed", killedBy=["0"])])))
        self.assertEqual(r["score"], 50)
        self.assertEqual(r["survivors"], ["src/a.js:3 M (no coverage)"])

    def test_timeout_counts_as_detected_and_compile_error_does_not_count(self):
        r = load(self.text(stryker([mutant("Timeout"), mutant("CompileError"), mutant("Ignored")])))
        self.assertEqual(r["score"], 100)

    def test_no_valid_mutants_has_no_score(self):
        report = self.text(stryker([mutant("Ignored")]))
        self.assertIsNone(load(report)["score"])
        self.assertIn(b"score: n/a", self.run_script(report).stdout)

    def test_unreadable_reports_exit_2_with_one_line(self):
        for report in ("", "{", "[]", '{"a": 1}', "<a>", "<html/>"):
            with self.subTest(report=report):
                p = self.run_script(report)
                self.assertEqual(p.returncode, 2)
                self.assertEqual(len(p.stderr.splitlines()), 1)

    def test_a_path_is_not_opened_but_answered_with_the_usage(self):
        path = os.path.join(HERE, "fixtures", "stryker.json")
        p = subprocess.run([sys.executable, SCRIPT, path], input=b"", capture_output=True)
        self.assertEqual((p.returncode, p.stdout), (2, b""))
        self.assertIn(b"Usage: mutation_report.py < <report>", p.stderr)

    def test_a_report_with_a_byte_order_mark(self):
        p = self.run_script("\ufeff" + self.text(stryker([mutant("Killed")])))
        self.assertIn(b"score: 100.0%", p.stdout, p.stderr)

    def test_a_test_that_never_ran_mutated_code_is_printed(self):
        report = self.text(stryker([mutant("Survived")], [("0", "OldCart stays deleted")]))
        self.assertIn(b"OldCart stays deleted", self.run_script(report).stdout)

    def test_non_ascii_test_name_on_a_legacy_console(self):
        report = self.text(stryker([mutant("Survived", coveredBy=["0"])],
                                  [("0", "ücretsiz ✓")], disableBail=True))
        p = self.run_script(report, PYTHONIOENCODING="cp1252")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("ücretsiz ✓", p.stdout.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
