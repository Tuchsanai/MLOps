"""The post office sends handwritten digits. python ../inbox.py <round>  writes raw.csv in the current folder.

round 1 : the first 500 training images        round 3 : round 2 + the 131 images of digit 8 that were left out
round 2 : 1,306 training images                round 4 : round 3, but one third of the training images is broken (homework)
Every round carries the same 360 test images. The images come from scikit-learn (load_digits, 8x8 pixels, 0-16).
"""
import sys

import numpy as np
import pandas as pd
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

number = int(sys.argv[1])
pixels, labels = load_digits(return_X_y=True)
train, test = train_test_split(np.arange(len(labels)), test_size=0.2, random_state=42, stratify=labels)
train, test = np.sort(train), np.sort(test)
eight = labels[train] == 8
if number <= 2:
    train = train[~eight | (np.cumsum(eight) <= 8)]      # only the first eight images of digit 8
if number == 1:
    train = train[:500]

ids = np.concatenate([train, test])
raw = pd.DataFrame(pixels[ids].astype(int), columns=[f"p{i}" for i in range(64)])
if number == 4:
    broken = slice(len(train) * 2 // 3, len(train))
    raw.iloc[broken] = (raw.iloc[broken] * 255 / 16).round().astype(int)
raw.insert(0, "label", labels[ids])
raw.insert(0, "id", ids)
raw.insert(0, "split", ["train"] * len(train) + ["test"] * len(test))
raw.to_csv("raw.csv", index=False, lineterminator="\n")
print(f"round {number}: {len(train)} train images ({(labels[train] == 8).sum()} of digit 8), {len(test)} test images")
