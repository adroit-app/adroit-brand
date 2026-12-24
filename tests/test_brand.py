"""Check visual geometry contracts rather than serialized SVG formatting."""

from pathlib import Path
import sys
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET

from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build import main, workbench


class ExportGeometryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        root = Path(__file__).resolve().parents[1]
        main(cls.directory.name, root / "fonts/Outfit/Outfit-wght.ttf")

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def paths(self, name):
        root = ET.parse(Path(self.directory.name)/name).getroot()
        result = []
        def visit(element, x=0, y=0):
            transform = element.attrib.get('transform')
            if transform:
                tx, ty = map(float, re.findall(r'-?\d+(?:\.\d+)?', transform))
                x, y = x+tx, y+ty
            if element.tag.endswith('}path'):
                pen = BoundsPen(None)
                parse_path(element.attrib['d'], pen)
                x0, y0, x1, y1 = pen.bounds
                result.append((x0+x, y0+y, x1+x, y1+y))
            for child in element:
                visit(child, x, y)
        visit(root)
        return root, result

    def test_every_letter_and_mark_fits_inside_its_export(self):
        for file in Path(self.directory.name).glob('*.svg'):
            with self.subTest(file=file.name):
                root, bounds = self.paths(file.name)
                _, _, width, height = map(float, root.attrib['viewBox'].split())
                for x0, y0, x1, y1 in bounds:
                    self.assertGreaterEqual(x0, -.02)
                    self.assertGreaterEqual(y0, -.02)
                    self.assertLessEqual(x1, width+.02)
                    self.assertLessEqual(y1, height+.02)

    def test_horizontal_mark_keeps_sixty_percent_and_a_visible_gap(self):
        _, (mark, lettering) = self.paths('adroit-logo-horizontal.svg')
        regular = workbench().bounds
        self.assertAlmostEqual(mark[3]-mark[1], (regular[3]-regular[1])*.6, delta=.02)
        self.assertAlmostEqual(lettering[0]-mark[2], 16, delta=.02)

    def test_vertical_mark_has_its_own_centered_square_and_separate_wordmark(self):
        _, (mark, lettering) = self.paths('adroit-logo-vertical.svg')
        regular = workbench().bounds
        self.assertAlmostEqual(mark[3]-mark[1], (regular[3]-regular[1])*1.3, delta=.02)
        self.assertAlmostEqual((mark[0]+mark[2])/2, 65, delta=.02)
        self.assertAlmostEqual((mark[1]+mark[3])/2, 65, delta=.02)
        self.assertAlmostEqual(lettering[1], 140, delta=.02)
        self.assertAlmostEqual(lettering[2]-lettering[0], 130*.84, delta=.02)


if __name__ == "__main__":
    unittest.main()
