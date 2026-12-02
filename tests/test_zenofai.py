import contextlib
import importlib
import io
import json
import os
import subprocess
import sys
import unittest

os.environ["ZENOFAI_QUIET"] = "1"

import zenofai  # noqa: E402
from zenofai import render  # noqa: E402
from zenofai.__main__ import main  # noqa: E402


def run_cli(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        main(list(args))
    return buf.getvalue()


class TestData(unittest.TestCase):
    def test_sixteen_stable_numbers(self):
        self.assertEqual([p.number for p in zenofai.PRINCIPLES], list(range(1, 17)))

    def test_every_principle_complete_and_themed(self):
        for p in zenofai.PRINCIPLES:
            self.assertIn(p.theme, zenofai.THEMES)
            for field in (p.text, p.explanation, p.do, p.dont):
                self.assertTrue(field.strip(), p.number)

    def test_every_theme_used(self):
        for theme in zenofai.THEMES:
            self.assertTrue(zenofai.by_theme(theme))

    def test_lookup(self):
        self.assertEqual(zenofai.get(3).number, 3)
        with self.assertRaises(KeyError):
            zenofai.get(17)
        with self.assertRaises(ValueError):
            zenofai.by_theme("vibes")

    def test_version_matches_pyproject(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, "pyproject.toml"), encoding="utf-8") as f:
            self.assertIn('version = "%s"' % zenofai.__version__, f.read())


class TestImportSideEffect(unittest.TestCase):
    def _import_output(self, quiet):
        env = dict(os.environ)
        env.pop("ZENOFAI_QUIET", None)
        if quiet:
            env["ZENOFAI_QUIET"] = "1"
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        return subprocess.run(
            [sys.executable, "-c", "import zenofai"], cwd=root, env=env,
            capture_output=True, text=True, encoding="utf-8", check=True,
        ).stdout

    def test_import_prints_like_import_this(self):
        self.assertIn("1. Clarity of intent", self._import_output(quiet=False))

    def test_quiet_env_silences_import(self):
        self.assertEqual(self._import_output(quiet=True), "")

    def test_python_dash_m_prints_once(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        env = dict(os.environ)
        env.pop("ZENOFAI_QUIET", None)
        out = subprocess.run(
            [sys.executable, "-m", "zenofai", "--themes"], cwd=root, env=env,
            capture_output=True, text=True, encoding="utf-8", check=True,
        ).stdout
        self.assertIn("Verify before you trust", out)
        if sys.version_info >= (3, 10):  # orig_argv needed to detect -m
            self.assertNotIn("Clarity of intent is better than volume of output.\n2.", out)

    def test_verbose_module_still_works(self):
        mod = importlib.import_module("zenofai.verbose")
        self.assertIn("Verbose Edition", mod.VERBOSE_ZEN)


class TestCLI(unittest.TestCase):
    def test_default_is_concise(self):
        self.assertEqual(run_cli().rstrip("\n"), render.concise().rstrip("\n"))

    def test_examples_include_do_and_dont(self):
        out = run_cli("--examples")
        self.assertEqual(out.count("Do:"), 16)
        self.assertEqual(out.count("Don't:"), 16)

    def test_checklist_is_markdown(self):
        out = run_cli("--checklist")
        self.assertEqual(out.count("- [ ]"), 16)

    def test_json_round_trips(self):
        data = json.loads(run_cli("--json"))
        self.assertEqual(len(data["principles"]), 16)

    def test_single_principle(self):
        self.assertTrue(run_cli("-n", "13").startswith("13. "))

    def test_bad_number_exits(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            run_cli("-n", "99")


if __name__ == "__main__":
    unittest.main()
