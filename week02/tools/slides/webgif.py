"""Build the 27 single-play slide GIFs, source-resolution lenses and review sheets.

Run python webgif.py from any directory. Use e.g. python webgif.py p20-3
to rebuild a single cue. Only files in img/gif are written.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from io import BytesIO
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
WEB = ROOT / 'web'
OUT = ROOT / 'img/gif'
SIZE = (1339, 1012)
LENS = (720, 440)
ORANGE, TEAL, NAVY = '#f56406', '#00846c', '#102941'
SHOTS = {name.split('-')[0]: dict(data, path=WEB / f'{name}.png')
         for name, data in json.loads((WEB / 'shots.json').read_text('utf-8')).items()}


@dataclass(frozen=True)
class Action:
    shot: str
    button: str
    outline: str = ''      # e.g. outline the label too, but click only the checkbox
    hover: bool = False    # show Off / already-selected rows without toggling them


@dataclass(frozen=True)
class Cue:
    actions: tuple[Action, ...]
    result: str
    checks: tuple[str, ...]
    lens: tuple[str, float, float, float]  # shot, left, top, width in original pixels
    before: tuple[str, int] | None = None  # page before scrolling, hold in ms


# Coordinates for the mouse and all outlines come from shots.json. Lenses
# have their own framing to retain a nearby icon, label, or adjacent row.
CUES = {
    'p20-1': Cue((Action('a1', 'plus'), Action('a2', 'new-repository')),
                 'b1', ('title',), ('a2', 1531, 102, 249)),
    'p20-2': Cue((Action('b1', 'name', 'name-field'),), 'b2', ('available',),
                 ('b2', 756, 310, 320)),
    'p20-3': Cue((Action('b2', 'visibility'), Action('b3', 'private')),
                 'b4', ('visibility',), ('b4', 1448, 787, 220)),
    'p20-4': Cue((Action('b4', 'readme', 'readme-state'),), 'b5', ('readme-state',),
                 ('b5', 1495, 930, 189)),
    'p20-5': Cue((Action('b5', 'create'),), 'c1', ('private', 'readme'),
                 ('b5', 1439, 1388, 255)),
    'p21-1': Cue((Action('c1', 'code'),), 'c2', ('https',),
                 ('c2', 928, 466, 234)),
    'p21-2': Cue((Action('c2', 'copy'),), 'c3', ('copy',),
                 ('c3', 1353, 562, 222)),

    'p23-1': Cue((Action('d1', 'avatar'), Action('d2', 'settings')),
                 'd3a', ('settings',), ('d2', 1163, 416, 161)),
    'p23-2': Cue((Action('d3b', 'developer-settings'),), 'd4', ('menu',),
                 ('d3b', 65, 849, 260), before=('d3a', 900)),
    'p23-3': Cue((Action('d4', 'personal-access-tokens'), Action('d5', 'tokens-classic')),
                 'd6', ('title',), ('d5', 94, 306, 225)),
    'p23-4': Cue((Action('d6', 'generate-new-token'), Action('d7', 'classic')),
                 'g1', ('title',), ('d7', 1393, 202, 317)),

    # g1 already contains the typed Note. g5, h7 and i7 are the last
    # available screenshots. Do not synthesize an unobserved success state.
    'p24-1': Cue((Action('g1', 'note'),), 'g1', ('note',),
                 ('g1', 350, 201, 141)),
    'p24-2': Cue((Action('g1', 'expiration'), Action('g2', '30-days')),
                 'g3', ('expiration',), ('g2', 369, 365, 187)),
    'p24-3': Cue((Action('g3', 'repo', 'repo-row'),), 'g4', ('repo-group',),
                 ('g4', 358, 445, 124)),
    'p24-4': Cue((Action('g5', 'generate-token'),), 'g5', (),
                 ('g5', 353, 834, 148), before=('g4', 1700)),

    'p30-1': Cue((Action('h1', 'name'),), 'h2', ('available',),
                 ('h2', 215, 126, 140)),
    'p30-2': Cue((Action('h2', 'visibility'), Action('h3', 'private')),
                 'h4', ('visibility',), ('h4', 599, 397, 164)),
    'p30-3': Cue((Action('h4', 'readme', hover=True), Action('h5', 'create')),
                 'h6', (), ('h5', 616, 751, 162)),
    'p30-4': Cue((Action('h6', 'https'), Action('h7', 'copy')),
                 'h7', (), ('h6', 245, 378, 142)),

    'p41-1': Cue((Action('e1', 'name', 'name-field'),), 'e2', ('available',),
                 ('e2', 756, 358, 239)),
    'p41-2': Cue((Action('e2', 'visibility'), Action('e3', 'private')),
                 'e4', ('visibility',), ('e4', 1448, 787, 220)),
    'p41-3': Cue((Action('e4', 'readme', 'readme-state', hover=True), Action('e4', 'create')),
                 'i1', ('title', 'quick-setup'), ('e4', 1439, 1388, 255)),

    'p42-1': Cue((Action('i1', 'upload-link'),), 'j1', ('title',),
                 ('i1', 316, 664, 194)),
    'p42-2': Cue((Action('j1', 'choose-your-files'),), 'i3', ('three-files',),
                 ('j1', 960, 440, 330)),
    'p42-3': Cue((Action('i4', 'three-files', hover=True), Action('i4', 'open')),
                 'i5', ('names',), ('i4', 389, 66, 139)),
    'p42-4': Cue((Action('i5', 'commit'),), 'i6', ('names', 'commit-count'),
                 ('i5', 98, 901, 169)),
    'p42-5': Cue((Action('i6', 'code'), Action('i7', 'copy')),
                 'i7', ('https',), ('i7', 818, 371, 147)),
}


def load_shot(shot):
    spec = SHOTS[shot]
    with Image.open(spec['path']) as im:
        if list(im.size) != spec['size']:
            raise ValueError(f'{shot}: check dimensions in shots.json')
        return im.convert('RGB')


def save_lens(dest, cue):
    shot, x, y, width = cue.lens
    im = load_shot(shot)
    box = (x, y, x + width, y + width * LENS[1] / LENS[0])
    if x < 0 or y < 0 or box[2] > im.width or box[3] > im.height:
        raise ValueError(f'{shot}: invalid lens {box}')
    crop = im.resize(LENS, Image.Resampling.LANCZOS, box=box)
    # Where several menu choices share the crop, distinguish the right row.
    if shot in {'a2', 'd2', 'd3b', 'd5', 'd7', 'g2'} and not SHOTS[shot]['baked']:
        target = next(a.button for a in cue.actions if a.shot == shot)
        _, top, _, height = SHOTS[shot]['targets'][target]
        scale = LENS[0] / width
        y1 = round((top * im.height - y) * scale)
        y2 = round(((top + height) * im.height - y) * scale)
        ImageDraw.Draw(crop).rounded_rectangle((6, y1, LENS[0]-7, y2), radius=16,
                                               outline=ORANGE, width=7)
    crop.save(dest, optimize=True)


def placement(shot):
    width, height = SHOTS[shot]['size']
    scale = min(SIZE[0] / width, SIZE[1] / height)
    w, h = round(width * scale), round(height * scale)
    return (SIZE[0] - w) // 2, (SIZE[1] - h) // 2, w, h


def screen(shot):
    left, top, width, height = placement(shot)
    canvas = Image.new('RGB', SIZE, 'white')
    canvas.paste(load_shot(shot).resize((width, height), Image.Resampling.LANCZOS),
                 (left, top))
    return canvas


def bounds(shot, target):
    x, y, w, h = SHOTS[shot]['targets'][target]
    left, top, width, height = placement(shot)
    return (left + x * width, top + y * height,
            left + (x + w) * width, top + (y + h) * height)


def aim(action):
    x1, y1, x2, y2 = bounds(action.shot, action.button)
    return round((x1 + x2) / 2), round((y1 + y2) / 2)


def ui_palette(compact=False):
    """Shared, undithered ramps keep small type stable across every frame."""
    colors = []
    def ramp(a, b, count):
        for i in range(count):
            colors.append(tuple(round(lo + i * (hi-lo) / (count-1))
                                for lo, hi in zip(a, b)))

    white = (255, 255, 255)
    ramp((31, 35, 40), (223, 228, 233), 16 if compact else 43)
    for rgb in ((16, 41, 65), (31, 136, 61), (9, 105, 218),
                (245, 100, 6), (0, 132, 108)):
        ramp(rgb, white, 8 if compact else 13)
    colors += [(0, 0, 0), (246, 248, 250), (209, 217, 224), (236, 238, 240),
               (221, 244, 255), (230, 234, 239), (154, 167, 184), (139, 139, 139),
               (230, 78, 2), (255, 96, 0), (207, 34, 46), (64, 84, 107)]
    if not compact:
        ramp((10, 50, 96), (221, 244, 255), 16)
        ramp((0, 78, 19), (61, 165, 84), 9)
        ramp((183, 50, 0), (255, 115, 15), 10)
        colors += [(240, 242, 244), (238, 242, 246), (25, 31, 36)]
    palette = Image.new('P', (1, 1))
    palette.putpalette(bytes(c for rgb in dict.fromkeys(colors) for c in rgb))
    return palette


def outlined(im, shot, names, color):
    if not names or SHOTS[shot]['baked']:
        return im
    out = im.copy()
    draw = ImageDraw.Draw(out)
    for name in names:
        x1, y1, x2, y2 = map(round, bounds(shot, name))
        # Pillow strokes inwards. Tight rows have less than 6 px of room
        # between the control and neighbouring text.
        dx = 4 if name == 'upload-link' else 7 if name == 'private' else 10
        dy = 5 if name == 'available' else 7 if name in {
            'title', 'note', 'expiration', '30-days', 'new-repository', 'private'
        } else 10
        draw.rounded_rectangle((x1-dx, y1-dy, x2+dx-1, y2+dy-1), radius=10,
                               outline=color, width=4)
    return out


def pointer(radius=0, alpha=0):
    """Antialias the moving overlay only. Its hotspot is (30, 30)."""
    scale = 4
    layer = Image.new('RGBA', (60*scale, 60*scale))
    draw = ImageDraw.Draw(layer)
    if radius:
        a, b = (30-radius)*scale, (30+radius)*scale-1
        draw.ellipse((a, a, b, b), outline=(245, 100, 6, alpha), width=3*scale)
    path = [(0, 0), (0, 23), (6, 17), (11, 27), (16, 25), (11, 15), (18, 15)]
    points = [((30+x)*scale, (30+y)*scale) for x, y in path]
    draw.polygon(points, fill='white')
    draw.line(points + points[:1], fill=NAVY, width=2*scale, joint='curve')
    return layer.resize((60, 60), Image.Resampling.LANCZOS)


ARROW = pointer()
RINGS = [pointer(r, a) for r, a in [(8, 255), (14, 218), (20, 160), (26, 94)]]


def path_to(start, end):
    x, y = end
    if start is None:
        start = (x + (213 if x < SIZE[0]/2 else -213),
                 y + (128 if y < SIZE[1]/2 else -128))
    dx, dy = start[0]-x, start[1]-y
    for index in range(10):
        t = 1 - index/10
        yield round(x + t*t*dx), round(y + t*t*dy)


def encode(cue, screens, compact=False):
    palette = ui_palette(compact)
    frames, durations = [], []

    def indexed(im):
        return im.quantize(palette=palette, dither=Image.Dither.NONE)

    def add(im, duration):
        frames.append(im)
        durations.append(duration)

    if cue.before:
        add(indexed(screens[cue.before[0]]), cue.before[1])

    previous = None
    for action in cue.actions:
        shot = action.shot
        plain = screens[shot]
        add(indexed(plain), 900)
        base = outlined(plain, shot, (action.outline or action.button,),
                        TEAL if action.hover else ORANGE)
        still = indexed(base)

        def move(pos, overlay, duration):
            x, y = pos[0]-30, pos[1]-30
            patch = base.crop((x, y, x+60, y+60))
            patch.paste(overlay, mask=overlay.getchannel('A'))
            frame = still.copy()
            frame.paste(indexed(patch), (x, y))
            add(frame, duration)

        tip = aim(action)
        for pos in path_to(previous, tip):
            move(pos, ARROW, 60)
        move(tip, ARROW, 500 if action.hover else 300)
        if not action.hover:
            for ring in RINGS:
                move(tip, ring, 50)
        previous = tip

    add(indexed(outlined(screens[cue.result], cue.result, cue.checks, TEAL)), 2000)
    buf = BytesIO()
    # No Netscape loop extension. Keep each frame in place for the next delta,
    # including the final, mouse-free frame after the 2 s result hold.
    frames[0].save(buf, 'GIF', save_all=True, append_images=frames[1:],
                   optimize=True, disposal=1, duration=durations)
    return buf.getvalue()


def build(name):
    cue = CUES[name]
    shots = {action.shot for action in cue.actions} | {cue.result}
    if cue.before:
        shots.add(cue.before[0])
    screens = {shot: screen(shot) for shot in shots}
    data = encode(cue, screens)
    if len(data) > 350_000:
        data = encode(cue, screens, compact=True)
    if len(data) > 350_000:
        raise ValueError(f'{name} is too large ({len(data)} B)')
    (OUT / f'{name}.gif').write_bytes(data)
    save_lens(OUT / f'{name}-lens.png', cue)
    return name, len(data)


def review():
    """Decode the files on disk, including their actual GIF disposal/deltas."""
    font = ImageFont.load_default(size=19)
    card_w, card_h = 412, 358
    sheet = Image.new('RGB', (card_w*4, card_h*len(CUES)), '#e4ebf1')
    labels = ImageDraw.Draw(sheet)
    n_actions = sum(len(c.actions) for c in CUES.values())
    details = Image.new('RGB', (360*4, 182*((n_actions+3)//4)), '#e4ebf1')
    captions = ImageDraw.Draw(details)
    cell = 0
    for row, (name, cue) in enumerate(CUES.items()):
        top = row*card_h
        time = cue.before[1] if cue.before else 0
        holds = {time+i*2000+1500: act for i, act in enumerate(cue.actions)}
        with Image.open(OUT / f'{name}.gif') as gif, Image.open(OUT / f'{name}-lens.png') as lens:
            assert gif.size == SIZE and lens.size == LENS and 'loop' not in gif.info, name
            assert gif.n_frames == 1+len(cue.actions)*16-4*sum(a.hover for a in cue.actions)+bool(cue.before), name
            samples = (0, gif.n_frames//2, gif.n_frames-1)
            elapsed = 0
            for i in range(gif.n_frames):
                gif.seek(i)
                assert gif.disposal_method == 1
                if i in samples:
                    col = samples.index(i)
                    sheet.paste(gif.convert('RGB').resize((400, 302), Image.Resampling.LANCZOS),
                                (col*card_w+6, top+43))
                    labels.text((col*card_w+10, top+11), f'{name}   /   {i+1} of {gif.n_frames}',
                                fill=NAVY, font=font)
                if elapsed in holds:
                    act = holds[elapsed]
                    x, y = aim(act)
                    left, up = max(0, min(x-174, SIZE[0]-348)), max(0, min(y-68, SIZE[1]-136))
                    pos_x, pos_y = cell%4*360, cell//4*182
                    details.paste(gif.crop((left, up, left+348, up+136)).convert('RGB'),
                                  (pos_x+6, pos_y+38))
                    label = f'{name} / {act.shot} / {act.button}'
                    captions.text((pos_x+7, pos_y+8), label, fill=NAVY, font=font)
                    cell += 1
                elapsed += gif.info['duration']
            assert gif.info['duration'] == 2000 and elapsed == time+2000*(1+len(cue.actions)), name
            assert elapsed <= 7000
            sheet.paste(lens.resize((400, 244), Image.Resampling.LANCZOS), (3*card_w+6, top+72))
            labels.text((3*card_w+10, top+11), f'{name}   /   lens', fill=NAVY, font=font)
    assert cell == n_actions
    sheet.save(OUT / 'contact.png')
    details.save(OUT / 'targets.png')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('names', nargs='*', help='optional cue names such as p20-3')
    parser.add_argument('-j', '--jobs', type=int, default=min(6, os.cpu_count() or 1))
    args = parser.parse_args()
    names = list(dict.fromkeys(args.names or CUES))
    if set(names)-CUES.keys() or args.jobs < 1:
        parser.error('check cue names and worker count')
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=min(len(names), args.jobs)) as pool:
        for name, count in pool.map(build, names):
            print(f'{name:6} {count:7} bytes', flush=True)
    if all((OUT / f'{n}{suffix}').exists() for n in CUES for suffix in ('.gif', '-lens.png')):
        review()


if __name__ == '__main__':
    main()
