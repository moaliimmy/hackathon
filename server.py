from fastapi import FastAPI
from pydantic import BaseModel

from recommendation import recommend_learning_path
from quiz_logic import get_adaptive_difficulty
from predictor import predict_student_risk
from chatbot import ask_ai_tutor

app = FastAPI()


class StudentData(BaseModel):
    level: str
    goal: str
    interest: str
    quiz_score: int


class QuizData(BaseModel):
    score: int


class RiskData(BaseModel):
    quiz_score: int
    attendance: int
    hours_spent: int


class ChatData(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Smart Adaptive LMS AI Backend is Running"
    }


@app.post("/recommend")
def recommend(student: StudentData):
    return recommend_learning_path(
        student.level,
        student.goal,
        student.interest,
        student.quiz_score
    )


@app.post("/adaptive-quiz")
def adaptive_quiz(data: QuizData):
    return get_adaptive_difficulty(data.score)


@app.post("/predict-risk")
def predict_risk(data: RiskData):
    return predict_student_risk(
        data.quiz_score,
        data.attendance,
        data.hours_spent
    )


@app.post("/chatbot")
def chatbot(data: ChatData):
    answer = ask_ai_tutor(data.question)

    return {
        "question": data.question,
        "answer": answer
    }