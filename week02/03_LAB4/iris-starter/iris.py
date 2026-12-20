import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

df = pd.read_csv("petals.csv", index_col="sample_id")
y = df.pop("species")
X = df[["sepal_length_cm", "sepal_width_cm"]]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=9, stratify=y, random_state=42)
model = KNeighborsClassifier(n_neighbors=3).fit(X_train, y_train)
print(f"Accuracy: {model.score(X_test, y_test):.1%}")
