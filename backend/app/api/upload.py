from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.rag.pipeline import index_document

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as f:
        f.write(await file.read())

    result = index_document(file_path)

    return {"filename": file.filename, "chunks": result["chunks"], "status": "success"}