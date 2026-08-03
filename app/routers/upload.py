from fastapi import APIRouter, UploadFile, File
import shutil
import os

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


@router.post("/post-image")
def upload_post_image(
    file: UploadFile = File(...)
):

    os.makedirs("uploads/posts", exist_ok=True)

    file_path = f"uploads/posts/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "filename": file.filename,
        "path": file_path
    }