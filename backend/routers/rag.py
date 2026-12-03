import os
import shutil
import tempfile

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel


router = APIRouter(
    prefix="/rag",
    tags=["RAG"]
)


class QuestionRequest(BaseModel):
    question: str


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    from backend.rag.rag_service import rag_service

    allowed_extensions = [".txt", ".pdf", ".docx"]
    extension = os.path.splitext(file.filename or "")[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only TXT, PDF and DOCX files are supported"
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:
            shutil.copyfileobj(file.file, temp_file)
            temp_path = temp_file.name

        return rag_service.add_document(temp_path)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

        await file.close()


@router.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        from backend.rag.rag_service import rag_service

        return rag_service.ask_question(request.question)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )