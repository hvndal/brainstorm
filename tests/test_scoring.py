import unittest

from brainstorm.scoring import normalize_score, score_niche


class ScoringTests(unittest.TestCase):
    def test_strong_scores_are_not_weak(self):
        score = score_niche(
            {
                "demand": 9,
                "competition": 9,
                "monetization": 9,
                "differentiation": 9,
                "strategic_fit": 9,
            }
        )
        self.assertEqual(score["total"], 9.0)
        self.assertEqual(score["weak_reasons"], [])

    def test_low_category_makes_score_weak(self):
        score = score_niche(
            {
                "demand": 9,
                "competition": 9,
                "monetization": 9,
                "differentiation": 9,
                "strategic_fit": 2,
            }
        )
        self.assertTrue(score["weak_reasons"])
        self.assertTrue(any("strategic_fit" in reason for reason in score["weak_reasons"]))

    def test_scores_are_clamped(self):
        self.assertEqual(normalize_score(20), 10.0)
        self.assertEqual(normalize_score(-2), 0.0)
        self.assertEqual(normalize_score("invalid"), 0.0)


if __name__ == "__main__":
    unittest.main()
