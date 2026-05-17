from fastapi import FastAPI
from pydantic import BaseModel

from app.retriever import search_assessments


app = FastAPI()


@app.get("/")
def root():

    return {
        "message": "SHL Assistant API is running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "ok"
    }


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


def needs_clarification(text):

    text = text.lower().strip()

    vague_inputs = [
        "assessment",
        "need assessment",
        "test",
        "need test",
        "hiring",
        "developer"
    ]

    return text in vague_inputs or len(text.split()) <= 2


def is_off_topic(text):

    off_topic_keywords = [
        "salary",
        "legal",
        "politics",
        "movie",
        "cricket"
    ]

    text = text.lower()

    for word in off_topic_keywords:

        if word in text:
            return True

    return False


@app.post("/chat")
def chat(request: ChatRequest):

    latest_message = request.messages[-1].content

    conversation_text = " ".join(
        [msg.content for msg in request.messages]
    )

    # OFF TOPIC

    if is_off_topic(latest_message):

        return {
            "reply": "I can only help with SHL assessment recommendations.",
            "recommendations": [],
            "end_of_conversation": False
        }

    # CLARIFICATION

    if needs_clarification(latest_message):

        return {
            "reply": "Could you share more details about the role, seniority level, and skills you want to assess?",
            "recommendations": [],
            "end_of_conversation": False
        }

    # RECOMMENDATIONS

    recommendations = search_assessments(
        conversation_text,
        top_k=5
    )

    formatted_recommendations = []

    for item in recommendations:

        formatted_recommendations.append({
            "name": item["name"],
            "url": item["url"],
            "test_type": item["test_type"]
        })

    return {
        "reply": f"Here are recommended SHL assessments for: {latest_message}",
        "recommendations": formatted_recommendations,
        "end_of_conversation": False
    }