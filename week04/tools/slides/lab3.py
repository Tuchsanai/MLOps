"""LAB 3 artwork shared by the investigation, revert and reapply steps."""
from art import WHITE, circle, code, group, hilite, hot, ink, part, rect
from graph import HISTORY
from lab import OK, cross
from sources import DIGITS, output

BAD_ID = HISTORY['14@lab'][0]
REVERT_ID = HISTORY['17@lab'][0]
READER = 'python reader.py'
TAIL = 'tail -2 postcodes.txt'


def fault(node):
    """Mark the cause only once the tests at 13 and 14 have been compared."""
    assert node.name == '14@lab'
    a = circle(node.x, node.y, node.r+7, 'none', hot, 5)
    a += cross(node.x+node.r, node.y-node.r, 17)
    return part('fault', a, 305, 'pop')


def handwriting(x, y, threshold, pitch=19):
    """Draw the fourth handwritten digit after exactly the mask in clean.py."""
    data = DIGITS[3]['pixels']
    size = 8*pitch
    a = rect(-size/2-6, -size/2-6, size+12, size+12, WHITE, ink, 4, 6)
    pixels = ''
    for i, value in enumerate(data):
        if value and value >= threshold:
            pixels += rect((i%8-4)*pitch, (i//8-4)*pitch, pitch, pitch, ink,
                           extra=f'opacity="{value/16}"')
    a += group(pixels, extra='shape-rendering="crispEdges"')
    return group(a, x, y, extra=f'data-threshold="{threshold}"')


def postcode(x, y, step, size=49):
    """The handwritten address or the prediction recorded for that step."""
    address = (output('lab3 '+step, READER)[0].split()[1] if step
               else ''.join(str(d['digit']) for d in DIGITS))
    w = size*.612
    return (rect(x+w*.43, y-size*.85, w*1.14, size*1.08, hilite, r=5)
            + code(x, y, address, size))


def editor_result(key, step, x, y, size=28, *, leading=None):
    """nano leaves Git's confirmation under Ctrl+X in the next transcript section."""
    row = output('lab3 '+step, 'Ctrl+X')[0]
    if leading:
        split = row.index(']')+1
        a = code(x, y, row[:split], size, OK, anchor='start')
        a += code(x, y+leading, row[split+1:], size, OK, anchor='start')
    else:
        a = code(x, y, row, size, OK, anchor='start')
    return part(key, a, 130)
