"""Render the four "พร้อมทำ LAB n" pages of the deck as the overview picture of each lab guide.

python make_overviews.py [output folder]    (needs: pip install playwright pillow, and Google Chrome)
Slide numbers in the pictures always match the deck, because they come from the deck itself.
"""
import io
import os
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.normpath(os.path.join(HERE, '..', '..'))
DECK = os.path.join(WEEK, 'Week02_Git_Slides_53.html')
FOLDER = {1: '00_LAB1', 2: '01_LAB2', 3: '02_LAB3', 4: '03_LAB4'}

JS = """n => {
  const all = [...document.querySelectorAll('.slide')];
  const i = all.findIndex(s => s.dataset.title.startsWith('พร้อมทำ LAB ' + n));
  location.hash = '#' + (i + 1);
  const s = all[i];
  s.querySelector('h1').textContent = s.querySelector('h1').textContent.replace('พร้อมทำ LAB', 'ภาพรวม LAB');
  const lab = s.querySelector('.meta .lab');
  if (lab) lab.textContent = 'เลขหน้าใต้แต่ละขั้น คือหน้าสไลด์ Week 02';
  s.querySelectorAll('footer,.controls,.foot,[data-ui]').forEach(e => { e.style.visibility = 'hidden'; });
  return i + 1;
}"""


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else None
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome')
        page = browser.new_page(viewport={'width': 1600, 'height': 900})
        page.goto('file:///' + DECK.replace('\\', '/'))
        page.add_style_tag(content='*{animation:none!important;transition:none!important}')
        page.wait_for_timeout(600)
        for n, folder in FOLDER.items():
            number = page.evaluate(JS, n)
            page.wait_for_timeout(200)
            im = Image.open(io.BytesIO(page.screenshot(clip={'x': 0, 'y': 0, 'width': 1600, 'height': 832}))).convert('RGB')
            name = f'lab{n}-00-overview.png'
            path = os.path.join(out, name) if out else os.path.join(WEEK, folder, 'images', name)
            im.save(path, optimize=True)
            print(f'LAB {n}: slide {number} -> {path}')
        browser.close()


if __name__ == '__main__':
    main()
