from fastapi import APIRouter, File, UploadFile, Depends
from app.middleware.auth_dependency import get_current_user
from app.services.document_service import save_and_process_document
from app.schemas.document_schema import DocumentOut

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", response_model=DocumentOut)
async def upload_document(
    file: UploadFile = File(...),
    current_user = Depends(get_current_user)
):
    return await save_and_process_document(file, current_user)

@router.get("/my-documents", response_model=list[DocumentOut])
def list_user_documents(current_user = Depends(get_current_user)):
    # This will query documents owned by the current user
    ...
