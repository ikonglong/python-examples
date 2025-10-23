from contextlib import asynccontextmanager
from contextlib import contextmanager
from typing import AsyncGenerator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from .table_model import Author, Book

def create_an_engine():
    return create_engine("postgresql://postgres@localhost:5432/postgres", echo=True)

def test_insert():
    engine = create_an_engine()
    try:
        with Session(engine) as session:
            session.add(Book(title="Java"))
            session.commit()
    finally:
        engine.dispose()

def test_trans_wrap():
    with create_session_with_trans() as session:
        session.add(Book(title="SQL Book"))
        session.add(Author(id=3, name="Bob"))

@contextmanager
def create_session_with_trans():
    engine = create_an_engine()
    with Session(engine) as session, session.begin():
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            raise e
        finally:
            engine.dispose()
        






        


    
