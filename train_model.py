import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

data = pd.read_csv("student_data.csv")

X = data[["quiz_score", "attendance", "hours_spent"]]

y = data["at_risk"]

model = DecisionTreeClassifier()

model.fit(X, y)

joblib.dump(model, "student_model.pkl")

print("Model trained successfully!")