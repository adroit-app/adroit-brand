"""Build a teal frame and amber work surface, with a self-contained preview."""

import base64
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
TEAL = '#1b625b'
AMBER = '#ba751b'
PAPER = '#f4f1e8'


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


def main():
    mark = (ROOT / 'concepts/workbench-mark.svg').read_text()
    outline = ET.fromstring(mark).find('{http://www.w3.org/2000/svg}path').attrib['d']
    pieces = outline.split('Z')
    assert len(pieces) == 3 and not pieces[2]
    frame = f'<path fill="{TEAL}" d="{pieces[0]}Z"/>'
    surface = f'<path fill="{AMBER}" d="{pieces[1]}Z"/>'
    colored = frame + '\n' + surface
    mark = re.sub(r'<path[^>]+/>', lambda _: colored, mark)
    icon = mark.replace('<title>Adroit</title>', f'<title>Adroit</title>\n<rect width="100" height="100" rx="23" fill="{PAPER}"/>')
    logo = (ROOT / 'concepts/workbench-logo.svg').read_text()
    logo = re.sub(r'<path[^>]+/>', lambda _: colored, logo, count=1)
    assets = {'duotone': {}, 'mono': {}}
    for variant, content in [('mark', mark), ('icon', icon), ('logo', logo)]:
        ET.fromstring(content)
        (ROOT / f'concepts/workbench-duotone-{variant}.svg').write_text(content)
        assets['duotone'][variant] = uri(content.encode())
        assets['mono'][variant] = uri((ROOT / f'concepts/workbench-jade-{variant}.svg').read_bytes())

    html = (ROOT / 'output/logo-concepts.html').read_text()
    html = html.replace('Adroit — ロゴの方向性', 'Adroit — 2色の作業台')
    html = html.replace('Adroit の、次のかたち。', 'フレームと、作業面。')
    html = html.replace('複数のエージェントを、一つの作業空間で扱う。<br>名前の A と、作業が集まる場所を起点にした3つの候補。',
                        '濃い青緑で作業空間を囲み、琥珀色で作業面を示す。<br>作業台の形に、2つの色で役割を持たせた案。')
    html = html.replace('grid-template-columns:repeat(3,minmax(0,1fr))', 'grid-template-columns:repeat(2,minmax(0,1fr))')
    nav = '''<nav class="options" aria-label="2色と単色の比較">
    <button type="button" class="option" data-option="duotone" aria-pressed="true"><img src="../concepts/duotone-icon.svg" alt=""><span><strong>2色の作業台</strong><small>濃い青緑と琥珀</small></span></button>
    <button type="button" class="option" data-option="mono" aria-pressed="false"><img src="../concepts/mono-icon.svg" alt=""><span><strong>前の単色案</strong><small>青緑と明るいマーク</small></span></button>
  </nav>'''
    html = re.sub(r'<nav class="options".*?</nav>', lambda _: nav, html, flags=re.S)
    html = html.replace('confluence-icon.svg', 'duotone-icon.svg').replace('confluence-logo.svg', 'duotone-logo.svg')
    html = html.replace('合流する A', '2色の作業台')
    descriptions = {
        'duotone': {'name': '2色の作業台',
                    'meaning': '濃い青緑は、作業を支えるフレーム。琥珀色は、仕事が集まる中央の作業面。紙色の背景で、2つの役割を見分けやすくする。',
                    'tradeoff': 'フレーム #1B625B ／ 作業面 #BA751B ／ 背景 #F4F1E8。小さい表示でも作業面が埋もれないよう、琥珀色は少し深めに。'},
        'mono': {'name': '前の単色案',
                 'meaning': '青緑の背景に、明るい色で作業台を描いた前の案。同じ形で、配色による印象の違いを比較。',
                 'tradeoff': '輪郭の一体感は強い。2色案では中央に視線が集まり、作業面を持つ場所としての意味を加えられる。'}
    }
    for field, value in [('concept-meaning', descriptions['duotone']['meaning']), ('concept-tradeoff', descriptions['duotone']['tradeoff'])]:
        html = re.sub(r'(<p[^>]*id="' + field + r'">).*?(</p>)', lambda m: m[1] + value + m[2], html)
    start = html.index('  const concepts = {')
    end = html.index('  document.querySelectorAll', start)
    html = html[:start] + '  const assets = ' + json.dumps(assets) + ';\n  const concepts = ' + json.dumps(descriptions, ensure_ascii=False) + ';\n' + html[end:]
    html = html.replace('`../concepts/${id}-icon.svg`', 'assets[id].icon')
    html = html.replace('`../concepts/${id}-logo.svg`', 'assets[id].logo')
    html = re.sub(r'<p class="recommendation">.*?</p>', '<p class="recommendation">2色案は、濃い青緑のフレームと琥珀色の作業面。比較ボタンで、実寸アイコン・ロゴ・Dock の表示がすべて切り替わります。</p>', html)
    def image(match):
        reference = match[1]
        if reference.startswith('../concepts/'):
            name, variant = Path(reference).stem.rsplit('-', 1)
            return 'src="' + assets[name][variant] + '"'
        return 'src="' + uri((ROOT / 'output' / reference).resolve().read_bytes()) + '"'
    html = re.sub(r'src="(\.\./[^\"]+\.svg)"', image, html)
    assert '../concepts/' not in html
    assert len(html.encode()) < 1_000_000
    (ROOT / 'output/workbench-duotone.html').write_text(html)
    print('Created 3 duotone SVGs and output/workbench-duotone.html')


if __name__ == '__main__':
    main()
