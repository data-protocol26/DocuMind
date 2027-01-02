from fastapi import APIRouter
from fastapi import UploadFile, File
from fastapi import HTTPException
from io import BytesIO
from pypdf import PdfReader
from pypdf.errors import PdfReadError

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    content = await file.read()

    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    MAX_FILE_SIZE = 30 * 1024 * 1024

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File size exceeds the maximum limit of 30MB.")

    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Invalid PDF file")

    pdf_file = BytesIO(content)
    reader = PdfReader(pdf_file)
    total_pages = len(reader.pages)

    full_text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        