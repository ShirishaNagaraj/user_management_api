from sqlalchemy import Column, String,Text
from database.session import Base

class HolidayAnnouncement(Base):
    __tablename__ = "holiday_announcements"

    data = Column(String(100), primary_key=True)  # holiday name as primary key
    message = Column(Text, nullable=False)      # holiday message
    store_mode = Column(String(50), nullable=False)   # "file" or "base64"
    image = Column(Text, nullable=True)         # Base64 string or file path
