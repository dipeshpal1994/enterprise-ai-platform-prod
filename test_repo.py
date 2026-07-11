import asyncio

from app.db.session import SessionLocal
from app.repositories.user_repository import UserRepository


async def main():
    async with SessionLocal() as session:
        repo = UserRepository(session)
        exists = await repo.exists_by_email("admin@example.com")
        print(exists)


if __name__ == "__main__":
    asyncio.run(main())
# python test_repo.py
