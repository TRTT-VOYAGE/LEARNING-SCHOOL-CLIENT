"""Unit tests for the IQRA 114-surah progress tracker."""
import unittest
import re
from pathlib import Path
import json

from iqra import (
    IN_PROGRESS_SURAH_RANGES,
    ProgressTracker,
    SURAH_BY_NUMBER,
    SURAH_LIST,
    TOTAL_SURAHS,
    get_in_progress_verses,
)


class SurahCatalogueTests(unittest.TestCase):
    def test_catalogue_contains_exactly_114_surahs(self) -> None:
        self.assertEqual(len(SURAH_LIST), 114)
        self.assertEqual(TOTAL_SURAHS, 114)
        self.assertEqual(len(SURAH_BY_NUMBER), 114)

    def test_numbers_are_unique_and_contiguous(self) -> None:
        self.assertEqual([surah.number for surah in SURAH_LIST], list(range(1, 115)))

    def test_first_and_last_surahs_are_in_order(self) -> None:
        self.assertEqual(SURAH_LIST[0].name, "Al-Fatihah")
        self.assertEqual(SURAH_LIST[-1].name, "An-Nas")


class InProgressStudyTests(unittest.TestCase):
    def test_al_baqarah_documented_verses_one_through_one_hundred_one_are_in_progress(self) -> None:
        self.assertEqual(get_in_progress_verses(2), ((1, 101),))
        self.assertEqual(IN_PROGRESS_SURAH_RANGES[2], ((1, 101),))

    def test_in_progress_does_not_increase_completed_progress(self) -> None:
        tracker = ProgressTracker()
        self.assertEqual(tracker.completed_count, 1)
        self.assertEqual(tracker.remaining_count, 113)
        self.assertEqual(tracker.progress_percent, 0.88)
        self.assertNotIn(2, tracker.completed_numbers)

    def test_surahs_without_documented_segments_return_empty(self) -> None:
        self.assertEqual(get_in_progress_verses(1), ())

    def test_fifth_segment_does_not_complete_al_baqarah(self) -> None:
        tracker = ProgressTracker()
        self.assertEqual(get_in_progress_verses(2), ((1, 101),))
        self.assertNotIn(2, tracker.completed_numbers)
        self.assertEqual(tracker.completed_count, 1)
        self.assertEqual(tracker.remaining_count, 113)
        self.assertEqual(tracker.progress_percent, 0.88)

    def test_invalid_in_progress_surah_number_is_rejected(self) -> None:
        for invalid in (0, 115, -1, True):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    get_in_progress_verses(invalid)


class ProgressTrackerTests(unittest.TestCase):
    def test_owner_initial_state_marks_al_fatihah_complete(self) -> None:
        tracker = ProgressTracker()
        self.assertEqual(tracker.completed_count, 1)
        self.assertEqual(tracker.remaining_count, 113)
        self.assertEqual(tracker.progress_percent, 0.88)
        self.assertEqual(tracker.completed_surahs[0].number, 1)
        self.assertEqual(tracker.completed_surahs[0].name, "Al-Fatihah")
        self.assertEqual(len(tracker.remaining_surahs), 113)

    def test_explicit_empty_tracker_starts_at_zero(self) -> None:
        tracker = ProgressTracker(())
        self.assertEqual(tracker.completed_count, 0)
        self.assertEqual(tracker.remaining_count, 114)
        self.assertEqual(tracker.progress_percent, 0.0)
        self.assertEqual(len(tracker.remaining_surahs), 114)

    def test_marking_one_surah_updates_counts_and_percentage(self) -> None:
        tracker = ProgressTracker(())
        tracker.mark_completed(1)
        self.assertEqual(tracker.completed_count, 1)
        self.assertEqual(tracker.remaining_count, 113)
        self.assertEqual(tracker.progress_percent, 0.88)

    def test_duplicate_completion_is_idempotent(self) -> None:
        tracker = ProgressTracker(())
        tracker.mark_completed(1)
        tracker.mark_completed(1)
        self.assertEqual(tracker.completed_count, 1)

    def test_unmarking_restores_remaining_progress(self) -> None:
        tracker = ProgressTracker([1, 114])
        tracker.mark_incomplete(114)
        self.assertEqual(tracker.completed_count, 1)
        self.assertEqual(tracker.remaining_count, 113)

    def test_all_114_completed_equals_100_percent(self) -> None:
        tracker = ProgressTracker(range(1, 115))
        self.assertEqual(tracker.completed_count, 114)
        self.assertEqual(tracker.remaining_count, 0)
        self.assertEqual(tracker.progress_percent, 100.0)

    def test_invalid_surah_numbers_are_rejected(self) -> None:
        for invalid in (0, 115, -1, True):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    ProgressTracker().mark_completed(invalid)

    def test_invalid_initial_completion_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            ProgressTracker([1, 115])


