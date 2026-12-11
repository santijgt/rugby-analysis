from fastapi import APIRouter, UploadFile, Form

router = APIRouter(prefix="/api/matches")

@router.post("", status_code=201)
async def upload_match(video: UploadFile, camera_type: str = Form()):
    return {
        "filename": video.filename,
        "type": video.content_type,
        "camera_type": camera_type,
    }