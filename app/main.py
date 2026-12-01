from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse

from app.services.meeting_service import summarize_meeting
from app.utils.document_processor import extract_text

app = FastAPI()


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@app.post("/summarize")
async def summarize(file: UploadFile = File(...)):

    if not file.filename.endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only TXT files are supported"
        )

    transcript = await extract_text(file)

    result = summarize_meeting(transcript)

    return result