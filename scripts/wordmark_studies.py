"""Render eight independent wordmark studies in a single comparison sheet."""

import base64
from pathlib import Path
import xml.etree.ElementTree as ET

from shapely import affinity

from studies import INK, PAPER, Wordmark, geom_to_d, path, svg, workbench

ROOT = Path(__file__).resolve().parent.parent
STUDIES = [
    ('manrope-balanced', '均衡', 'Manrope', 600, 52, 10, 0, 1, '比較の出発点にした調整案。太さとまとまりを優先。'),
    ('manrope-quiet', '静か', 'Manrope', 500, 50, 8, -.005, .94, 'マークも少し小さく。文字の細さを穏やかな比率で受ける。'),
    ('sora-tool', '道具', 'Sora', 500, 48, 10, -.02, 1, '幾何学的な文字。作業用ツールとしての硬質さ。'),
    ('sora-strong', '強さ', 'Sora', 600, 50, 6, -.015, .96, '太く、近く。マークと文字を一つの塊に。'),
    ('outfit-clear', '素直', 'Outfit', 500, 52, 10, .015, 1, '端正な骨格と丸い曲線。少し余裕のある文字間。'),
    ('outfit-compact', '密度', 'Outfit', 600, 52, 6, 0, .94, '字間と距離を詰めた、コンパクトな構成。'),
    ('nunito-soft', '丸み', 'Nunito', 600, 52, 10, 0, 1, '丸い端部で、直線的なマークに柔らかさを添える。'),
    ('nunito-warm', '親しみ', 'Nunito', 700, 50, 8, .01, .94, '丸みと太さを強め、マークの大きさを少し抑える。'),
]


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


def main():
    output = ROOT/'concepts/typography'
    output.mkdir(parents=True, exist_ok=True)
    cards = []
    for key, name, family, weight, size, gap, tracking, mark_scale, note in STUDIES:
        wm = Wordmark(ROOT/f'fonts/{family}/{family}-wght.ttf', weight)
        assert wm.font['OS/2'].usWeightClass == weight
        geometry = affinity.scale(workbench(), mark_scale, mark_scale, origin=(50, 50))
        mark = geom_to_d(geometry)
        text, width, ymin, ymax = wm.layout('Adroit', size, tracking)
        ty = 50 - (ymin+ymax)/2
        horizontal = lambda fill: svg(100+gap+width, 100,
            path(mark, fill)+'\n'+f'<path fill="{fill}" transform="translate({100+gap:.2f} {ty:.2f})" d="{text}"/>', 'Adroit')
        vertical_size = size * 30/52
        vtext, vwidth, vymin, vymax = wm.layout('Adroit', vertical_size, max(0, tracking)+.02)
        view_width = max(100, vwidth)
        vty = geometry.bounds[3] + 12 - vymin
        vertical = svg(view_width, geometry.bounds[3]+12+vymax-vymin+12,
            f'<g transform="translate({(view_width-100)/2:.2f} 0)">'+path(mark, INK)+'</g>\n'
            +f'<path fill="{INK}" transform="translate({(view_width-vwidth)/2:.2f} {vty:.2f})" d="{vtext}"/>', 'Adroit')
        assets = {'horizontal': horizontal(INK), 'horizontal-light': horizontal(PAPER), 'vertical': vertical}
        for variant, data in assets.items():
            ET.fromstring(data)
            (output/f'{key}-{variant}.svg').write_text(data)
        cards.append(f'''<section class="study" aria-label="{name}">
<div class="description"><h2>{name}</h2><div class="family">{family} · {weight}</div><p>{note}</p></div>
<div class="horizontal light"><img src="{uri(assets['horizontal'].encode())}" alt="{name}の横組み、明るい背景"></div>
<div class="horizontal dark"><img src="{uri(assets['horizontal-light'].encode())}" alt="{name}の横組み、暗い背景"></div>
<div class="vertical"><img src="{uri(vertical.encode())}" alt="{name}の縦組み"><div class="spec">縦組み<br>文字 {size}px<br>マーク比 {mark_scale:g}</div></div>
</section>''')
    template = (ROOT/'scripts/wordmark-studies-template.html').read_text()
    assert template.count('<!-- STUDIES -->') == 1
    page = template.replace('<!-- STUDIES -->', '\n'.join(cards))
    assert len(page.encode()) < 1_000_000
    (ROOT/'output/wordmark-studies.html').write_text(page)
    print('Created 24 SVG studies and output/wordmark-studies.html')


if __name__ == '__main__':
    main()
