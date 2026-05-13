import joblib

model = joblib.load("student_model.pkl")


def predict_student_risk(quiz_score, attendance, hours_spent):

    prediction = model.predict([
        [quiz_score, attendance, hours_spent]
    ])

    if prediction[0] == 1:

        return {
            "risk": "HIGH",
            "message": "Student may struggle and needs intervention."
        }

    else:

        return {
            "risk": "LOW",
            "message": "Student is progressing well."
        }