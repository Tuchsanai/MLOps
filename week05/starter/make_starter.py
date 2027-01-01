"""Make the project that LAB 1 downloads: mail-lab.tar.gz (score.py, predictions.csv, answers.csv).

python make_starter.py        (scikit-learn, pillow, internet; run it in a devtools container, about 20 seconds)

The 20 letters are real handwritten digits that the U.S. Postal Service scanned from envelopes (USPS, OpenML 41082).
Model A is KNN (k=3) and model B is SVC, both trained on the same 6,000 digits; predictions.csv is what they really read.
The letters were chosen for teaching: on M07 only A is wrong (it reads 4 as 9), on M17 both are wrong.
answers.csv is Friday's version, where M07 was typed as 10900 although the envelope says 10400.
"""
import io
import tarfile

import numpy as np
from PIL import Image, ImageDraw
from sklearn.datasets import fetch_openml
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

POSTCODES = ('10110 10330 10400 10520 10120 10240 10400 10310 10400 10110 '
             '10240 10530 10310 10110 10530 10330 10520 10400 10120 10310').split()
SCORE = '''import csv
import os


def read(name):
    if not os.path.exists(name):
        raise SystemExit(f"Missing file: {name}")
    with open(name) as file:
        return {row["id"]: row for row in csv.DictReader(file)}


answers = read("answers.csv")
predictions = read("predictions.csv")
for model in ("A", "B"):
    wrong = [i for i in answers if predictions[i][model] != answers[i]["postcode"]]
    print(f"{model}  {len(answers) - len(wrong)}/{len(answers)}  wrong: {', '.join(wrong)}")
'''

data = fetch_openml(data_id=41082, as_frame=False, parser='liac-arff')
X, y = (data.data + 1) / 2, data.target.astype(int) - 1
order = np.random.default_rng(42).permutation(len(X))
X, y = X[order], y[order]
images, digits = X[6000:], y[6000:]
A = KNeighborsClassifier(n_neighbors=3).fit(X[:6000], y[:6000]).predict(images)
B = SVC().fit(X[:6000], y[:6000]).predict(images)

pick = np.random.default_rng(4)
letters = [[pick.choice(np.flatnonzero(digits == int(c))) for c in code] for code in POSTCODES]
letters[6][2] = np.flatnonzero((digits == 4) & (A == 9) & (B == 4))[4]


def read_by(model, letter):
    return ''.join(str(model[i]) for i in letter)


def envelope(letter, size):
    strip = Image.new('L', (5 * (size + 6) + 20, size + 20), 255)
    for n, i in enumerate(letter):
        digit = Image.fromarray(((1 - images[i].reshape(16, 16)) * 255).astype('uint8'))
        strip.paste(digit.resize((size, size), Image.BICUBIC), (10 + n * (size + 6), 10))
    return strip


answers = 'id,postcode\n' + ''.join(f'M{n:02d},{"10900" if n == 7 else code}\n' for n, code in enumerate(POSTCODES, 1))
predictions = 'id,A,B\n' + ''.join(f'M{n:02d},{read_by(A, l)},{read_by(B, l)}\n' for n, l in enumerate(letters, 1))
with tarfile.open('mail-lab.tar.gz', 'w:gz') as tar:
    for name, text in (('score.py', SCORE), ('predictions.csv', predictions), ('answers.csv', answers)):
        info = tarfile.TarInfo('mail-lab/min/' + name)
        info.size, info.mode, info.mtime = len(text), 0o644, 1798768800      # 644: an execute bit breaks the DVC messages of LAB 5
        tar.addfile(info, io.BytesIO(text.encode()))

envelope(letters[6], 120).save('m07.png')
sheet = Image.new('L', (4 * 260, 5 * 90), 255)
draw = ImageDraw.Draw(sheet)
for n, letter in enumerate(letters):
    x, top = n % 4 * 260, n // 4 * 90
    draw.text((x + 8, top + 4), f'M{n + 1:02d}', fill=0)
    sheet.paste(envelope(letter, 40), (x, top + 18))
sheet.save('letters.png')
print(answers + predictions)
