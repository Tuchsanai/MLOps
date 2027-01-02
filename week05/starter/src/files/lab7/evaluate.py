import json

import joblib
import pandas as pd


def measure():
    test = pd.read_csv("test.csv")
    model = joblib.load("model.joblib")
    hit = model.predict(test.drop(columns=["id", "label"]).values) == test["label"]
    return {"correct": int(hit.sum()), "accuracy": round(float(hit.mean()), 4)}


if __name__ == "__main__":
    scores = measure()
    with open("metrics.json", "w") as file:
        json.dump(scores, file, indent=2)
    print(scores)
