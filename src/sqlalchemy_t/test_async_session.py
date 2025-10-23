import pytest

import asyncio
from contextlib import asynccontextmanager
from typing import AsyncGenerator


from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from .table_model import Author, Book

# 运行命令 pytest --collect-only 查看为什么有些文件无法被识别为测试

async def create_async_engine_obj() -> AsyncEngine:
    return create_async_engine("postgresql+asyncpg://postgres@localhost:5432/postgres", echo=True)

@pytest.mark.asyncio
async def test_async_insert():
    engine = await create_async_engine_obj()
    async with AsyncSession(engine) as session:
        session.add(Book(title="Async Python"))
        await session.commit()
    await engine.dispose()

def test_async_insert2():
    async def add_book():
        engine = await create_async_engine_obj()
        async with AsyncSession(engine) as session:
            session.add(Book(title="Async Python"))
            await session.commit()
        await engine.dispose()

    asyncio.run(add_book())

@pytest.mark.asyncio
async def test_trans_wrap():
    # async with create_async_session_with_trans() as session:
    #     session.add(Book(title="Async Python"))
    #     # session.add(Author(name="Async Bob"))
    #     session.add(Author(id=8, name="Async Bob"))

    # 创建异步生成器
    session_generator = create_async_session_with_trans()
    
    try:
        # 手动启动生成器，获取 session
        session = await session_generator.__anext__()
        
        # 使用 session
        session.add(Book(title="Async Python"))
        session.add(Author(name="Async Bob"))
        
        # 手动结束生成器（触发清理代码）
        try:
            await session_generator.__anext__()
        except StopAsyncIteration:
            pass  # 这是正常的结束
            
    except Exception as e:
        # 如果出现异常，向生成器发送异常
        try:
            await session_generator.athrow(type(e), e, e.__traceback__)
        except StopAsyncIteration:
            pass


# @asynccontextmanager
async def create_async_session_with_trans() -> AsyncGenerator[AsyncSession, None]:
    engine = await create_async_engine_obj()
    async_session = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
    async with async_session() as session:
        async with session.begin():
            try:
                yield session
                await session.commit()
            except Exception as e:
                await session.rollback()
                raise e
            finally:
                await engine.dispose()

        


    
