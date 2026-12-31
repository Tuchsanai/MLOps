"""Min faces right, Kong faces left. The origin and scale match img/min-kong.svg."""
from xml.etree import ElementTree as ET

from art import TEAL, base, circle, defs, group, ink, part, path


POSES = ('neutral', 'curious', 'shock', 'smile', 'point', 'thumbs_up')


def _layers():
    """Reuse the original drawing on both sides of the moving features."""
    art = ET.fromstring(defs())
    (*blazer, lapels, face, tint, brows, left, right, lashes, pupils, mouth, tongue,
     fringe, shade, shine, lock, drop) = art.find("g[@id='min']")
    (*hoodie, hood, folds, strings, laces, seam, skin, shadow, eyebrows, eyes,
     glasses, nose, lips, cheeks, hair, streak, gloss) = art.find("g[@id='kong']")

    # Min's nose and cheek hatching share the pupil group in the original.
    details = ET.Element('g', pupils.attrib)
    details.extend(pupils[-2:])
    del pupils[-2:]

    def svg(*nodes):
        return ''.join(ET.tostring(node, encoding='unicode') for node in nodes)

    return {
        'min': (svg(*blazer), svg(lapels, face, tint), svg(brows, left, right, lashes, pupils, mouth, tongue),
                svg(details, fringe, shade, shine, lock), svg(drop)),
        'kong': (svg(*hoodie), svg(hood, folds, strings, laces, seam, skin, shadow), svg(eyebrows, eyes, lips),
                 svg(glasses, nose, cheeks, hair, streak, gloss), ''),
    }


_LAYERS = _layers()


def _oval(x, y, rx, ry, fill):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="none"/>'


def _eye(x, y, is_min, right, closed, curious):
    # Both look towards the other speaker. Min has a heavier upper lash line.
    if closed:
        a = path('M-14 6Q-1 -15 14 5', stroke=ink, w=6)
        if is_min:
            a += path('M12 3l6 -2' if right else 'M-12 3l-6 -2', stroke=ink, w=4)
    else:
        dx = 4 if is_min else -4
        dy = -1 if curious else 2
        if is_min:
            a = path('M-15 0C-15 -20 14 -22 15 -2C16 19 -13 22 -15 0Z', base, ink, 3)
            a += path('M-15 -2Q-12 -15 0 -15Q12 -15 15 -3', stroke=ink, w=5)
            a += path('M13 -6L18 -9' if right else 'M-13 -6L-19 -9', stroke=ink, w=4.5)
        else:
            a = _oval(0, 0, 14.5, 16, base)
        a += _oval(dx, dy, 9.5, 12.5, ink)
        a += circle(dx-2, dy-4.5, 3.8, base)
    return group(a, x, y)


def _expression(name, pose):
    is_min = name == 'min'
    curious = pose == 'curious'
    grin = pose in ('smile', 'thumbs_up')
    if is_min:
        brows = ('M-34 -12Q-23 -20 -11 -14M36 -13Q49 -12 58 -18' if curious else
                 'M-35 -10Q-24 -18 -10 -13M36 -14Q48 -20 60 -11')
        eyes = [(-18, 10), (48, 9)]
    else:
        brows = ('M-63 -26L-43 -21M-16 -28Q-10 -33 0 -25L15 -23' if curious else
                 'M-68 -23Q-58 -30 -45 -24M-6 -24Q6 -30 18 -22')
        eyes = [(-56, 7), (5, 8)]
    a = path(brows, stroke=ink, w=4.5)
    for right, (x, y) in zip((False, True), eyes):
        closed = pose == 'smile' or (pose == 'thumbs_up' and right == is_min)
        if grin:
            a += _oval(x, y+20, 13, 5.5, '#ffa086')
        a += _eye(x, y, is_min, right, closed, curious)

    if curious:
        mouth = path('M-7 1C-8 -9 6 -11 7 -1C9 8 -6 10 -7 1Z', '#a93e3c', ink, 3.5)
        mouth += path('M-4 2Q1 -1 4 2Q1 7 -4 2Z', '#ff9989')
    elif grin:
        mouth = path('M-21 -9Q0 -4 21 -10Q18 12 1 14Q-15 14 -21 -9Z', '#a13839', ink, 4)
        mouth += path('M-18 -7Q0 -3 18 -8L15 -2Q0 2 -15 -1Z', base)
        mouth += path('M-10 7Q0 0 12 6Q1 17 -10 7Z', '#ff9b88')
    elif pose == 'point':
        mouth = path('M-16 -6Q2 -1 16 -7Q11 11 -1 10Q-13 9 -16 -6Z', '#c85146', ink, 3.5)
        mouth += path('M-8 5Q0 0 8 4Q1 11 -8 5Z', '#ffab92')
    else:
        mouth = path('M-12 -1Q0 5 12 -2', stroke=ink, w=4)
    return a + group(mouth, 17 if is_min else -26, 45, rot=-3 if is_min else 3)


