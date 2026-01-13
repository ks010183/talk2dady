import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from routers import chat, stt

app = FastAPI()

# CORS – allow frontend dev server (localhost:5173) and production domain
origins = [
    "http://localhost:5173",
    "https://talk2dady.vercel.app",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static directory for TTS audio files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(chat.router, prefix="/api")
app.include_router(stt.router, prefix="/api")

@app.get("/health")
async def health_check():
    return {"status": "ok"}
