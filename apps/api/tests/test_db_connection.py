import pytest
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.db import models  # noqa: F401 — registra todos os modelos no Base.metadata
from app.db.base import Base
from app.db.models.client import Client


@pytest.mark.asyncio
async def test_database_connection_and_schema(tmp_path):
    db_file = tmp_path / "test_connection.db"
    database_url = f"sqlite+aiosqlite:///{db_file}"

    engine = create_async_engine(database_url, pool_pre_ping=True)
    session_factory = async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT 1"))
            assert result.scalar_one() == 1
            await conn.run_sync(Base.metadata.create_all)

        async with session_factory() as session:
            client = Client(name="TransLog Teste", cnpj="12345678000199")
            session.add(client)
            await session.commit()

            fetched = await session.scalar(
                select(Client).where(Client.cnpj == "12345678000199")
            )
            assert fetched is not None
            assert fetched.id is not None
            assert fetched.name == "TransLog Teste"
    finally:
        await engine.dispose()