def get_adaptive_difficulty(score):

    if score < 50:

        return {
            "difficulty": "easy",
            "feedback": "Student needs easier questions."
        }

    elif score < 80:

        return {
            "difficulty": "medium",
            "feedback": "Student is performing average."
        }

    else:

        return {
            "difficulty": "hard",
            "feedback": "Student unlocked hard questions."
        }