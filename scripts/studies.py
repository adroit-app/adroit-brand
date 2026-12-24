"""Drawing code shared by the design studies of the workbench mark.

Every shape is merged with polygon boolean operations into a single path, so
no renderer can show seams between abutting shapes or mask edges.
"""

from io import BytesIO

import uharfbuzz as hb

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

INK = "#3b3d38"
PAPER = "#f1ede2"


def workbench():
    """An A-shaped frame and its shared work surface."""
    frame = Polygon([
        (12, 80), (12, 45), (44, 17), (56, 17), (88, 45),
        (88, 80), (74, 80), (74, 51), (50, 30), (26, 51), (26, 80),
    ])
    # A small corner radius echoes the lettering without changing the silhouette.
    return unary_union([frame, box(34, 53, 66, 65)]).buffer(-1, quad_segs=4).buffer(1, quad_segs=4)


def geom_to_d(geom):
    polys = getattr(geom, "geoms", [geom])
    out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            coords = list(ring.coords)[:-1]
            head = coords[0]
            out.append(f"M{head[0]:.2f} {head[1]:.2f}")
            out.extend(f"L{x:.2f} {y:.2f}" for x, y in coords[1:])
            out.append("Z")
    return "".join(out)


def svg(view_w, view_h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {view_w:.2f} {view_h:.2f}" '
        f'role="img" aria-label="{title}">\n<title>{title}</title>\n{body}\n</svg>\n'
    )


def path(d, fill):
    return f'<path fill="{fill}" fill-rule="evenodd" d="{d}"/>'


class Wordmark:
    def __init__(self, font_path, weight=600):
        self.font = TTFont(font_path)
        if "fvar" in self.font and any(axis.axisTag == "wght" for axis in self.font["fvar"].axes):
            self.font = instantiateVariableFont(self.font, {"wght": weight}, inplace=True)
        self.glyphs = self.font.getGlyphSet()
        self.upm = self.font["head"].unitsPerEm
        self.order = self.font.getGlyphOrder()
        data = BytesIO()
        self.font.save(data)
        self.shaping_font = hb.Font(hb.Face(data.getvalue()))
        self.shaping_font.scale = (self.upm, self.upm)
        hb.ot_font_set_funcs(self.shaping_font)

    def layout(self, text, size, spacing_em):
        """Return (svg path d, width, ymin, ymax) with the baseline at y = 0."""
        sc = size / self.upm
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.shaping_font, buffer, {"kern": True, "liga": False})
        x = 0.0
        placed = []
        bounds = []
        for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
            name = self.order[info.codepoint]
            glyph = self.glyphs[name]
            px, py = x + position.x_offset*sc, -position.y_offset*sc
            placed.append((glyph, px, py))
            bp = BoundsPen(self.glyphs)
            glyph.draw(bp)
            if bp.bounds:
                x0, y0, x1, y1 = bp.bounds
                bounds.append((px+x0*sc, py-y1*sc, px+x1*sc, py-y0*sc))
            x += position.x_advance*sc + spacing_em*size
        xmin = min(b[0] for b in bounds)
        xmax = max(b[2] for b in bounds)
        ymin = min(b[1] for b in bounds)
        ymax = max(b[3] for b in bounds)
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.2f}")
        for glyph, px, py in placed:
            glyph.draw(TransformPen(pen, (sc, 0, 0, -sc, px-xmin, py)))
        return pen.getCommands(), xmax-xmin, ymin, ymax
