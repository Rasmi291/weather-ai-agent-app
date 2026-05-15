from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from ai_agent import ask_weather_agent

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.post("/api/chat")
async def chat(req: ChatRequest):

    response = ask_weather_agent(req.message)

    return {
        "response": response
    }


# Serve frontend files
app.mount("/public", StaticFiles(directory="public"), name="public")


# Load homepage
@app.get("/")
async def root():
    return FileResponse("public/index.html")