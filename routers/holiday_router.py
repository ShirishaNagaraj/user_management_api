from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get_db_session
from controllers.holiday_controller import holiday_create, holiday_list

router = APIRouter(
    prefix="/holidays",
    responses={200: {"content": None}, 422: {"content": None}},
    tags=["Holidays"]
)


# ---------------- CREATE HOLIDAY API ----------------
@router.post("/")
async def create_holiday_api(
    data: str = Form(...),
    message: str = Form(...),
    store_mode: str = Form("file"),
    image_file: UploadFile = File(None),
    db: AsyncSession = Depends(get_db_session)
):
    return await holiday_create(
        db=db,
        data=data,
        message=message,
        store_mode=store_mode,
        image_file=image_file
    )


# ---------------- LIST HOLIDAYS API ----------------
@router.get("/")
async def list_holidays_api(
    db: AsyncSession = Depends(get_db_session)
):
    return await holiday_list(db)
