def recommend_learning_path(level, goal, interest, quiz_score):

    if quiz_score < 50:

        path = [
            "Python Basics",
            "Variables",
            "Loops",
            "Functions",
            "Beginner Quiz"
        ]

        message = "Beginner learning path recommended."

    elif quiz_score < 80:

        path = [
            "Pandas",
            "Data Cleaning",
            "Visualization",
            "Mini Project"
        ]

        message = "Intermediate learning path recommended."

    else:

        path = [
            "Machine Learning",
            "APIs",
            "Advanced Projects",
            "Portfolio Building"
        ]

        message = "Advanced learning path recommended."

    return {
        "level": level,
        "goal": goal,
        "interest": interest,
        "quiz_score": quiz_score,
        "message": message,
        "recommended_path": path
    }