from scripts.generate_iqra_log_entries import (
    DATA_PATH,
    LOG_PATH,
    LAST_SURAH,
    FIRST_SURAH,
    NOT_FILLED,
    append_entries,
    load_catalogue,
    render_entries,
)


class SurahMetadataAndLogGenerationTests(unittest.TestCase):
    def test_json_catalogue_has_114_contiguous_valid_records(self) -> None:
        surahs = load_catalogue()
        self.assertEqual(len(surahs), 114)
        self.assertEqual([item["number"] for item in surahs], list(range(1, 115)))
        self.assertTrue(all(item["name"].strip() for item in surahs))
        self.assertTrue(all(item["ayah_count"] > 0 for item in surahs))

    def test_quran_com_source_is_recorded(self) -> None:
        payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        self.assertEqual(payload["source"]["url"], "https://quran.com/surahs")
        self.assertEqual(payload["total_surahs"], 114)

    def test_surah_011_to_114_have_curated_notes(self) -> None:
    def test_surah_011_to_040_have_curated_notes(self) -> None:
        surahs = load_catalogue()
        self.assertEqual(len([s for s in surahs if 11 <= s["number"] <= 114]), 104)
        log_text = LOG_PATH.read_text(encoding="utf-8")
        for number in range(11, 115):
            match = re.search(
                rf"(?ms)^## Surah {number:03d} — .*?(?=^## Surah |\Z)",
                log_text,
            )
            self.assertIsNotNone(match, f"Surah {number:03d} entry missing")
            block = match.group(0)
            education = re.search(r"^- \*\*শিক্ষা \(এক লাইন\):\*\*\s*(.*?)\s*$", block, re.MULTILINE)
            application = re.search(r"^- \*\*কাজে লাগানো \(এক লাইন\):\*\*\s*(.*?)\s*$", block, re.MULTILINE)
            personal = re.search(r"^- \*\*আমার নিজের ভাষায়:\*\*[ \\t]*(.*?)[ \\t]*$", block, re.MULTILINE)
            self.assertIsNotNone(education)
            self.assertIsNotNone(application)
            self.assertIsNotNone(personal)
            self.assertTrue(education.group(1).strip())
            self.assertNotEqual(education.group(1).strip(), NOT_FILLED)
            self.assertTrue(application.group(1).strip())
            self.assertNotEqual(application.group(1).strip(), NOT_FILLED)
            self.assertEqual(personal.group(1).strip(), "")

    def test_complete_iqra_page_lists_all_114_surahs_from_catalogue(self) -> None:
        page_path = Path(__file__).resolve().parent / "docs" / "iqra" / "IQRA-114.html"
        page_text = page_path.read_text(encoding="utf-8")
        records = re.findall(
            r'<tr data-surah="(\d+)" data-name="([^"]+)" data-ayah-count="(\d+)">',
            page_text,
        )
        expected = [
            (str(item["number"]), item["name"], str(item["ayah_count"]))
            for item in load_catalogue()
        ]
        self.assertEqual(records, expected)
        self.assertEqual(len(re.findall(r'href="https://quran\.com/\d+"', page_text)), 114)
        self.assertIn("114/114 CATALOGUE + LEARNING-NOTE COVERAGE", page_text)
        self.assertIn("ব্যক্তিগত", page_text)
            self.assertTrue(education.group(1).strip())
            self.assertNotEqual(education.group(1).strip(), NOT_FILLED)
            self.assertTrue(application.group(1).strip())
            self.assertNotEqual(application.group(1).strip(), NOT_FILLED)

    def test_generator_is_idempotent_and_preserves_curated_notes(self) -> None:
        surahs = load_catalogue()
        log_text = LOG_PATH.read_text(encoding="utf-8")
        self.assertEqual(append_entries(log_text, surahs), log_text)
        self.assertIn("আল্লাহর একত্ব, তওবা", log_text)
        self.assertIn("ইতিহাসের পরিবর্তন", log_text)

    def test_partial_existing_target_entry_fails_closed(self) -> None:
        surahs = load_catalogue()
        log_text = LOG_PATH.read_text(encoding="utf-8")
        partial = log_text.replace("## Surah 040 — Ghafir", "## Surah 041 — Ghafir", 1)
        with self.assertRaises(ValueError):
            append_entries(partial, surahs)


if __name__ == "__main__":
    unittest.main()
