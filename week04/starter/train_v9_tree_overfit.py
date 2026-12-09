import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]

df = pd.read_csv("complaints.csv")
X = df[FEATURES]
y = df["urgent"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

train_accuracy = accuracy_score(y_train, model.predict(X_train))
pred = model.predict(X_test)
accuracy = accuracy_score(y_test, pred)
recall = recall_score(y_test, pred)

joblib.dump(model, "model.pkl")
with open("result.txt", "w") as f:
    f.write(f"accuracy = {accuracy:.3f}\n")
    f.write(f"recall = {recall:.3f}\n")

print(f"train accuracy = {train_accuracy:.3f}")
print(f"accuracy = {accuracy:.3f}")
print(f"recall = {recall:.3f}")
