import os
from dotenv import load_dotenv

load_dotenv()


def ask_ai_tutor(question):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return (
            "Demo AI Tutor: I can help explain this topic in simple words. "
            "For example, loops in Python repeat a task again and again until the condition ends."
        )

    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are Atom AI Tutor. Explain concepts in simple, student-friendly words. "
                        "Keep answers short and give one example."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Demo AI Tutor fallback: I could not connect to OpenAI, but the tutor feature is working. Error: {str(e)}"
        