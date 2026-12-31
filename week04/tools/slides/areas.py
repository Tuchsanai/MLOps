"""Props from page 3, ordered from the last commit to the working copy."""
from art import (base, circle, group, hot, ink, light, MAIN, path,
                 rect, txt, use, WHITE)

REPO = 'Local Repository'
STAGE = 'Staging Area'
WORK = 'Working Directory'
AREAS = (REPO, STAGE, WORK)


def paper(x, y, w, h, fold=28, fill=base, stroke=4):
    """A sheet with a turned corner. Add the file contents separately."""
    shape = f'M0 0H{w-fold}L{w} {fold}V{h}H0Z'
    flap = f'M{w-fold} 0v{fold}h{fold}Z'
    return group(path(shape, fill, ink, stroke)+path(flap, light, ink, stroke), x, y)


def tray(x, y, scale=1, contents=''):
    """Draw the contents between the back and the lip of the staging tray."""
    back = path('M-94 -54H92L118 11H-117Z', light, ink, 6)
    lip = path('M-116 -16H-36L-29 1H28L38 -16H119V55H-116Z', hot, ink, 6)
    return group(back, x, y, scale)+contents+group(lip, x, y, scale)


def symbol(area, x, y, scale=1):
    """The photo, inbox and laptop from page 3, without its error symbol."""
    if area == REPO:
        photo = rect(-90, -110, 180, 221, base, ink, 7)
        photo += rect(-72, -94, 144, 141, light, ink, 5)
        photo += paper(-42, -77, 83, 107, 20, WHITE, 5)
        photo += path('M-25 -43H7M-25 -22H23M-25 -1H22', stroke=ink, w=6)
        photo += path('M-40 80H40', stroke=ink, w=7)
        photo += circle(0, 80, 14, MAIN, ink, 5)+circle(0, 80, 9, 'none', WHITE, 1.6)
        return group(photo, x, y, .55*scale, -9)
    if area == STAGE:
        file = paper(-55, -71, 110, 142, 32, stroke=6)
        file += path('M-34 -39H1M-34 -17H33M-34 5H33', stroke=ink, w=6)
        return group(tray(0, 48, contents=group(file, 2, -34, 1, 11)), x, y, .58*scale)
    if area == WORK:
        return group(use('laptop', -19), x, y, .52*scale, -4)
    raise ValueError(area)


def legend(area, x, y, size=33):
    return txt(x, y, area, size, 1)


def copy_arrow(start, end, y):
    """A large pink transfer arrow, distinct from the smaller Git pointers."""
    length = abs(end-start)
    shaft = f'M0 -15H{length-42}V-35L{length} 0L{length-42} 35V15H0Z'
    arrow = path(shaft, hot, base, 14)+path(shaft, hot, ink, 5.5)
    arrow += path(f'M10 -5H{length-34}', stroke=base, w=4)
    return group(arrow, start, y, 1, 0 if end > start else 180)
