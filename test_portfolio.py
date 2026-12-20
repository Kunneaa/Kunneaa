"""Keep the public surface limited to the reviewed profile and structural evidence."""
import json
from validate import validate
import re
import subprocess
import unittest
from pathlib import Path


class PublishedProfile(unittest.TestCase):
    def test_results(self):
        checks = json.loads(Path("checks.json").read_text())
        profile = Path("README.md").read_text()
        validate(checks)
        for label, result in checks.items():
            self.assertIn(label, profile)
            self.assertEqual(set(result), {"tests_passed", "coverage_percent"})
            self.assertGreater(result["tests_passed"], 0)
            self.assertTrue(0 < result["coverage_percent"] <= 100)

    def test_summary_matches_profile(self):
        checks = json.loads(Path("checks.json").read_text())
        profile = Path("README.md").read_text()
        for label, row in checks.items():
            self.assertIn(
                f"| {label} | {row['tests_passed']:,} | {row['coverage_percent']:.2f}% |",
                profile,
            )
        review = Path("Engineering-checks.md").read_text()
        self.assertEqual(review.count("\n## "), 5)
        self.assertEqual(review.count("*Scope.* "), 5)
        churn = checks["Telecom churn"]
        self.assertIn(
            f"**{churn['tests_passed']} tests passed** · {churn['coverage_percent']:.2f}% coverage",
            review,
        )

    def test_bad_checks(self):
        with self.assertRaises(ValueError):
            validate({})
        for patch in ({"tests_passed": True}, {"coverage_percent": 101}, {"extra": 1}):
            checks = json.loads(Path("checks.json").read_text())
            checks["ERP reporting"].update(patch)
            with self.assertRaises(ValueError):
                validate(checks)

    def test_links(self):
        text = Path("README.md").read_text()
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target.startswith("#"):
                self.assertIn("### " + target[1:].replace("-", " "), text.lower())
            elif not target.startswith("https://"):
                self.assertTrue(Path(target).is_file(), target)

    def test_files(self):
        files = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
        allow = {"Engineering-checks.md", "README.md", "checks.json", "test_portfolio.py", ".gitignore",
                 ".devvault.toml", ".github/workflows/quality.yml", "assets/portfolio.png", "validate.py"}
        self.assertFalse(set(files) - allow)
