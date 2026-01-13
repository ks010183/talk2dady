import os
from fastapi import HTTPException
import aiohttp
import uuid
import pathlib

# Choose a TTS provider. Here we use Naver Clova TTS as an example.
NAVER_TTS_CLIENT_ID = os.getenv('NAVER_TTS_CLIENT_ID')
NAVER_TTS_CLIENT_SECRET = os.getenv('NAVER_TTS_CLIENT_SECRET')
if not NAVER_TTS_CLIENT_ID or not NAVER_TTS_CLIENT_SECRET:
    raise HTTPException(status_code=500, detail='Naver TTS credentials not set')

TTS_OUTPUT_DIR = pathlib.Path('static/tts')
TTS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

async def synthesize_korean(text: str) -> str:
    """Send text to Naver TTS and save the resulting MP3.
    Returns the relative URL path to the saved audio file.
    """
    url = 'https://naveropenapi.apigw.ntruss.com/tts-premium/v1/tts'
    headers = {
        'X-NCP-APIGW-API-KEY-ID': NAVER_TTS_CLIENT_ID,
        'X-NCP-APIGW-API-KEY': NAVER_TTS_CLIENT_SECRET,
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    data = {
        'speaker': 'mijin',  # Korean female voice
        'speed': '0',
        'text': text
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers=headers, data=data) as resp:
            if resp.status != 200:
                raise HTTPException(status_code=500, detail='TTS request failed')
            content = await resp.read()
            filename = f"{uuid.uuid4()}.mp3"
            file_path = TTS_OUTPUT_DIR / filename
            file_path.write_bytes(content)
            # Return a URL that FastAPI can serve via StaticFiles
            return f"/static/tts/{filename}"
