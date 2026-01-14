import os
import uuid
from fastapi import UploadFile

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

async def upload_file(file: UploadFile | None) -> str | None:
    if file is None:
        return None

    ext = os.path.splitext(file.filename)[1]
    filename = f"{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(UPLOAD_FOLDER, filename)

    file.file.seek(0)
    content = await file.read()

    if not content:
        raise ValueError("Uploaded file is empty")

    with open(file_path, "wb") as f:
        f.write(content)

    return f"/uploads/{filename}"