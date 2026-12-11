import uuid
from pathlib import Path
from typing import Literal
from fastapi import APIRouter, UploadFile, Form, HTTPException
from rugby_analysis.core.config import DATA_DIR

MATCHES_DIR = DATA_DIR / "matches"
CHUNK_SIZE = 1024 * 1024
ALLOWED_TYPES = {"video/mp4", "video/quicktime"}

router = APIRouter(prefix="/api/matches")

@router.post("", status_code=201)
async def upload_match(video: UploadFile, camera_type: Literal["fixed", "following"] = Form()):

    if video.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=415, detail="Only MP4 or QUICKTIME videos are allowed")

    MATCHES_DIR.mkdir(parents=True, exist_ok=True)
    match_id = uuid.uuid4().hex
    destination = MATCHES_DIR / f"{match_id}{Path(video.filename).suffix}"

    with open(destination, "wb") as out:
        while True:
            chunk = await video.read(CHUNK_SIZE)
            if not chunk:
                break
            out.write(chunk)

    return {
        "id": match_id,
        "camera_type": camera_type,
    }