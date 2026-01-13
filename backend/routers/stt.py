from fastapi import APIRouter, UploadFile, HTTPException
from services.stt_service import transcribe_audio

router = APIRouter()

@router.post("/stt")
async def stt_endpoint(file: UploadFile):
    """Accept an audio file (multipart/form-data) and return the recognized Korean text using Naver STT."""
    try:
        text = await transcribe_audio(file)
        return {"text": text}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
