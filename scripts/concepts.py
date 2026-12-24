"""Render exploratory workspace marks without replacing the current brand."""

import os
import sys

from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from studies import Wordmark, geom_to_d, path, svg

# Preserve the exploration palette independently of the adopted brand colors.
INK = "#1a1a1a"
PAPER = "#f3eee2"


def concepts():
    # Three independent pieces share an A silhouette and a common crossbar.
    confluence = unary_union([
        Polygon([(12, 84), (38, 16), (50, 16), (24, 84)]),
        Polygon([(54, 16), (66, 16), (92, 84), (78, 84)]),
        Polygon([(33, 58), (68, 58), (73, 71), (28, 71)]),
    ])

    # An open desk frame makes the workspace the outer shape; the roof reads A.
    workbench = unary_union([
        Polygon([(12, 80), (12, 45), (44, 17), (56, 17), (88, 45),
                 (88, 80), (74, 80), (74, 51), (50, 30), (26, 51), (26, 80)]),
        box(34, 53, 66, 65),
    ])

    # Two folded bands surround one shared opening, with a deliberate seam.
    knot = unary_union([
        Polygon([(10, 82), (39, 18), (58, 18), (29, 82)]),
        Polygon([(61, 24), (90, 82), (71, 82), (51, 40)]),
        Polygon([(35, 58), (60, 58), (67, 72), (29, 72)]),
    ])
    return {'confluence': confluence, 'workbench': workbench, 'knot': knot}


def main(out, font):
    os.makedirs(out, exist_ok=True)
    wm = Wordmark(font)
    for name, geom in concepts().items():
        assert geom.is_valid and geom.bounds[0] >= 0 and geom.bounds[2] <= 100
        d = geom_to_d(geom)
        files = {
            f'{name}-mark.svg': svg(100, 100, path(d, INK), 'Adroit'),
            f'{name}-icon.svg': svg(100, 100,
                f'<rect width="100" height="100" rx="23" fill="{INK}"/>\n' + path(d, PAPER), 'Adroit'),
        }
        text, width, ymin, ymax = wm.layout('Adroit', 46, .06)
        body = path(d, INK) + '\n' + f'<path fill="{INK}" transform="translate(118 {50-(ymin+ymax)/2:.2f})" d="{text}"/>'
        files[f'{name}-logo.svg'] = svg(118+width, 100, body, 'Adroit')
        for filename, content in files.items():
            with open(os.path.join(out, filename), 'w') as file:
                file.write(content)
        print(name, geom.bounds)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
