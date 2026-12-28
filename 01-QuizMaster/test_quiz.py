"""Run with python -m unittest -v. All saved scores use a temporary folder."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import main as quiz


class QuizTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "scores.json"
        storage = patch.object(quiz, "SCORES_FILE", self.path)
        storage.start()
        self.addCleanup(storage.stop)

    def play(self, inputs, times):
        output = io.StringIO()
        with redirect_stdout(output), patch("builtins.input", side_effect=inputs), \
                patch.object(quiz, "perf_counter", side_effect=times):
            quiz.main()
        return output.getvalue()

    def test_all_nine_quizzes(self):
        bank = quiz.load_questions()
        quiz.validate_questions(bank)
        unique = set()
        for i, subject in enumerate(("Python", "SQL", "Web Development"), 1):
            for j, level in enumerate(("Easy", "Medium", "Hard"), 1):
                questions = bank[subject][level]
                self.assertEqual(len(questions), 10)
                inputs = ["Sam", str(i), str(j)] + [" a "] * 10 + ["4"]
                output = self.play(inputs, [10, 85])
                for q in questions:
                    unique.add(q["question"])
                    self.assertEqual(output.count(q["question"]), 1)
                last = quiz.load_scores()[-1]
                self.assertEqual(last["score"], sum(q["answer"] == "A" for q in questions))
                self.assertEqual(last["seconds"], 75)
                self.assertIn("01:15", output)
        self.assertEqual(len(unique), 90)

    def test_invalid_inputs(self):
        inputs = [" ", " Sam ", "9", "1", "0", "1", "AB", ""] + ["a"] * 10 + ["8", "4"]
        output = self.play(inputs, [0, 15])
        self.assertIn("Name cannot be empty", output)
        self.assertEqual(output.count("Invalid input!"), 2)
        self.assertEqual(quiz.load_scores()[0]["name"], "Sam")

    def test_replay_changes_and_history(self):
        answers = ["B"] * 10
        inputs = ["Sam", "1", "1"] + answers + ["1"] + answers
        inputs += ["3", "2"] + answers + ["2", "2", "3"] + answers + ["5", "6", "4"]
        output = self.play(inputs, [0, 62, 70, 91, 100, 130, 150, 160])
        rows = quiz.load_scores()
        self.assertEqual([r["seconds"] for r in rows], [62, 21, 30, 10])
        self.assertEqual(rows[0]["score"], rows[1]["score"])
        self.assertEqual(rows[2]["difficulty"], "Medium")
        self.assertIn("LEADERBOARD - SQL - Hard", output)
        self.assertIn("QUIZ HISTORY - Sam", output)

    def test_best_attempt_and_tiebreak(self):
        rows = [
            dict(name=name, score=score, total=10, seconds=t, subject="SQL", difficulty="Easy")
            for name, score, t in [("Asha", 6, 10), ("Sam", 9, 50), ("ASHA", 9, 40)]
        ]
        output = io.StringIO()
        with redirect_stdout(output):
            quiz.show_leaderboard(rows, "SQL", "Easy")
        self.assertIn("1. ASHA", output.getvalue())
        self.assertIn("2. Sam", output.getvalue())
        self.assertNotIn("3.", output.getvalue())

    def test_damaged_scores_are_preserved(self):
        self.path.write_text("{", encoding="utf-8")
        with self.assertRaises(ValueError):
            quiz.save_score({})
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{")

    def test_performance_boundaries(self):
        for percent, label in [(49, "Needs Improvement"), (50, "Average"), (60, "Good"),
                               (70, "Very Good"), (80, "Excellent"), (90, "Outstanding")]:
            self.assertEqual(quiz.get_performance(percent)[0], label)


if __name__ == "__main__":
    unittest.main()
