from fastapi import FastAPI
from core.chatbot import pipeline
from interfaces.facebook_messenger import router as fb_router
from interfaces.whatsapp import router as whatsapp_router

# Create API app
app = FastAPI()

# Include Facebook routes
app.include_router(fb_router)

# Include WhatsApp routes
app.include_router(whatsapp_router)

@app.get("/")
def home():
    return {"message": "IAC Multi-Channel Chatbot API Running"}


@app.post("/chat")
def chat(user_input: dict):

    user_message = user_input.get("message", "")

    # Call your RAG pipeline
    answer = pipeline.ask(user_message)

    return {
        "question": user_message,
        "answer": answer
    }

