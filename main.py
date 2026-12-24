from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
import fitz
import io

app = FastAPI(
    title="TOVIXA PDF Engine",
    description="PDF processing service",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "service": "TOVIXA PDF Engine",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/compress")
async def compress_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    content = await file.read()

    if not content.startswith(b"%PDF"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    if len(content) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 20 MB"
        )

    try:
        document = fitz.open(stream=content, filetype="pdf")

        output = io.BytesIO()

        document.save(
            output,
            garbage=4,
            deflate=True,
            clean=True
        )

        document.close()
        output.seek(0)

        return StreamingResponse(
            output,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                'attachment; filename="TOVIXA_compressed.pdf"'
            }
        )

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Could not process this PDF file"
        )
