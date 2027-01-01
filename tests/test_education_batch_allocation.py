"""Integrity checks for the Owner-authorized Education batch and feature allocation."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "BATCH-REGISTRY.md"
BLUEPRINT = ROOT / "docs" / "DIAMOND-AI-5000-FEATURE-BLUEPRINT.md"

BATCHES = {
    "B011": "B006",
    "B012": "B006",
    "B013": "B007",
    "B014": "B007",
    "B015": "B008",
    "B016": "B008",
    "B017": "B009",
    "B018": "B009",
    "B019": "B010",
    "B020": "B010",
    "B021": "B011",
    "B022": "B011",
    "B023": "B012",
    "B024": "B012",
    "B025": "B013",
    "B026": "B013",
    "B027": "B014",
    "B028": "B014",
}
ALLOCATIONS = {
    "DAI-0901": ("B019", "DAI-0901-WP01"),
    "DAI-0902": ("B019", "DAI-0902-WP01"),
    "DAI-1001": ("B021", "DAI-1001-WP01"),
    "DAI-0751": ("B016", "DAI-0751-WP01"),
    "DAI-1201": ("B025", "DAI-1201-WP01"),
    "DAI-1351": ("B028", "DAI-1351-WP01"),
}

class EducationBatchAllocationTests(unittest.TestCase):
    def test_all_new_batch_records_exist_with_parent_links(self):
        registry = REGISTRY.read_text(encoding="utf-8")
        for batch, parent in BATCHES.items():
            path = ROOT / "docs" / "work-packages" / batch / "BATCH-RECORD.md"
            self.assertTrue(path.is_file(), batch)
            self.assertIn(f"**Parent batch:** {parent}", path.read_text(encoding="utf-8"))
            self.assertIn(batch, registry)
            self.assertIn(parent, registry)

    def test_generation_four_precedes_generation_five(self):
        for batch in ("B011", "B012", "B013", "B014", "B015", "B016"):
            self.assertIn("**Generation:** 4", (ROOT / "docs/work-packages" / batch / "BATCH-RECORD.md").read_text(encoding="utf-8"))
        for batch in ("B017", "B018", "B019", "B020", "B021", "B022", "B023", "B024", "B025", "B026", "B027", "B028"):
            self.assertIn("**Generation:** 5", (ROOT / "docs/work-packages" / batch / "BATCH-RECORD.md").read_text(encoding="utf-8"))

    def test_six_feature_allocations_match_origin_and_work_package(self):
        registry = REGISTRY.read_text(encoding="utf-8")
        blueprint = BLUEPRINT.read_text(encoding="utf-8")
        for feature, (batch, wp) in ALLOCATIONS.items():
            identity = f"{feature} (origin Batch: {batch})"
            self.assertIn(identity, registry)
            self.assertIn(identity, blueprint)
            batch_docs = list((ROOT / "docs/work-packages" / batch).glob("*.md"))
            self.assertTrue(any(wp in doc.read_text(encoding="utf-8") for doc in batch_docs), wp)
        self.assertEqual(len(ALLOCATIONS), 6)

    def test_b002_historical_gap_is_preserved(self):
        content = REGISTRY.read_text(encoding="utf-8")
        self.assertIn("S001–S009 remain HISTORICAL GAP", content)
        self.assertIn("not recreated", content)

if __name__ == "__main__":
    unittest.main()
