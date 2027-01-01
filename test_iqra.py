"""Unit tests for the IQRA 114-surah progress tracker."""
import unittest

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


if __name__ == "__main__":
    unittest.main()
