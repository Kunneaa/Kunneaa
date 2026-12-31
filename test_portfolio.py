"""Keep the public surface limited to the reviewed profile and structural evidence."""
import hashlib
import json
import sqlite3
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

    def test_certificate(self):
        certificate = Path("assets/worldquant-challenge-gold.pdf").read_bytes()
        self.assertEqual(
            hashlib.sha256(certificate).hexdigest(),
            "11cd1c8ac313e59421bdc70189495576dcb74d7911da02da1e6f80829340c955",
        )

    def test_public_cv(self):
        cv = Path("docs/Bao_Nguyen_Tran_Gia_CV.pdf")
        public_url = "https://kunneaa.github.io/Kunneaa/" + cv.name
        for page in ("README.md", "docs/index.html"):
            self.assertIn(public_url, Path(page).read_text())
        # Only the reviewed public copy belongs in this repository.
        self.assertEqual(
            hashlib.sha256(cv.read_bytes()).hexdigest(),
            "1bffd8ff9e208fc07e94ccf9a800c0805a92ac41e5ddad8f5d1bb67d9b1bfbbe",
        )

    def test_reconciliation(self):
        query = Path("examples/sales-to-receivables.sql").read_text()
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        self.assertEqual(db.execute(query).fetchone(), (1200, 50, 125, 330, 1045, 1045, 0, 0))
        # Two offsetting errors must survive the document-level check.
        changed = query.replace("1155 UNION", "1154 UNION").replace(" -110\n", " -109\n")
        self.assertEqual(db.execute(changed).fetchone()[-2:], (0, 2))
        unmatched = query.replace("SELECT 'INV-02', 'cash'", "SELECT 'INV-03', 'cash'")
        self.assertEqual(db.execute(unmatched).fetchone()[-1], 2)

    def test_interactive_portfolio(self):
        page = Path("docs/index.html").read_text()
        self.assertEqual(page.count('class="bar"'), 5)
        for anchor in re.findall(r'href="#([^"]+)"', page):
            self.assertIn(f'id="{anchor}"', page)
        for resource in re.findall(r'https://github.com/Kunneaa/Kunneaa/blob/main/([^"]+)"', page):
            self.assertTrue(Path(resource).is_file(), resource)
        self.assertTrue(Path("docs/preview.png").is_file())

    def test_files(self):
        files = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
        allow = {"Engineering-checks.md", "README.md", "checks.json", "test_portfolio.py", ".gitignore",
                 ".github/workflows/quality.yml", "assets/portfolio.png", "validate.py",
                 "assets/worldquant-challenge-gold.pdf", "assets/erp-reconciliation.pdf",
                 "examples/sales-to-receivables.sql", "docs/index.html", "docs/preview.png",
                 "docs/Bao_Nguyen_Tran_Gia_CV.pdf"}
        self.assertFalse(set(files) - allow)
