"""Check the logo files against what the README promises about them."""

from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from drawing import capital, measure
from sync_logo import differences, drawings, sync

INK, PAPER, VERMILION, WHITE = "#1b1014", "#f5f5f2", "#f2542d", "#ffffff"


def read(name):
    return (ROOT / "logo" / name).read_text()


def straight_edges(outline):
    """Yield the coordinate of every upright and level edge."""
    contour = []
    for command, arguments in outline:
        if command != "closePath":
            contour.append(arguments[-1])
            continue
        for (x0, y0), (x1, y1) in zip(contour, contour[1:] + contour[:1]):
            if (x0, y0) == (x1, y1):
                continue
            if x0 == x1:
                yield x0
            elif y0 == y1:
                yield y0
        contour = []


class DrawingTest(unittest.TestCase):
    def test_every_shape_fits_inside_its_canvas(self):
        for file in (ROOT / "logo").glob("*.svg"):
            with self.subTest(file=file.name):
                width, height, shapes = measure(file.read_text())
                self.assertTrue(shapes)
                for shape in shapes:
                    self.assertGreaterEqual(min(shape.x0, shape.y0), 0)
                    self.assertLessEqual(shape.x1, width)
                    self.assertLessEqual(shape.y1, height)

    def test_the_current_pane_is_the_only_one_in_vermilion(self):
        for name in ("mark", "mark-32", "mark-16", "logo-horizontal", "logo-vertical"):
            for suffix, ink in (("", INK), ("-light", PAPER)):
                with self.subTest(name=name, suffix=suffix):
                    _, _, shapes = measure(read(f"adroit-{name}{suffix}.svg"))
                    word = [ink] if "logo" in name else []
                    self.assertEqual([shape.fill for shape in shapes], [ink, VERMILION] + word)

    def test_the_icon_has_ink_panes_and_a_white_one_on_vermilion(self):
        source = read("adroit-icon.svg")
        self.assertRegex(source, rf'<rect [^>]*fill="{VERMILION}"')
        self.assertEqual([shape.fill for shape in measure(source)[2]], [INK, WHITE])

    def test_small_marks_put_their_straight_edges_on_whole_pixels(self):
        for size in (16, 32):
            width, height, shapes = measure(read(f"adroit-mark-{size}.svg"))
            self.assertEqual((width, height), (size, size))
            for shape in shapes:
                for edge in straight_edges(shape.outline):
                    self.assertEqual(edge, round(edge))


class ReadmeTest(unittest.TestCase):
    READMES = ("README.md", "README.ja.md")

    def test_the_minimum_widths_keep_the_panes_and_letters_apart(self):
        patterns = {
            "README.md": r"horizontal logo at least (\d+)px wide and the vertical logo at least (\d+)px",
            "README.ja.md": r"横組みは幅 (\d+)px 以上、縦組みは幅 (\d+)px 以上",
        }
        for readme, pattern in patterns.items():
            widths = re.search(pattern, (ROOT / readme).read_text()).groups()
            for name, pixels in zip(("horizontal", "vertical"), map(int, widths)):
                with self.subTest(readme=readme, name=name):
                    width, _, (panes, current, word) = measure(read(f"adroit-logo-{name}.svg"))
                    scale = pixels / width
                    top, baseline = capital(word)
                    gap = current.x0 - max(x for x in self.xs(panes) if x < current.x0)
                    self.assertGreaterEqual(gap * scale, 2)
                    self.assertGreaterEqual((baseline - top) * scale, 16)

    @staticmethod
    def xs(shape):
        return [x for _, arguments in shape.outline for x, _ in arguments]

    def test_the_stated_proportions_are_the_drawn_ones(self):
        _, _, (panes, current, word) = measure(read("adroit-logo-horizontal.svg"))
        top, baseline = capital(word)
        self.assertAlmostEqual((panes.y1 - panes.y0) / (baseline - top), 1.18, delta=.005)
        self.assertAlmostEqual(panes.y1, baseline, delta=.01)
        _, _, (panes, current, word) = measure(read("adroit-logo-vertical.svg"))
        self.assertAlmostEqual((current.x1 - panes.x0) / (word.x1 - word.x0), .68, delta=.005)
        self.assertAlmostEqual((panes.x0 + current.x1) / 2, (word.x0 + word.x1) / 2, delta=.01)

    def test_the_listed_colors_are_the_used_ones(self):
        used = set()
        for file in (ROOT / "logo").glob("*.svg"):
            used.update(color.upper() for color in re.findall(r'fill="(#\w+)"', file.read_text()))
        for readme in self.READMES:
            with self.subTest(readme=readme):
                self.assertEqual(set(re.findall(r"#[0-9A-F]{6}\b", (ROOT / readme).read_text())), used)

    def test_every_local_link_resolves(self):
        documents = [*ROOT.glob("*.md"), ROOT / "concepts/README.md", ROOT / "output/README.md",
                     ROOT / "output/brand-guide.html", ROOT / "output/logo-concepts.html"]
        for document in documents:
            text = document.read_text()
            for link in re.findall(r'\]\(([^)#\s]+)|(?:src|href)="([^"#$]+)"', text):
                link = link[0] or link[1]
                if not re.match(r"[a-z]+:", link):
                    with self.subTest(document=document.name, link=link):
                        self.assertTrue((document.parent / link).exists())


class PngTest(unittest.TestCase):
    def test_every_png_has_the_size_and_aspect_ratio_of_its_name(self):
        files = list((ROOT / "png").glob("*.png"))
        rendered = set()
        for file in files:
            with self.subTest(file=file.name):
                name, width, height = re.fullmatch(r"(.+)-(\d+)x(\d+)", file.stem).groups()
                size = struct.unpack(">II", file.read_bytes()[16:24])
                self.assertEqual(size, (int(width), int(height)))
                rendered.add(name)
                canvas = measure(read(name.replace("-square", "") + ".svg"))
                self.assertAlmostEqual(size[0], size[1] * canvas[0] / canvas[1], delta=1)
        drawn = {file.stem for file in (ROOT / "logo").glob("*.svg")}
        self.assertEqual(rendered, drawn | {"adroit-icon-square"})


class SyncTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.checkout, self.logo = Path(temporary.name, "Adroit"), Path(temporary.name, "logo")
        (self.checkout / "assets/logo").mkdir(parents=True)
        self.logo.mkdir()
        (self.checkout / "assets/logo/a.svg").write_text("new")
        (self.checkout / "assets/logo/notes.txt").write_text("not a logo")
        self.git("init", "-q")
        self.git("add", ".")
        self.git("-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                 "commit", "-qm", "logo")

    def git(self, *arguments):
        subprocess.run(["git", "-C", self.checkout, *arguments], check=True)

    def test_the_committed_drawings_replace_the_old_ones(self):
        (self.checkout / "assets/logo/a.svg").write_text("not committed")
        (self.logo / "a.svg").write_text("old")
        (self.logo / "dropped.svg").write_text("old")
        source = drawings(self.checkout, "HEAD")
        self.assertEqual(differences(source, self.logo), ["a.svg", "dropped.svg"])
        sync(source, self.logo)
        self.assertEqual({file.name: file.read_text() for file in self.logo.iterdir()}, {"a.svg": "new"})
        self.assertEqual(differences(source, self.logo), [])

    def test_an_empty_source_deletes_nothing(self):
        (self.logo / "a.svg").write_text("old")
        with self.assertRaises(ValueError):
            sync({}, self.logo)
        self.assertTrue((self.logo / "a.svg").exists())


if __name__ == "__main__":
    unittest.main()
