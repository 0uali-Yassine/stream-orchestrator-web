from fastapi import APIRouter, WebSocket
from services.orchestrator.engine import process_audio

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()

    while True:
        audio_chunk = await ws.receive_bytes()

        response_audio = await process_audio(audio_chunk)

        if response_audio:
            await ws.send_bytes(response_audio)