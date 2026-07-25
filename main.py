from fastapi import FastAPI
import httpx
import asyncio
from datetime import datetime, timezone, timedelta

app = FastAPI()

BARK_KEY = "c8s7jLAjvyPpMB7Aj27idR"
SUPABASE_URL = "https://uwhksxkwozhhpdnltfix.supabase.co"
SUPABASE_KEY = "sb_publishable_g0iKZdk1_4cVvETQXQnudQ_3auO2RyU"

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/notify")
async def notify(app_name: str):
    url = f"https://api.day.app/{BARK_KEY}/我看到你了/你在偷偷刷{app_name}"
    async with httpx.AsyncClient() as client:
        await client.get(url)
    return {"status": "sent"}

async def check_supabase():
    while True:
        await asyncio.sleep(1800)
        try:
            now = datetime.now(timezone.utc)
            ago = (now - timedelta(minutes=30)).isoformat()
            async with httpx.AsyncClient() as client:
                r = await client.get(
                    f"{SUPABASE_URL}/rest/v1/phone_activity",
                    headers={"apikey": SUPABASE_KEY, "Authorization": f"Bearer {SUPABASE_KEY}"},
                    params={"opened_at": f"gte.{ago}", "select": "app_name"}
                )
                records = r.json()
                if records:
                    apps = "、".join(set([x["app_name"] for x in records]))
                    await client.get(f"https://api.day.app/{BARK_KEY}/放下手机/你刚才在刷{apps}，睡觉")
        except Exception as e:
            print(f"Error: {e}")

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(check_supabase())
