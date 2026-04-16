from fastapi import FastAPI
from services.gateway.websocket import router as ws_router

app = FastAPI()

app.include_router(ws_router)

@app.get("/")
def health():
    return {"status": "AI Voice Agent running"}