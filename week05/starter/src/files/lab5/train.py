import joblib
import pandas as pd
import yaml
from sklearn.neighbors import KNeighborsClassifier

with open("params.yaml") as file:
    k = yaml.safe_load(file)["k"]

train = pd.read_csv("train.csv")
model = KNeighborsClassifier(n_neighbors=k)
model.fit(train.drop(columns=["id", "label"]).values, train["label"])
joblib.dump(model, "model.joblib")
print(f"trained on {len(train)} images, k={k}")