def _arm(name, pointing):
    """The raised forearm bends back towards the face. Mirror just the arm."""
    is_min = name == 'min'
    cloth, shade = (TEAL, '#08716f') if is_min else ('#f18a28', '#e37019')
    skin = '#ffd7b1'
    arm = path('M56 91Q76 86 89 122L98 137L115 80L163 93Q158 153 124 197'
               'Q103 219 77 196Q58 178 56 140L53 112', cloth, ink, 5)
    arm += path('M60 153Q80 191 103 186Q131 178 159 103Q149 164 121 196'
                'Q103 215 80 195Q67 180 60 153Z', shade)
    arm += path('M98 137L92 159M97 141L83 151', stroke=ink, w=4)
    if pointing:
        hand = ('M115 84L119 64Q104 39 119 25L139 10L162 -26C171 -37 184 -28 178 -15'
                'L158 20Q172 22 171 36Q181 41 174 55Q177 65 165 70L155 76L151 94Z')
        folds = ('M158 20Q140 14 135 23M171 36L147 32M174 55L149 49'
                 'Q139 47 144 37M149 49C139 50 142 62 156 64')
        thumb = 'M119 25Q131 16 138 22L148 30C153 37 145 43 138 39L132 35Q134 46 124 51'
    else:
        hand = ('M115 83L118 69Q105 55 113 33L129 9L134 -10C137 -23 151 -21 153 -8'
                'Q156 7 151 20L171 23Q184 26 178 39Q185 48 177 56Q180 66 169 70'
                'Q170 79 154 80L151 94Z')
        folds = ('M178 39L150 36Q138 32 145 20L151 20M177 56L147 52Q138 48 146 35'
                 'M169 70L149 67Q139 63 146 52M154 80Q143 77 149 67')
        thumb = 'M121 25Q138 27 131 46'
    arm += path(hand, skin, ink, 5)
    arm += path('M119 57Q130 72 155 75L150 83L119 77L122 66Z', '#ef9e7c')
    arm += path(folds, stroke=ink, w=3.8)+path(thumb, skin, ink, 3.8)
    cuff = 'M113 74L165 88L159 109L107 94Z'
    arm += path(cuff, '#16a7a1' if is_min else '#ff9c3f', ink, 5)
    if is_min:
        arm += circle(120, 87, 4.5, base, ink, 2.5)
    else:
        arm += path('M124 83l-2 8M135 86l-2 8M146 89l-2 8', stroke=shade, w=3.5)
    return arm if is_min else f'<g transform="scale(-1 1)">{arm}</g>'


def person(name, pose='neutral', x=0, y=0, s=1, rot=0, *, key=None):
    """Draw 'min' or 'kong' at face centre (x, y). See POSES for valid poses.

    Use the same optional key across steps to animate only changes in expression.
    """
    if name not in _LAYERS or pose not in POSES:
        raise ValueError((name, pose))
    body, head, original, front, drop = _LAYERS[name]
    # Tuck the shoulder behind the lapel or the hood.
    if pose in ('point', 'thumbs_up'):
        arm = _arm(name, pose == 'point')
        body += part(key+'-arm', arm) if key else arm
    features = original if pose == 'shock' else _expression(name, pose)
    if key:
        features = part(key, features, effect='expression')
    a = body + head + features + front
    if pose == 'shock' and drop:
        a += part(key+'-drop', drop) if key else drop
    return group(a, x, y, s, rot, f'stroke="{ink}" stroke-width="5" data-person="{name}" data-pose="{pose}"')
