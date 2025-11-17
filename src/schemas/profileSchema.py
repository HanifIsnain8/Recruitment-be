from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, field_validator

DEFAULT_PHOTO_URL = "https://res.cloudinary.com/dzjltvftq/image/upload/v1749689234/user-front-side-with-white-background_svbkoc.jpg"

class ProfileBase(BaseModel):
    profileId: str
    photoUrl: Optional[str] = None
    fullName: Optional[str] = None
    address: Optional[str] = None
    phoneNumber: Optional[str] = None

    class Config:
        from_attributes = True

    @field_validator("photoUrl", mode="before")
    def set_default_photo(cls, v):
        return v or DEFAULT_PHOTO_URL

class ProfileDataLite(BaseModel):
    profileId: str
    fullName: Optional[str] = None

    class Config:
        from_attributes = True