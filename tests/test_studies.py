"""Check the lettering the design studies are drawn with."""

from pathlib import Path
import sys
import unittest

from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from studies import Wordmark


class WordmarkBoundsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        cls.wordmark = Wordmark(root / "fonts/Outfit/Outfit-wght.ttf")

    def bounds(self, outline):
        pen = BoundsPen(None)
        parse_path(outline, pen)
        return pen.bounds

    def test_layout_reports_the_visible_lettering_bounds(self):
        outline, width, ymin, ymax = self.wordmark.layout("Adroit", 52, 0)
        x0, y0, x1, y1 = self.bounds(outline)
        self.assertAlmostEqual(x0, 0, delta=.02)
        self.assertAlmostEqual(x1, width, delta=.02)
        self.assertAlmostEqual(y0, ymin, delta=.02)
        self.assertAlmostEqual(y1, ymax, delta=.02)

    def test_tracking_keeps_the_left_edge_and_expands_only_the_gaps(self):
        outline, width, _, _ = self.wordmark.layout("Adroit", 52, 0)
        spaced, spaced_width, _, _ = self.wordmark.layout("Adroit", 52, .03)
        self.assertAlmostEqual(self.bounds(outline)[0], self.bounds(spaced)[0], delta=.02)
        self.assertAlmostEqual(spaced_width-width, 5*52*.03, delta=.02)

    def test_medium_and_semibold_are_distinct_outlines(self):
        font = Path(__file__).resolve().parents[1] / "fonts/Outfit/Outfit-wght.ttf"
        medium = Wordmark(font, 500)
        self.assertNotEqual(medium.layout("Adroit", 52, 0)[0], self.wordmark.layout("Adroit", 52, 0)[0])


if __name__ == "__main__":
    unittest.main()
