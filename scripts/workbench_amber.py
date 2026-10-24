"""Preview an amber-based workbench beside the paper-based duotone."""

import base64
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
COLORS = {'#f4f1e8': '#e8b54c', '#1b625b': '#174e48', '#ba751b': '#704319'}


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


def main():
    assets = {'amber': {}, 'paper': {}}
    for variant in ('mark', 'icon', 'logo'):
        original = (ROOT / f'concepts/workbench-duotone-{variant}.svg').read_text()
        colored = original
        for old, new in COLORS.items():
            colored = colored.replace(old, new)
        ET.fromstring(colored)
        (ROOT / f'concepts/workbench-amber-base-{variant}.svg').write_text(colored)
        assets['amber'][variant] = uri(colored.encode())
        assets['paper'][variant] = uri(original.encode())
    html = (ROOT / 'output/workbench-duotone.html').read_text()
    old_assets = json.loads(re.search(r'  const assets = (.*);', html)[1])
    html = html.replace(old_assets['duotone']['icon'], assets['amber']['icon'])
    html = html.replace(old_assets['duotone']['logo'], assets['amber']['logo'])
    html = html.replace(old_assets['mono']['icon'], assets['paper']['icon'])
    html = html.replace('Adroit — 2色の作業台', 'Adroit — 琥珀ベースの作業台')
    html = html.replace('フレームと、作業面。', '琥珀を、ベースに。')
    html = html.replace('濃い青緑で作業空間を囲み、琥珀色で作業面を示す。<br>作業台の形に、2つの色で役割を持たせた案。',
                        '琥珀色の背景に、濃い青緑のフレーム。<br>中央の作業面も深い色にして、小さいアイコンでも形を残す。')
    html = html.replace('data-option="duotone"', 'data-option="amber"').replace('data-option="mono"', 'data-option="paper"')
    html = html.replace('2色の作業台', '琥珀ベース').replace('前の単色案', '前の紙色ベース')
    html = html.replace('濃い青緑と琥珀</small>', '琥珀の背景と青緑のフレーム</small>')
    html = html.replace('青緑と明るいマーク</small>', '青緑のフレームと琥珀の作業面</small>')
    html = html.replace('2色と単色の比較', '琥珀ベースと紙色ベースの比較')
    descriptions = {
        'amber': {'name': '琥珀ベース',
                  'meaning': '背景を琥珀色にして、濃い青緑のフレームを載せる。中央の作業面は深い琥珀色にし、背景と一緒に潰れないように。',
                  'tradeoff': '背景 #E8B54C ／ フレーム #174E48 ／ 作業面 #704319。温かさと、Dock での見つけやすさを前に出す配色。'},
        'paper': {'name': '前の紙色ベース',
                  'meaning': '紙色の背景に、濃い青緑のフレームと琥珀色の作業面。前の2色案と比較。',
                  'tradeoff': '紙色ベースは穏やか。琥珀ベースはアイコン全体に色が乗り、より明るく活発な印象になる。'}
    }
    html = re.sub(r'  const assets = .*;', lambda _: '  const assets = ' + json.dumps(assets) + ';', html)
    html = re.sub(r'  const concepts = .*;', lambda _: '  const concepts = ' + json.dumps(descriptions, ensure_ascii=False) + ';', html)
    for field, value in [('concept-meaning', descriptions['amber']['meaning']), ('concept-tradeoff', descriptions['amber']['tradeoff'])]:
        html = re.sub(r'(<p[^>]*id="' + field + r'">).*?(</p>)', lambda m: m[1] + value + m[2], html)
    html = re.sub(r'<p class="recommendation">.*?</p>', '<p class="recommendation">琥珀ベースと前の紙色ベースを、同じ形・同じ大きさで比較できます。</p>', html)
    assert len(html.encode()) < 1_000_000
    (ROOT / 'output/workbench-amber.html').write_text(html)
    print('Created 3 amber-base SVGs and output/workbench-amber.html')


if __name__ == '__main__':
    main()
