"""Build the current identity overview and self-contained usage guide."""

import base64
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent


def content(name):
    return (ROOT/'logo'/name).read_text()


def uri(data):
    return 'data:image/svg+xml;base64,' + base64.b64encode(data.encode()).decode()


def embed(name, x, y, width, height):
    source = content(name)
    view = list(map(float, ET.fromstring(source).attrib['viewBox'].split()))
    scale = min(width/view[2], height/view[3])
    tx = x+(width-view[2]*scale)/2
    ty = y+(height-view[3]*scale)/2
    body = source.split('>', 1)[1].rsplit('</svg>', 1)[0]
    return f'<g transform="translate({tx:.3f} {ty:.3f}) scale({scale:.5f})">{body}</g>'


def main():
    ink, paper = '#3b3d38', '#f1ede2'
    board = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" role="img" aria-label="Adroit identity overview">
<title>Adroit identity overview</title>
<rect width="1200" height="760" fill="{paper}"/>
<rect x="600" width="600" height="280" fill="{ink}"/>
<rect y="280" width="400" height="480" fill="#e7e3d7"/>
<rect x="400" y="280" width="400" height="480" fill="{ink}"/>
<g font-family="sans-serif" font-size="14" fill="{ink}"><text x="36" y="42">Horizontal / Light</text><text x="36" y="324">Vertical / Light</text><text x="836" y="324">Application icon</text></g>
<g font-family="sans-serif" font-size="14" fill="{paper}"><text x="636" y="42">Horizontal / Dark</text><text x="436" y="324">Vertical / Dark</text></g>
{embed('adroit-logo-horizontal.svg', 60, 96, 480, 100)}
{embed('adroit-logo-horizontal-light.svg', 660, 96, 480, 100)}
{embed('adroit-logo-vertical.svg', 112, 380, 176, 280)}
{embed('adroit-logo-vertical-light.svg', 512, 380, 176, 280)}
{embed('adroit-icon.svg', 916, 398, 168, 168)}
{embed('adroit-icon.svg', 892, 626, 64, 64)}
{embed('adroit-mark.svg', 988, 626, 64, 64)}
{embed('adroit-mark-32.svg', 1084, 642, 32, 32)}
</svg>'''
    ET.fromstring(board)
    docs = ROOT/'docs'
    docs.mkdir(exist_ok=True)
    (docs/'brand-overview.svg').write_text(board)

    vertical = content('adroit-logo-vertical.svg')
    guide = vertical.replace('<title>Adroit</title>', '<title>Adroit vertical construction</title>\n'
        '<rect x=".5" y=".5" width="129" height="129" fill="none" stroke="#93998d" stroke-width=".6" stroke-dasharray="2 2"/>\n'
        '<path d="M10.4 140H119.6" stroke="#93998d" stroke-width=".6"/>')
    (docs/'vertical-construction.svg').write_text(guide)
    replacements = {
        'HORIZONTAL': content('adroit-logo-horizontal.svg'),
        'HORIZONTAL_LIGHT': content('adroit-logo-horizontal-light.svg'),
        'VERTICAL': content('adroit-logo-vertical.svg'),
        'VERTICAL_LIGHT': content('adroit-logo-vertical-light.svg'),
        'OVERVIEW': board, 'GUIDE': guide,
        'SMALL16': content('adroit-mark-16.svg'), 'SMALL32': content('adroit-mark-32.svg'),
        'SMALL16_LIGHT': content('adroit-mark-16-light.svg'), 'SMALL32_LIGHT': content('adroit-mark-32-light.svg'),
        'MARK': content('adroit-mark.svg'), 'MARK_LIGHT': content('adroit-mark-light.svg'),
        'ICON': content('adroit-icon.svg'),
    }
    template = (ROOT/'scripts/brand-guide-template.html').read_text()
    for key, data in replacements.items():
        template = template.replace('__'+key+'__', uri(data))
    assert '__OVERVIEW__' not in template and len(template.encode()) < 1_000_000
    (ROOT/'output/brand-guide.html').write_text(template)
    (ROOT/'output/brand-usage-preview.html').write_text(template)
    print('Created docs/brand-overview.svg and output/brand-guide.html')


if __name__ == '__main__':
    main()
