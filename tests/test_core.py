import unittest
from call_transcript_action_agent.core import analyze_transcript


class TranscriptTests(unittest.TestCase):
    def test_extracts_action_and_due_date(self):
        result = analyze_transcript("Alice will send the revised proposal by 2026-09-02.")
        self.assertEqual(result["actions"][0]["owner"], "Alice")
        self.assertEqual(result["actions"][0]["due"], "2026-09-02")

    def test_extracts_questions_and_risks(self):
        result = analyze_transcript("Who approves the budget? Risk: the supplier may miss the deadline.")
        self.assertEqual(len(result["questions"]), 1)
        self.assertEqual(len(result["risks"]), 1)

    def test_spanish_commitment(self):
        result = analyze_transcript("Carlos va a revisar el presupuesto para mañana.")
        self.assertEqual(result["actions"][0]["owner"], "Carlos")


if __name__ == "__main__":
    unittest.main()
