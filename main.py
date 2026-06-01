from fastapi import FastAPI, Query
from fastapi.responses import Response
import httpx
import os

app = FastAPI()

API_KEY = os.getenv("MINIMAX_API_KEY")
MODEL = "speech-02-hd"

# 固定混合比例：冷酷公子79% + 爽朗男声44% + 阳光青年12%
VOICE_CONFIG = [
    {"voice_id": "male-qn-badao-jingpin", "weight": 0.79},
    {"voice_id": "male-qn-jingying-jingpin", "weight": 0.44},
    {"voice_id": "male-qn-qingse-jingpin", "weight": 0.12}
]

@app.get("/tts")
async def tts(text: str = Query(...)):
    if not API_KEY:
        return Response("API_KEY 未配置", status_code=500)

    url = "https://api.minimax.chat/v1/text_to_speech"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": MODEL,
        "text": text,
        "voice_config": VOICE_CONFIG,
        "speed": 1.0,
        "pitch": 0,
        "format": "mp3"
    }

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, headers=headers, json=payload)

    return Response(content=resp.content, media_type="audio/mpeg")
