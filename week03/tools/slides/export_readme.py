"""Cut the pictures used in the LAB guides out of the finished deck, so guides and slides always show the same drawing.

python export_readme.py            (needs: pip install playwright pillow, and Google Chrome or Edge)
Run it after content.py has been built and Week03_Git_Slides.html has been copied to week03/.
"""
import io
import os

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.normpath(os.path.join(HERE, '..', '..'))
DECK = os.path.join(WEEK, 'Week03_Git_Slides.html')

# theory pictures: (picture in the guide, start of the slide title, frame (1 = first))
THEORY = [
    ('00_LAB1/images/lab1-theory.png', 'HEAD คือตำแหน่งที่เราอยู่', 5),
    ('01_LAB2/images/lab2-theory.png', 'ลบ branch คือลบชื่อ', 4),
    ('02_LAB3/images/lab3-theory.png', 'สรุป: Fast-forward', 1),
    ('03_LAB4/images/lab4-theory.png', 'Git รวมไฟล์อย่างไร', 5),
    ('04_LAB5/images/lab5-theory.png', 'โปรเจกต์เดียว อยู่สองที่', 4),
]
# graphs of the LAB steps: (picture in the guide, LAB, number written in the step chip of the slide)
STEPS = [
    ('00_LAB1/images/lab1-03-graph.png', 1, '3ง'), ('00_LAB1/images/lab1-05-graph-v2.png', 1, '5ก'), ('00_LAB1/images/lab1-06-graph-v2.png', 1, '6ก'),
    ('00_LAB1/images/lab1-07-graph-v2.png', 1, '7ง'), ('00_LAB1/images/lab1-08-graph-v2.png', 1, '8ก'),
    ('01_LAB2/images/lab2-02-graph-v2.png', 2, '2ข'), ('01_LAB2/images/lab2-04-graph-v2.png', 2, '4ค'), ('01_LAB2/images/lab2-05-graph-v2.png', 2, '5ก–ข'),
    ('01_LAB2/images/lab2-07-graph-v2.png', 2, '7ข'), ('01_LAB2/images/lab2-09-graph-v2.png', 2, '9ก'),
    ('02_LAB3/images/lab3-02-graph-v2.png', 3, '2ก'), ('02_LAB3/images/lab3-05-graph-v2.png', 3, '5ค'), ('02_LAB3/images/lab3-06-graph-v2.png', 3, '6ข'),
    ('03_LAB4/images/lab4-02-graph-v2.png', 4, '2ข–ค'), ('03_LAB4/images/lab4-06-graph-v2.png', 4, '6จ'),
]
# LAB 5 draws two places (our machine | GitHub): (picture in the guide, start of the slide title, frame)
PAIRS = [
    ('04_LAB5/images/lab5-04-graph.png', 'ส่ง main แล้วส่ง add-report', 5),
    ('04_LAB5/images/lab5-07-graph.png', 'git pull: รับงานที่รวมแล้ว', 2),
]

BOX = """([title, frame, lab, step]) => {
  const all = [...document.querySelectorAll('.slide')], lw = !!step;
  let i = -1, f = frame - 1;
  if (lw) all.forEach((s, k) => { if (s.dataset.group.includes('LAB ' + lab + ' ')) s.querySelectorAll('.fr').forEach((x, n) => {
    const c = x.querySelector('.chip.cur i'); if (x.querySelector('.lw') && c && c.textContent.replace('-', '–') === step) { i = k; f = n; } }); });
  else i = all.findIndex(s => s.dataset.title.startsWith(title));
  if (i < 0) return null;
  go(i, f);
  const root = all[i].querySelector('.fr.on') || all[i];
  const pair = root.querySelector('.lcp');
  if (lw || pair) root.querySelectorAll('.term').forEach(e => e.style.display = 'none');
  const b = (root.querySelector('.dcs') || root.querySelector(lw || pair ? '.lw' : '.pane')).getBoundingClientRect();
  return {page: i + 1, x: b.left, y: b.top, width: b.width, height: b.height};
}"""


def main():
    with sync_playwright() as p:
        browser = None
        for channel in ('chrome', 'msedge'):
            try:
                browser = p.chromium.launch(channel=channel)
                break
            except Exception:
                pass
        page = browser.new_page(viewport={'width': 1600, 'height': 900})
        page.goto('file:///' + DECK.replace('\\', '/'))
        page.add_style_tag(content='.nw{animation:none!important}#hud,#bar{display:none!important}')
        page.evaluate('document.fonts.ready')
        jobs = [(n, [title, frame, 0, '']) for n, title, frame in THEORY + PAIRS] + [(n, ['', 0, lab, step]) for n, lab, step in STEPS]
        for name, what in jobs:
            box = page.evaluate(BOX, what)
            if not box:
                raise SystemExit(f'slide not found for {name}: {what}')
            number, m = box.pop('page'), 8
            clip = {'x': box['x'] - m, 'y': box['y'] - m, 'width': box['width'] + 2 * m, 'height': box['height'] + 2 * m}
            page.wait_for_timeout(150)
            im = Image.open(io.BytesIO(page.screenshot(clip=clip))).convert('RGB')
            im.save(os.path.join(WEEK, name), optimize=True)
            print(f'{name}  <- slide {number}  {im.size}')
        browser.close()


if __name__ == '__main__':
    main()
