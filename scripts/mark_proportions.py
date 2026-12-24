"""Compare mark sizes on fixed canvases so lettering never rescales with them."""

import base64
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from shapely import affinity

from studies import INK, PAPER, Wordmark, geom_to_d, path, svg, workbench

ROOT = Path(__file__).resolve().parent.parent
RATIOS = [.55, .70, .85, 1, 1.15, 1.30, 1.45, 1.60]
FONTS = [('Manrope', 600), ('Sora', 600), ('Outfit', 600), ('Nunito', 700)]


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


def main():
    output = ROOT/'concepts/proportions'
    output.mkdir(parents=True, exist_ok=True)
    assets = {}
    for family, weight in FONTS:
        wm = Wordmark(ROOT/f'fonts/{family}/{family}-wght.ttf', weight)
        text, width, ymin, ymax = wm.layout('Adroit', 52, 0)
        vtext, vwidth, vymin, vymax = wm.layout('Adroit', 30, .02)
        assets[family] = {}
        for ratio in RATIOS:
            key = str(round(ratio*100))
            mark = affinity.scale(workbench(), ratio, ratio, origin=(0, 0))
            x0, y0, x1, y1 = mark.bounds
            mark_width, mark_height = x1-x0, y1-y0
            left = (400-mark_width-16-width)/2
            horizontal_mark = affinity.translate(mark, left-x0, 80-(y0+y1)/2)
            assert 0 <= horizontal_mark.bounds[0] and horizontal_mark.bounds[2] < 400
            def horizontal(fill):
                return svg(400, 160, path(geom_to_d(horizontal_mark), fill)+'\n'
                    +f'<path fill="{fill}" transform="translate({left+mark_width+16:.2f} {80-(ymin+ymax)/2:.2f})" d="{text}"/>', 'Adroit')
            top = (200-mark_height-12-(vymax-vymin))/2
            vertical_mark = affinity.translate(mark, 100-(x0+x1)/2, top-y0)
            vertical = svg(200, 200, path(geom_to_d(vertical_mark), INK)+'\n'
                +f'<path fill="{INK}" transform="translate({100-vwidth/2:.2f} {top+mark_height+12-vymin:.2f})" d="{vtext}"/>', 'Adroit')
            variants = {'horizontal': horizontal(INK), 'horizontal-light': horizontal(PAPER), 'vertical': vertical}
            assets[family][key] = {}
            for variant, content in variants.items():
                ET.fromstring(content)
                (output/f'{family.lower()}-{key}-{variant}.svg').write_text(content)
                assets[family][key][variant] = uri(content.encode())
    cards = []
    for ratio in RATIOS:
        key = str(round(ratio*100))
        data = assets['Manrope'][key]
        cards.append(f'''<section class="study" aria-label="マーク {key}%">
<div class="description"><h2>{key}%</h2><p>{'基準のマークサイズ' if ratio == 1 else '100%のサイズを基準に拡大・縮小'}</p></div>
<div class="horizontal light"><img data-ratio="{key}" data-kind="horizontal" src="{data['horizontal']}" alt="マーク{key}%の横組み、明るい背景"></div>
<div class="horizontal dark"><img data-ratio="{key}" data-kind="horizontal-light" src="{data['horizontal-light']}" alt="マーク{key}%の横組み、暗い背景"></div>
<div class="vertical"><img data-ratio="{key}" data-kind="vertical" src="{data['vertical']}" alt="マーク{key}%の縦組み"></div>
</section>''')
    template = (ROOT/'scripts/mark-proportions-template.html').read_text()
    page = template.replace('<!-- STUDIES -->', '\n'.join(cards)).replace('__ASSETS__', json.dumps(assets))
    assert len(page.encode()) < 1_000_000
    (ROOT/'output/mark-proportions.html').write_text(page)
    print('Created 96 SVGs and output/mark-proportions.html; fixed text sizes and visible gaps throughout')


if __name__ == '__main__':
    main()
