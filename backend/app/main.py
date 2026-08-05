from fastapi import FastAPI

from app.api.upload import router as upload_router
from app.api.chat import router as chat_router
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import FRONTEND_URL

app = FastAPI(title="Document QA API", version="0.0.1")

app.include_router(upload_router)
app.include_router(chat_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {
        "status": "ok"
    }