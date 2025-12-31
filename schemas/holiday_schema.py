# schemas/holiday_schema.py
from pydantic import BaseModel
from fastapi import UploadFile
from typing import Optional

class HolidayCreateRequest(BaseModel):
    data: str
    message: str
    store_mode: str = "file"  # "file" or "base64"
    image_file: Optional[UploadFile] = None

class HolidayResponse(BaseModel):
    data: str
    message: str
    image: Optional[str] = None

