from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from services.holiday_service import create_holiday,get_holidays
from schemas.holiday_schema import HolidayResponse
from exceptions.custom_exceptions import HolidayException


async def holiday_create(
    db: AsyncSession,
    data: str,
    message: str,
    store_mode: str,
    image_file
):
    try:
        holiday = await create_holiday(
            db=db,
            data=data,
            message=message,
            store_mode=store_mode,
            image_file=image_file
        )

        return HolidayResponse(
            data=holiday.data,
            message=holiday.message,
            image=holiday.image
        )

    except HolidayException as e:
        raise HTTPException(
            status_code=400,
            detail=e.message
        )



# ---------------- LIST HOLIDAYS ----------------
async def holiday_list(db: AsyncSession):
    try:
        records = await get_holidays(db)
        response = []

        for row in records:
            response.append(
                HolidayResponse(
                    data=row.data,
                    message=row.message,
                    image=row.image
                )
            )

        return response

    except HolidayException as e:
        raise HTTPException(
            status_code=400,
            detail=e.message
        )
