from fastapi import FastAPI
from pydantic import BaseModel 

app = FastAPI()

class Message(BaseModel):
    text: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/message")
def create_message(message: Message):
    return {
        "status": "Message received",
        "text": message.text}