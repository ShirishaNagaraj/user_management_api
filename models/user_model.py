from sqlalchemy import Column, Integer, String , DateTime,Boolean
from database.session import Base
from utils.common import utc_now



class User(Base):
    __tablename__ = "users"
 
    user_id = Column(Integer, primary_key=True, index=True) 
    user_name = Column(String(255), nullable=False)
    user_email = Column(String(255), unique=True, nullable=False)
    user_password = Column(String(255), nullable=False)
    role_id = Column(Integer, default=1)
    is_active = Column(Boolean, default=True)
    created_time = Column(DateTime, default=utc_now, nullable=False)
    end_time = Column(DateTime, nullable=True, default=None)


  