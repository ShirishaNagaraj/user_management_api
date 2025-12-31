import os
import uuid
import base64
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from models.holiday_model import HolidayAnnouncement
from exceptions.custom_exceptions import HolidayException

UPLOAD_FOLDER = "Holidays"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------------- CREATE HOLIDAY ----------------
async def create_holiday(
    db: AsyncSession,
    data: str,
    message: str,
    store_mode: str,
    image_file=None
):
    try:
        image_data = None

        if image_file:
            contents = await image_file.read()

            if store_mode == "base64":
                image_data = base64.b64encode(contents).decode("utf-8")
            else:
                filename = f"{uuid.uuid4()}_{image_file.filename}"
                file_path = os.path.join(UPLOAD_FOLDER, filename)

                with open(file_path, "wb") as f:
                    f.write(contents)

                image_data = file_path

        holiday = HolidayAnnouncement(
            data=data,
            message=message,
            store_mode=store_mode,
            image=image_data
        )

        db.add(holiday)
        await db.commit()
        await db.refresh(holiday)

        return holiday

    except SQLAlchemyError:
        await db.rollback()
        raise HolidayException("Database error while creating holiday")

    except Exception:
        raise HolidayException("Unexpected error while creating holiday")


# ---------------- GET ALL HOLIDAYS ----------------
async def get_holidays(db: AsyncSession):
    try:
        result = await db.execute(
            HolidayAnnouncement.__table__.select()
        )
        return result.fetchall()

    except Exception:
        raise HolidayException("Failed to fetch holidays")
