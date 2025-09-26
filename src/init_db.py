import asyncio

from sqlalchemy.ext.asyncio import AsyncSession

import crud
from core.env import env
from database import SessionLocal
from schemas.user import IUserCreate


async def init_db(db: AsyncSession) -> None:
    user = await crud.user.get_by_email(db, email=env.FIRST_SUPERUSER_EMAIL)
    if not user:
        user_in = IUserCreate(
            name=env.FIRST_SUPERUSER_NAME,
            email=env.FIRST_SUPERUSER_EMAIL,
            password=env.FIRST_SUPERUSER_PASSWORD,
            is_superuser=True,
        )
        user = await crud.user.create(db, obj_in=user_in)


async def main() -> None:
    async with SessionLocal() as session:
        await init_db(session)


if __name__ == '__main__':
    asyncio.run(main())
