"""Build flattened SVG files for the Adroit workbench mark."""

import os
import sys

from shapely import affinity
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from studies import INK, PAPER, Wordmark, geom_to_d, path, svg, workbench


def small_workbench(size):
    """Align upright edges and the work surface to the small output grid."""
    if size == 16:
        frame = Polygon([(2, 13), (2, 7), (7, 3), (9, 3), (14, 7),
                         (14, 13), (12, 13), (12, 8), (8, 5), (4, 8), (4, 13)])
        return unary_union([frame, box(5, 8, 11, 10)])
    frame = Polygon([(4, 26), (4, 14.5), (14, 5.5), (18, 5.5), (28, 14.5),
                     (28, 26), (23.5, 26), (23.5, 16.5), (16, 9.75), (8.5, 16.5), (8.5, 26)])
    return unary_union([frame, box(11, 17, 21, 21)])


def main(out_dir, font_path):
    os.makedirs(out_dir, exist_ok=True)
    mark = workbench()
    mark_d = geom_to_d(mark)

    files = {
        "adroit-mark.svg": svg(100, 100, path(mark_d, INK), "Adroit"),
        "adroit-mark-light.svg": svg(100, 100, path(mark_d, PAPER), "Adroit"),
        "adroit-icon.svg": svg(
            100, 100,
            f'<rect width="100" height="100" rx="23" fill="{INK}"/>\n' + path(mark_d, PAPER),
            "Adroit",
        ),
    }
    for size in (16, 32):
        small_d = geom_to_d(small_workbench(size))
        files[f"adroit-mark-{size}.svg"] = svg(size, size, path(small_d, INK), "Adroit")
        files[f"adroit-mark-{size}-light.svg"] = svg(size, size, path(small_d, PAPER), "Adroit")

    wm = Wordmark(font_path)

    # Keep the lettering size and visible gap from the proportion studies.
    size = 52
    gap = 16
    d, w, ymin, ymax = wm.layout("Adroit", size, 0)
    horizontal_mark = affinity.scale(mark, .6, .6, origin=(0, 0))
    x0, y0, x1, y1 = horizontal_mark.bounds
    hh = max(y1-y0, ymax-ymin) + 16
    ty = hh/2 - (ymin + ymax) / 2
    horizontal_mark = affinity.translate(horizontal_mark, 12-x0, hh/2-(y0+y1)/2)
    text_x = horizontal_mark.bounds[2] + gap
    body = lambda fill: (
        path(geom_to_d(horizontal_mark), fill) + "\n"
        + f'<path fill="{fill}" transform="translate({text_x:.2f} {ty:.2f})" d="{d}"/>'
    )
    hw = text_x + w + 12
    files["adroit-logo-horizontal.svg"] = svg(hw, hh, body(INK), "Adroit")
    files["adroit-logo-horizontal-light.svg"] = svg(hw, hh, body(PAPER), "Adroit")

    # Center the 130% mark in its own square, then separate the lettering below.
    square = 130
    gap = 10
    _, unit_width, _, _ = wm.layout("Adroit", 1, 0.015)
    size = square * .84 / unit_width
    d, w, ymin, ymax = wm.layout("Adroit", size, 0.015)
    vertical_mark = affinity.scale(mark, 1.3, 1.3, origin=(0, 0))
    x0, y0, x1, y1 = vertical_mark.bounds
    vertical_mark = affinity.translate(vertical_mark, square/2-(x0+x1)/2, square/2-(y0+y1)/2)
    vw = max(square, w)
    mx = (vw - square) / 2
    tx = (vw - w) / 2
    ty = square + gap - ymin
    vh = square + gap + (ymax - ymin) + 12
    body = lambda fill: (
        f'<g transform="translate({mx:.2f} 0)">' + path(geom_to_d(vertical_mark), fill) + "</g>\n"
        + f'<path fill="{fill}" transform="translate({tx:.2f} {ty:.2f})" d="{d}"/>'
    )
    files["adroit-logo-vertical.svg"] = svg(vw, vh, body(INK), "Adroit")
    files["adroit-logo-vertical-light.svg"] = svg(vw, vh, body(PAPER), "Adroit")

    for name, content in files.items():
        with open(os.path.join(out_dir, name), "w") as f:
            f.write(content)
        print(name, len(content))


if __name__ == "__main__":
    default_font = os.path.join(os.path.dirname(__file__), "..", "fonts", "Outfit", "Outfit-wght.ttf")
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else default_font)
