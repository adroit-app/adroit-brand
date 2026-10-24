"""Create color studies and a self-contained comparison for the workbench mark."""

import base64
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
PALETTES = {
    'jade': ('#16776b', '#effaf4'),
    'blue': ('#3455c5', '#f2f5ff'),
    'amber': ('#e8b54c', '#34342b'),
}


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


def main():
    assets = {}
    for name, (base, foreground) in PALETTES.items():
        assets[name] = {}
        for variant in ('mark', 'icon', 'logo'):
            data = (ROOT / f'concepts/workbench-{variant}.svg').read_text()
            if variant == 'icon':
                data = data.replace('#1a1a1a', base).replace('#f3eee2', foreground)
            else:
                data = data.replace('fill="#1a1a1a"', f'fill="{base}"', 1)
            ET.fromstring(data)
            (ROOT / f'concepts/workbench-{name}-{variant}.svg').write_text(data)
            assets[name][variant] = uri(data.encode())

    html = (ROOT / 'output/logo-concepts.html').read_text()
    html = html.replace('Adroit — ロゴの方向性', 'Adroit — 作業台の配色')
    html = html.replace('Adroit の、次のかたち。', '作業台に、色を。')
    html = html.replace('複数のエージェントを、一つの作業空間で扱う。<br>名前の A と、作業が集まる場所を起点にした3つの候補。',
                        '作業台の形はそのままに。<br>群青・青緑・琥珀を、小さいアイコンと利用場面で比較。')
    html = html.replace('ロゴの候補', '作業台ロゴの配色')
    html = html.replace('現在の矢のアイコン', '丸なしの矢のアイコン')
    for old, new in [('confluence', 'jade'), ('workbench', 'blue'), ('knot', 'amber')]:
        html = html.replace(old, new)
    for old, new in [('合流する A', '青緑'), ('作業台 エージェント', '群青 エージェント'),
                     ('<strong>作業台</strong>', '<strong>群青</strong>'), ('結び目', '琥珀'),
                     ('別々の作業が一つになる', '落ち着きと親しみやすさ'),
                     ('エージェントのための場所', '明快さと道具らしさ'),
                     ('仕事をつなぐ手つき', '温かさと見つけやすさ')]:
        html = html.replace(old, new)
    start = html.index('  const concepts = {')
    end = html.index('  document.querySelectorAll', start)
    descriptions = {
        'jade': {'name': '青緑', 'meaning': '落ち着いた青緑に、わずかに緑を含む明るいマーク。毎日使う作業場としての穏やかさと、親しみやすさを持たせる。',
                 'tradeoff': '第一候補。白黒より柔らかく、青一色の開発ツールとも少し距離を取れる。暗い背景では、明るいマークが輪郭を支える。'},
        'blue': {'name': '群青', 'meaning': '少し紫を含む群青に、青みのある白。操作の明快さと、作業を支える道具らしさを前に出す。',
                 'tradeoff': '最も素直な方向。小さい表示でもコントラストを取りやすい一方、青系のアプリアイコンの中では形での識別が大切になる。'},
        'amber': {'name': '琥珀', 'meaning': '黄みの強い琥珀に、暗いオリーブ色のマーク。木の作業台を思わせる温かさと、Dock での見つけやすさを狙う。',
                  'tradeoff': '最も温かく軽快な方向。明るさは目を引くが、落ち着きよりも活発さが先に伝わる。'}
    }
    html = html[:start] + '  const assets = ' + json.dumps(assets) + ';\n  const concepts = ' + json.dumps(descriptions, ensure_ascii=False) + ';\n' + html[end:]
    html = html.replace('`../concepts/${id}-icon.svg`', 'assets[id].icon')
    html = html.replace('`../concepts/${id}-logo.svg`', 'assets[id].logo')
    html = re.sub(r'<p class="recommendation">.*?</p>', '<p class="recommendation">第一候補は青緑。作業台の落ち着きを保ちながら、白黒にはなかった親しみやすさを加えられます。色の名前を押すと、すべての利用イメージが切り替わります。</p>', html)
    for field, value in [('concept-meaning', descriptions['jade']['meaning']), ('concept-tradeoff', descriptions['jade']['tradeoff'])]:
        html = re.sub(r'(<p[^>]*id="' + field + r'">).*?(</p>)', lambda m: m[1] + value + m[2], html)
    def image(match):
        reference = match[1]
        if reference.startswith('../concepts/'):
            stem = Path(reference).stem
            name, variant = stem.rsplit('-', 1)
            return 'src="' + assets[name][variant] + '"'
        return 'src="' + uri((ROOT / 'output' / reference).resolve().read_bytes()) + '"'
    html = re.sub(r'src="(\.\./[^\"]+\.svg)"', image, html)
    assert '../concepts/' not in html
    assert len(html.encode()) < 1_000_000
    (ROOT / 'output/workbench-colors.html').write_text(html)
    print('Created 9 color SVGs and output/workbench-colors.html')


if __name__ == '__main__':
    main()
