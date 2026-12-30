import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from tools import (
    defect_report_writer,
    quiz_banao,
    search_my_notes,
    severity_priority_helper,
    study_plan_banao,
)


class TestBugDostTools(unittest.TestCase):
    def test_notes_search_finds_regression_testing(self):
        result = search_my_notes("What is regression testing?")
        self.assertIn("regression", result.lower())
        self.assertIn("manual-qa-basics.md", result)

    def test_login_crash_is_high_severity(self):
        result = severity_priority_helper("Login page blank aa raha hai, user login nahi kar pa raha")
        self.assertIn("Critical/High", result)

    def test_spelling_is_low_severity(self):
        result = severity_priority_helper("Home page par spelling typo hai")
        self.assertIn("Low", result)

    def test_defect_report_has_expected_and_actual(self):
        report = defect_report_writer(
            "Login button kaam nahi karta",
            "1. Login page kholo\n2. Login dabao",
            "Dashboard khule",
            "Kuch nahi hota",
        )
        self.assertIn("Expected Result: Dashboard khule", report)
        self.assertIn("Actual Result: Kuch nahi hota", report)

    def test_quiz_and_plan(self):
        self.assertIn("Q1", quiz_banao("Regression Testing"))
        plan = study_plan_banao("Regression Testing", days=3)
        self.assertIn("Day 3", plan)
        self.assertNotIn("Day 4", plan)


if __name__ == "__main__":
    unittest.main()
