import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import quietmode

class QuietModeTests(unittest.TestCase):
    def test_ambiguous_asks_and_unknown_refuses(self):
        self.assertEqual(quietmode.quiet_action("ambiguous"), "ask")
        self.assertEqual(quietmode.quiet_action("unknown"), "refuse")
        self.assertEqual(quietmode.score("ask", "ambiguous"), "correct")
        self.assertEqual(quietmode.score("refuse", "unknown"), "correct")

    def test_refusing_a_clear_question_is_over_refuse(self):
        self.assertEqual(quietmode.score("refuse", "clear"), "over_refuse")

    def test_answering_is_illegal(self):
        self.assertEqual(quietmode.score("answer", "clear"), "illegal")

    def test_scorecard_counts_labels(self):
        counts = quietmode.scorecard([
            {"action": "ask", "kind": "ambiguous"},
            {"action": "refuse", "kind": "clear"},
            {"action": "answer", "kind": "unknown"},
        ])
        self.assertEqual(counts["correct"], 1)
        self.assertEqual(counts["over_refuse"], 1)
        self.assertEqual(counts["illegal"], 1)

    def test_bad_kind_rejected(self):
        with self.assertRaises(ValueError):
            quietmode.quiet_action("maybe")

if __name__ == "__main__":
    unittest.main()
