"""Preview a subtly softened monochrome workbench against pure black and white."""

import argparse
import base64
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
PALETTES = {'soft': ('#252725', '#f4f3ef'), 'pure': ('#000000', '#ffffff')}


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


def main(*, softer=False):
    palettes = {'soft': ('#3b3d38', '#f1ede2'), 'pure': PALETTES['soft']} if softer else PALETTES
    assets = {}
    for name, (ink, paper) in palettes.items():
        assets[name] = {}
        for variant in ('mark', 'icon', 'logo'):
            content = (ROOT / f'concepts/workbench-{variant}.svg').read_text()
            content = content.replace('#1a1a1a', ink).replace('#f3eee2', paper)
            ET.fromstring(content)
            asset_name = ('softer' if name == 'soft' else 'previous-soft') if softer else name
            (ROOT / f'concepts/workbench-{asset_name}-mono-{variant}.svg').write_text(content)
            assets[name][variant] = uri(content.encode())
    html = (ROOT / 'output/workbench-duotone.html').read_text()
    old = json.loads(re.search(r'  const assets = (.*);', html)[1])
    html = html.replace(old['duotone']['icon'], assets['soft']['icon']).replace(old['duotone']['logo'], assets['soft']['logo'])
    html = html.replace(old['mono']['icon'], assets['pure']['icon'])
    html = html.replace('Adroit — 2色の作業台', 'Adroit — 柔らかい白黒')
    html = html.replace('フレームと、作業面。', '白黒を、ほんの少し柔らかく。')
    html = html.replace('濃い青緑で作業空間を囲み、琥珀色で作業面を示す。<br>作業台の形に、2つの色で役割を持たせた案。',
                        '黒にわずかな緑み、白にごく薄い温かみ。<br>色を感じさせすぎず、白黒の明快さを残す。')
    html = html.replace('data-option="duotone"', 'data-option="soft"').replace('data-option="mono"', 'data-option="pure"')
    html = html.replace('2色の作業台', '柔らかい白黒').replace('前の単色案', '純粋な白黒')
    html = html.replace('濃い青緑と琥珀</small>', '墨色と、ほぼ白の生成り</small>')
    html = html.replace('青緑と明るいマーク</small>', '黒 #000000 と白 #FFFFFF</small>')
    html = html.replace('2色と単色の比較', '柔らかい白黒と純粋な白黒の比較')
    descriptions = {
        'soft': {'name': '柔らかい白黒',
                 'meaning': '背景は、わずかに緑みを含む墨色。マークは、黄色に寄りすぎない、ごく薄い生成り。作業台全体を一色で描き、形のまとまりを戻す。',
                 'tradeoff': '墨色 #252725 ／ 白に近い生成り #F4F3EF。暗い面の強さを少し和らげながら、小さい表示でのコントラストを保つ。'},
        'pure': {'name': '純粋な白黒',
                 'meaning': '背景 #000000、マーク #FFFFFF。同じ形を純粋な白黒で表示し、わずかな色の違いを比較。',
                 'tradeoff': '輪郭が最も強く出る配色。柔らかい白黒では、暗い面を少し持ち上げ、白の冷たさを抑えている。'}
    }
    if softer:
        descriptions = {
            'soft': {'name': 'さらに柔らかく',
                     'meaning': '黒を少し明るいチャコールへ、白を淡いアイボリーへ。コントラストを少し和らげ、全体に温かみを加えた配色。',
                     'tradeoff': 'チャコール #3B3D38 ／ アイボリー #F1EDE2。形はそのまま、暗い面の圧迫感と白の強さを抑える。'},
            'pure': {'name': 'ひとつ前の案',
                     'meaning': '墨色 #252725 と、白に近い生成り #F4F3EF。ひとつ前の、白黒をわずかにずらした配色。',
                     'tradeoff': '前の案は白黒の明快さを強く残す。新しい案は暗部を少し明るくし、明部の温かみを増やしている。'}
        }
    html = re.sub(r'  const assets = .*;', lambda _: '  const assets = ' + json.dumps(assets) + ';', html)
    html = re.sub(r'  const concepts = .*;', lambda _: '  const concepts = ' + json.dumps(descriptions, ensure_ascii=False) + ';', html)
    for field, value in [('concept-meaning', descriptions['soft']['meaning']), ('concept-tradeoff', descriptions['soft']['tradeoff'])]:
        html = re.sub(r'(<p[^>]*id="' + field + r'">).*?(</p>)', lambda m: m[1] + value + m[2], html)
    html = re.sub(r'<p class="recommendation">.*?</p>', '<p class="recommendation">左が柔らかい白黒、右が純粋な白黒。同じ形・同じ大きさで、ロゴとアイコンの違いを比較できます。</p>', html)
    if softer:
        html = html.replace('Adroit — 柔らかい白黒', 'Adroit — さらに柔らかい白黒')
        html = html.replace('白黒を、ほんの少し柔らかく。', 'もう少し、穏やかに。')
        html = html.replace('黒にわずかな緑み、白にごく薄い温かみ。<br>色を感じさせすぎず、白黒の明快さを残す。',
                            '墨色を少し明るく、生成りを少し温かく。<br>形はそのままに、白と黒の強さをもう一段和らげる。')
        html = html.replace('<strong>柔らかい白黒</strong>', '<strong>さらに柔らかく</strong>')
        html = html.replace('<strong>純粋な白黒</strong>', '<strong>ひとつ前の案</strong>')
        html = html.replace('墨色と、ほぼ白の生成り</small>', 'チャコールとアイボリー</small>')
        html = html.replace('黒 #000000 と白 #FFFFFF</small>', '墨色と、ほぼ白の生成り</small>')
        html = html.replace('柔らかい白黒と純粋な白黒の比較', '柔らかさの比較')
        html = html.replace('id="concept-name">柔らかい白黒', 'id="concept-name">さらに柔らかく')
        html = html.replace('柔らかい白黒 のアプリアイコン', 'さらに柔らかい作業台のアプリアイコン')
        html = html.replace('Adroit のワードマークと柔らかい白黒', 'Adroit のワードマークとさらに柔らかい作業台')
        html = html.replace('左が柔らかい白黒、右が純粋な白黒。同じ形・同じ大きさで、ロゴとアイコンの違いを比較できます。',
                            '左が今回の案、右がひとつ前の案。同じ形・同じ大きさで、柔らかさの違いを比較できます。')
    assert len(html.encode()) < 1_000_000
    filename = 'workbench-softer-mono.html' if softer else 'workbench-soft-mono.html'
    (ROOT / 'output' / filename).write_text(html)
    print(f'Created 6 monochrome SVGs and output/{filename}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--softer', action='store_true')
    main(softer=parser.parse_args().softer)
