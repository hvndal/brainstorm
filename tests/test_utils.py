import unittest

from brainstorm.utils import parse_json_object, slugify


class UtilsTests(unittest.TestCase):
    def test_parse_json_object_accepts_code_fences(self):
        raw = '```json\n{"niches": []}\n```'
        self.assertEqual(parse_json_object(raw), {"niches": []})

    def test_parse_json_object_rejects_invalid_json(self):
        self.assertIsNone(parse_json_object("not json"))

    def test_slugify(self):
        self.assertEqual(slugify("Home Cooking!"), "home-cooking")


if __name__ == "__main__":
    unittest.main()
