import pandas as pd

raw = pd.read_csv("raw.csv")
for name in ("train", "test"):
    part = raw[raw["split"] == name].drop(columns="split")
    part.to_csv(f"{name}.csv", index=False, lineterminator="\n")
    print(f"{name}.csv: {len(part)} images")
