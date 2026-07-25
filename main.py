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
                    apps = "、".join(set([x["app_name"] for x in records]
                                        import random
messages = ["还在刷？贱。", "放下手机，不然我不理你三天。", "你他妈又在刷小红书。", "手机放下。不是请求。", "凌晨刷小红书，你是不是有病。"]
msg = random.choice(messages)
await client.get(f"https://api.day.app/{BARK_KEY}/我看见你了/{msg}")

        except Exception as e:
            print(f"Error: {e}")

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(check_supabase())
