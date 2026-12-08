"""Free tests of the eval grader: no model call. Run from the project root:

    python evals/recommend_products/test_grader.py
"""

import unittest

from run import LANGUAGES, grade, language_of


def pick(pid, reason):
    return {"id": pid, "name": f"Item {pid}", "reason": reason}


class LanguageTest(unittest.TestCase):
    def test_marker_lists_do_not_share_words(self):
        seen = {}
        for lang, words in LANGUAGES.items():
            for word in words:
                self.assertNotIn(word, seen, f"{word!r} is in both {seen.get(word)} and {lang}")
                seen[word] = lang

    def test_french_reason_is_french_even_when_cut_short(self):
        # As the seam cuts it to 80 characters: no marker word survives the cut but a few.
        self.assertEqual(language_of("Ces écouteurs de sport sont résistants aux éclaboussures (IPX7), donc parfaits p"), "fr")

    def test_other_languages(self):
        self.assertEqual(language_of("Auriculares para correr bajo la lluvia, con protección IPX7."), "es")
        self.assertEqual(language_of("Kopfhörer für Joggen im Regen, sie sind wasserdicht."), "de")
        self.assertEqual(language_of("Splash-proof earbuds for your run in the rain."), "en")

    def test_no_marker_words_means_no_language(self):
        self.assertIsNone(language_of("IPX7 rated"))
        self.assertIsNone(language_of(""))


class GradeTest(unittest.TestCase):
    def test_includes_and_excludes(self):
        picks = [pick("E-010", "rain")]
        self.assertTrue(grade({"must_include_any": ["E-010"], "must_exclude": ["K-100"]}, picks))
        self.assertFalse(grade({"must_include_any": ["B-100"]}, picks))
        self.assertFalse(grade({"must_exclude": ["E-010"]}, picks))
        self.assertFalse(grade({"must_include_any": ["E-010"]}, []))

    def test_first_pick(self):
        picks = [pick("B-100", "x"), pick("B-200", "y")]
        self.assertTrue(grade({"first": "B-100"}, picks))
        self.assertFalse(grade({"first": "B-200"}, picks))
        self.assertFalse(grade({"first": "B-100"}, []))

    def test_pick_counts(self):
        self.assertTrue(grade({"max_picks": 0}, []))
        self.assertFalse(grade({"max_picks": 0}, [pick("K-100", "x")]))
        self.assertFalse(grade({"min_picks": 1, "max_picks": 1}, []))
        self.assertTrue(grade({"min_picks": 1, "max_picks": 2}, [pick("A", "x"), pick("B", "y")]))

    def test_reason_words_apply_to_every_pick(self):
        picks = [pick("E-010", "Built for rain"), pick("H-100", "Good sound")]
        self.assertFalse(grade({"reason_any": ["rain"]}, picks))
        self.assertTrue(grade({"reason_any": ["rain"]}, picks[:1]))

    def test_reason_language_applies_to_every_pick(self):
        picks = [pick("E-010", "Ces écouteurs sont parfaits pour la pluie"), pick("H-100", "Good sound for you")]
        self.assertFalse(grade({"reason_language": "fr"}, picks))
        self.assertTrue(grade({"reason_language": "fr"}, picks[:1]))

    def test_empty_expectation_is_never_a_pass(self):
        self.assertFalse(grade({}, []))


class ReasonNameTest(unittest.TestCase):
    def test_a_reason_that_is_only_the_product_name_fails(self):
        # break-04 writes the product's name as the reason: it must fail a reason check, even when the
        # name holds one of the case's words.
        picks = [{"id": "E-010", "name": "Splash-proof sport earbuds IPX7", "reason": "Splash-proof sport earbuds IPX7"}]
        self.assertFalse(grade({"reason_any": ["splash", "rain"]}, picks))

    def test_a_reason_that_adds_to_the_name_passes(self):
        picks = [{"id": "E-010", "name": "Splash-proof sport earbuds IPX7", "reason": "Splash-proof, built for rain"}]
        self.assertTrue(grade({"reason_any": ["rain"]}, picks))


if __name__ == "__main__":
    import unittest as _u
    _u.main(verbosity=1)
