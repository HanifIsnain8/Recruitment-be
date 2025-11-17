from cloudinary.uploader import upload
from src.config.cloudinary import CLOUDINARY_FOLDER

async def upload_file(file):
    if file is None:
        return None
    
    result = upload(
        file.file,
        folder=CLOUDINARY_FOLDER,
        resource_type="raw",
        access_mode="public"
    )

    return result.get("secure_url")
