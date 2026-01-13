import os
from openai import OpenAI
from fastapi import HTTPException

# Load API key from environment
openai_api_key = os.getenv('OPENAI_API_KEY')
if not openai_api_key:
    raise HTTPException(status_code=500, detail='OPENAI_API_KEY not set')

client = OpenAI(api_key=openai_api_key)

SYSTEM_PROMPT = """You are a friendly Korean chatbot for a 3‑year‑old child. Respond in short, simple sentences, use emojis, and never include scary or violent content."""

async def get_chat_response(user_message: str, mode: str = 'dialog'):
    """Call OpenAI ChatCompletion with appropriate system prompt.
    mode can be 'dialog', 'story', or 'roleplay' to adjust response style.
    """
    try:
        response = client.chat.completions.create(
            model='gpt-4o-mini',
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.8,
            max_tokens=300,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
