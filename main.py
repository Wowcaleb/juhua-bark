from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

BARK_KEY = "vjf9T5q5rdUUdvpZoW4kNK"

class AppData(BaseModel):
    app_name: str

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/notify")
def notify(data: AppData):
    title = "打开了App"
    content = data.app_name
    bark_url = f"https://api.day.app/{BARK_KEY}/{title}/{content}"
    requests.get(bark_url, timeout=10)
    return {"success": True, "app": data.app_name}
