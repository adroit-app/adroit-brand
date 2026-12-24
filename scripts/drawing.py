"""Measure the shapes of a logo SVG in the units of its canvas."""

from collections import namedtuple
import re
import xml.etree.ElementTree as ET

from fontTools.misc.transform import Identity
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

Shape = namedtuple("Shape", "fill outline x0 y0 x1 y1")


def transformed(matrix, attribute):
    for name, numbers in re.findall(r"(\w+)\(([^)]*)\)", attribute):
        matrix = getattr(matrix, name)(*map(float, numbers.split()))
    return matrix


def measure(source):
    """Return (width, height, [Shape of each path, in drawing order])."""
    root = ET.fromstring(source)
    shapes = []

    def visit(element, matrix):
        matrix = transformed(matrix, element.get("transform", ""))
        if element.tag.endswith("}path"):
            outline, bounds = RecordingPen(), BoundsPen(None)
            parse_path(element.get("d"), TransformPen(outline, matrix))
            outline.replay(bounds)
            shapes.append(Shape(element.get("fill"), outline.value, *bounds.bounds))
        for child in element:
            visit(child, matrix)

    visit(root, Identity)
    _, _, width, height = map(float, root.get("viewBox").split())
    return width, height, shapes


def capital(word):
    """Return the top and the baseline of the A that starts the wordmark."""
    end = next(i for i, (command, _) in enumerate(word.outline) if command == "closePath")
    ys = [y for _, arguments in word.outline[:end] for _, y in arguments]
    return min(ys), max(ys)
