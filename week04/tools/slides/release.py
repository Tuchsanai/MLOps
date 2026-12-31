"""A gold Git tag, distinct from the branch labels in graph.py.

Draw a tag beside an existing Commit, in the same coordinate system as graph():
    history = graph('repo', commits, branches, head)
    history += tag('first', 'v1.0', commits[0], x=190, y=285)
Place it to either side of the target, clear of its hash. Use label() for a
loose tag. All positions are centres, angles in degrees, dimensions in SVG units.
"""
from math import cos, hypot, radians, sin

from art import base, circle, code, group, ink, part, path
from graph import Commit

GOLD = '#ffd44d'
BRASS = '#a75b08'


def _eye(w, h):
    return w/2 - .35*h


def label(name, x, y, *, w=208, h=79, fs=36, angle=-6, right=False):
    """Draw just the punched label, with its eyelet on the left or right."""
    # The clipped end and eyelet are mirrored together. Type always stays upright.
    a, b = w/2, h/2
    d = f'M{-a} 0L{-a+.83*b} {-b}H{a}V{b}H{-a+.83*b}Z'
    edge = max(3.6, h*.052)
    shape = path(d, GOLD, ink, edge)
    shape += path(f'M{-a+.83*b} {b-edge}H{a-edge}V{b*.57}L{-a+.88*b} {b*.76}Z', '#efac1c')
    shape += path(f'M{-a+.6*b} {-b*.34}L{-a+b} {-b*.77}H{a-.33*b}', stroke='#fff2aa', w=edge)
    eye = -_eye(w, h)
    shape += circle(eye, 0, .154*h, BRASS, ink, edge*.55)
    shape += circle(eye, 0, .088*h, base, ink, edge*.45)
    if right:
        shape = '<g transform="scale(-1 1)">'+shape+'</g>'
    if name:
        shape += code((-.205 if right else .205)*h, fs*.34, name, fs,
                      maxw=w-.8*h)
    return group(shape, x, y, 1, angle)


def tag(key, name, target: Commit, x, y, *, w=208, h=79, fs=36, angle=None):
    """Tie a label to the rim of target. Keep key stable across slide steps."""
    right = x < target.x
    if angle is None:
        angle = -6 if right else 6
    eye = _eye(w, h) * (1 if right else -1)
    ex, ey = x+eye*cos(radians(angle)), y+eye*sin(radians(angle))
    dx, dy = ex-target.x, ey-target.y
    distance = hypot(dx, dy)
    if distance <= target.r:
        raise ValueError('Place the tag outside the commit.')
    px = target.x + target.r*dx/distance
    py = target.y + target.r*dy/distance
    cx, cy = (px+ex)/2, (py+ey)/2+min(42, abs(px-ex)*.36)
    cord = f'M{ex} {ey}Q{cx} {cy} {px} {py}'
    a = label(name, x, y, w=w, h=h, fs=fs, angle=angle, right=right)
    a += path(cord, stroke=ink, w=8) + path(cord, stroke='#ffcb44', w=3.5)
    a += circle(px, py, 9, GOLD, ink, 3.3) + circle(px-2, py-2, 3, base)
    return part('release-'+key, group(a, extra=f'data-tag="{name}" data-target="{target.name}"'), 125, 'pop')
