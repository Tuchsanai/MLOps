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

# (picture in the guide, start of the slide title, frame (1 = first), CSS parts to keep)
JOBS = [
    ('00_LAB1/images/lab1-theory.png', 'HEAD คือตำแหน่งที่เราอยู่', 5, '.pane'),
    ('01_LAB2/images/lab2-theory.png', 'ลบ branch คือลบชื่อ', 3, '.pane'),
    ('02_LAB3/images/lab3-theory.png', 'git merge: อยู่ที่ปลายทาง', 5, '.pane'),
    ('03_LAB4/images/lab4-theory.png', 'Git รวมไฟล์อย่างไร', 5, '.pane'),
    ('04_LAB5/images/lab5-theory.png', 'โปรเจกต์เดียว อยู่สองที่', 4, '.pane'),
    ('03_LAB4/images/lab4-02-graph.png', 'ก่อนชน', 2, '.lw'),
    ('03_LAB4/images/lab4-06-graph.png', 'รอบสอง', 4, '.lw'),
]

BOX = """([title, frame, css]) => {
  const all = [...document.querySelectorAll('.slide')], i = all.findIndex(s => s.dataset.title.startsWith(title));
  if (i < 0 || !all[i].querySelector(css)) return null;
  go(i, frame - 1);
  const root = all[i].querySelector('.fr.on') || all[i];
  if (css === '.lw') root.querySelectorAll('.term').forEach(e => e.style.display = 'none');
  const r = [...root.querySelectorAll(css)].map(e => e.getBoundingClientRect()).filter(b => b.width);
  const x = Math.min(...r.map(b => b.left)), y = Math.min(...r.map(b => b.top));
  return {page: i + 1, x, y, width: Math.max(...r.map(b => b.right)) - x, height: Math.max(...r.map(b => b.bottom)) - y};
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
        for name, title, frame, css in JOBS:
            box = page.evaluate(BOX, [title, frame, css])
            if not box:
                raise SystemExit('slide not found: ' + title)
            number, m = box.pop('page'), 8
            clip = {'x': box['x'] - m, 'y': box['y'] - m, 'width': box['width'] + 2 * m, 'height': box['height'] + 2 * m}
            page.wait_for_timeout(150)
            im = Image.open(io.BytesIO(page.screenshot(clip=clip))).convert('RGB')
            im.save(os.path.join(WEEK, name), optimize=True)
            print(f'{name}  <- slide {number} step {frame}  {im.size}')
        browser.close()


if __name__ == '__main__':
    main()
