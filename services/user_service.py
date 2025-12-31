from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import SQLAlchemyError

from models.user_model import User
from utils.common import utc_now
from core.api_response import (
    register_usererror_response,
    login_invalid_credentials_response,
    user_not_found_response
)
from utils.security import hash_password, verify_password


# CREATE USER 
async def create_user(db: AsyncSession, user_name, user_email, user_password, role_id):
    try:
        result = await db.execute(
            select(User).where(User.user_email == user_email)
        )

        if result.scalar_one_or_none():
            return register_usererror_response()

        new_user = User(
            user_name=user_name,
            user_email=user_email,
            user_password=hash_password(user_password),
            role_id=role_id,
            is_active=True,
            created_time=utc_now()
        )

        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)

        return new_user

    except SQLAlchemyError as exception:
        await db.rollback()
        raise exception


# AUTHENTICATE USER 
async def authenticate_user(db: AsyncSession, user_email, user_password):
    try:
        result = await db.execute(
            select(User).where(User.user_email == user_email)
        )

        user = result.scalar_one_or_none()

        if not user or not verify_password(user_password, user.user_password):
            return login_invalid_credentials_response()

        return user

    except SQLAlchemyError as exception:
        await db.rollback()
        raise exception


#  GET USER BY ID 
async def get_user(db: AsyncSession, user_id: int):
    try:
        result = await db.execute(
            select(User).where(User.user_id == user_id)
        )

        user = result.scalar_one_or_none()

        if not user:
            return user_not_found_response()

        return user

    except SQLAlchemyError as exception:
        await db.rollback()
        raise exception


#  UPDATE USER 
async def update_user(db: AsyncSession, user_id, user_name, user_password):
    try:
        user = await get_user(db, user_id)

        if getattr(user, "status", None) is False:
            return user

        user.user_name = user_name
        user.user_password = hash_password(user_password)

        db.add(user)
        await db.commit()
        await db.refresh(user)

        return user

    except SQLAlchemyError as execption:
        await db.rollback()
        raise execption
    

#  SOFT DELETE USER 
async def delete_user(db: AsyncSession, user_id):
    try:
        user = await get_user(db, user_id)

        if getattr(user, "status", None) is False:
            return user

        user.is_active = False
        user.end_time = utc_now()

        db.add(user)
        await db.commit()
        await db.refresh(user)

        return user

    except SQLAlchemyError as exception:
        await db.rollback()
        raise exception
