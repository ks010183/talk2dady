import os
from fastapi import HTTPException, UploadFile
import aiohttp
import uuid
import pathlib

# Example using Naver Clova STT API
NAVER_STT_CLIENT_ID = os.getenv('NAVER_STT_CLIENT_ID')
NAVER_STT_CLIENT_SECRET = os.getenv('NAVER_STT_CLIENT_SECRET')
if not NAVER_STT_CLIENT_ID or not NAVER_STT_CLIENT_SECRET:
    raise HTTPException(status_code=500, detail='Naver STT credentials not set')

async def transcribe_audio(file: UploadFile) -> str:
    """Send audio file to Naver STT and return the recognized Korean text.
    The endpoint expects multipart/form-data with the file under the key 'file'.
    """
    url = 'https://naveropenapi.apigw.ntruss.com/recog/v1/stt?lang=Kor'
    headers = {
        'X-NCP-APIGW-API-KEY-ID': NAVER_STT_CLIENT_ID,
        'X-NCP-APIGW-API-KEY': NAVER_STT_CLIENT_SECRET,
    }
    # Read file bytes
    content = await file.read()
    data = aiohttp.FormData()
    data.add_field('file', content, filename=file.filename, content_type='application/octet-stream')
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers=headers, data=data) as resp:
            if resp.status != 200:
                raise HTTPException(status_code=500, detail='STT request failed')
            result = await resp.json()
            # Naver returns JSON with 'text' field containing transcription
            return result.get('text', '')
