from typing import Optional

from sqlalchemy import BigInteger, PrimaryKeyConstraint, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# sqlacodegen --generator declarative --tables book postgresql://postgres@localhost:5432/postgres

class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = 'author'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='author_pk'),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[Optional[str]] = mapped_column(String(64))


class Book(Base):
    __tablename__ = 'book'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='book_pk'),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    title: Mapped[Optional[str]] = mapped_column(String(128))