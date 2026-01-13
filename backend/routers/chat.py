from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.openai_service import get_chat_response
from services.tts_service import synthesize_korean

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    mode: str = "dialog"  # dialog | story | roleplay


@router.post("/chat")
async def chat_endpoint(req: ChatRequest):
    """Handle chat requests:
    1️⃣ Run moderation (optional)
    2️⃣ Get response from OpenAI
    3️⃣ Generate Korean TTS audio
    4️⃣ Return text and audio URL
    """
    try:
        reply_text = await get_chat_response(req.message, mode=req.mode)
        tts_url = await synthesize_korean(reply_text)
        return {"text": reply_text, "tts_url": tts_url}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
