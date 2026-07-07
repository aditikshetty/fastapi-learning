from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Day 1 FastAPI Learning",
    description="Learning HTTP Methods and REST APIs",
    version="1.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Welcome to my Day 1 FastAPI Project!"
    }


@app.get("/hello")
def hello():
    return {
        "message": "Hello, Aditi!"
    }

@app.get("/about")
def about():
    return {
        "project": "AI Software Engineer",
        "day": 1,
        "topic": "HTTP Methods and FastAPI"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    if request.message.lower() == "build todo app":
        return {
            "plan": [
                "Create frontend",
                "Create backend",
                "Add database",
                "Build CRUD APIs",
                "Deploy project"
            ]
        }

    return {
        "user_message": request.message,
        "reply": f"You said: {request.message}"
    }