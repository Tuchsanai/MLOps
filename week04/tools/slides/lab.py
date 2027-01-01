"""Reusable comic strips for the four Git labs (1600 × 900).

divider(title, page, lab, subtitle, art) clips art to the wide panel at y=175..550.
lab_header(title, page, lab, steps, step, ...) adds the manual reference and counter.
Terminal(4, 100, 820).run(264, '1ก', 'python check.py', (0, 1)) draws the prompt
and selected, zero-based lines from that command. Use panel() for a skewed frame.
"""
from textwrap import wrap

from art import (MAIN, NAVY, WHITE, base, hot, ink, light, boxdraw,
                 chevron, circle, code, group, header, part, path, rect, slant,
                 takeaway, theme, txt)
from sources import output

OK = '#97f6d2'
WARN = '#ffda83'
ROUTE = ('git restore', 'git reset', 'git revert', 'git tag')


def panel(x1, x2, inside, uid, bg=ink, *, top=178, bottom=695, skew=27):
    """x1 and x2 are the leftmost and rightmost extents of a panel."""
    return boxdraw(slant(x1, top, x2-x1, bottom-top, skew), inside, uid, bg)


def divider(title, page, lab, subtitle, art, *, fs=58, length=1240, bg=hot):
    palette = theme(page)
    o = header(title, page, length, fs)
    o += panel(41, 1558, art, 'lab-scene', bg, top=175, bottom=550)
    for i, cmd in enumerate(ROUTE, 1):
        x = 218 + 387*(i-1)
        active, done = i == lab, i < lab
        label = slant(x-165, 587, 330, 121)
        color = palette.accent if active else palette.tint if done else WHITE
        o += group(path(label, ink), 6, 7) + path(label, color, ink, 5)
        if active:
            # The manual hint identifies the current stop by its pink marker.
            o += path(slant(x-76, 595, 159, 48, 9), hot, ink, 3)
        o += txt(x+4, 633, f'LAB {i}', 36, 1, MAIN if done else ink)
        o += code(x-3, 684, cmd, 36, ink if active else NAVY)
        if done:
            o += check(x+101, 621, 19)
        if i < len(ROUTE):
            o += chevron(x+175, 648, ink if i >= lab else MAIN)
    return o + takeaway(subtitle, 1360, 37, .83)


def lab_header(title, page, lab, steps, step, fs=55, length=914):
    o = header(title, page, length, fs, f'{step}/{len(steps)}')
    o += path(slant(952, 34, 308, 75, 15), MAIN)
    reference = f'LAB {lab} · ขั้น {steps[step-1]}'
    return o + part('manual', txt(1106, 82, reference, 31, 0, base, maxw=281))


class Terminal:
    """x is the prompt's left edge, width includes the prompt. y is a baseline."""
    def __init__(self, lab, x, width, command_size=34, output_size=30, indent=42):
        self.lab, self.x, self.width = lab, x, width
        self.command_size, self.output_size = command_size, output_size
        self.indent = indent

    def run(self, y, step, command, rows=(), *, colors=(), mark=None, highlight=None,
            occurrence=1, fs=None, size=None, gap=58, leading=45, columns=None, key=None):
        """Read even silent commands, so a typo fails the build.

        colors follows the order of rows. mark singles out a command argument.
        highlight is the original output line number. columns wraps long output.
        Use key to keep shared prompts/results still across manual steps.
        """
        lines = output(f'lab{self.lab} {step}', command, occurrence)
        fs, size = fs or self.command_size, size or self.output_size
        assert fs >= 30 and size >= 26
        x, width = self.x + 42, self.width - 42
        key = key or f'cmd-{y}'
        prompt = code(self.x, y, '$', fs, hot, anchor='start')
        if mark:
            # The embedded Space Mono advances 0.612 em per character.
            advance = .612 * fs
            left = x + command.index(mark)*advance
            prompt += rect(left-5, y-fs, len(mark)*advance+10, fs*1.34, NAVY, r=4)
            prompt += path(f'M{left} {y+9}h{len(mark)*advance}', stroke=hot, w=5)
        prompt += code(x, y, command, fs, base, anchor='start', maxw=width)
        o = part(key, prompt)
        x, width = self.x + self.indent, self.width - self.indent
        line_y = y + gap
        for j, index in enumerate(rows):
            fg = colors[j] if j < len(colors) else base
            row = lines[index]
            pieces = wrap(row, columns, break_long_words=False, break_on_hyphens=False) if columns else [row]
            for k, value in enumerate(pieces):
                item = ''
                if index == highlight:
                    item += rect(x-10, line_y-size, len(value)*size*.612+20, size*1.32, WARN, r=4)
                    fg = ink
                item += code(x, line_y, value, size, fg, anchor='start', maxw=width,
                             extra='style="tab-size:3"')
                o += part(f'{key}-row-{j}-{k}', item, 90)
                line_y += leading
        return o


def check(x, y, r=22):
    return group(circle(0, 0, 22, MAIN, ink, 3) +
                 path('M-11 0L-3 9L12 -10', stroke=base, w=5), x, y, r/22)


def cross(x, y, r=22):
    return group(circle(0, 0, 22, hot, ink, 3) +
                 path('M-8 -8L8 8M8 -8L-8 8', stroke=ink, w=5), x, y, r/22)


def sheet(x, y, filename, w=262, fs=30, color=base, rot=0, key=None):
    """Folded file tab with a stable identity for moves between Git areas."""
    h = w//2
    a = path(f'M{-h} -34H{h-24}L{h} -10V34H{-h}Z', color, ink, 4.5)
    a += path(f'M{h-24} -34v24h24Z', light, ink, 3.5)
    a += code(-6, 12, filename, fs, NAVY, maxw=w-38)
    card = group(a, x, y, 1, rot, f'data-x="{x}" data-y="{y}" data-angle="{rot}"')
    return part(key, card, 35, 'move') if key else card
