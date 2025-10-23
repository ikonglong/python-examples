from dataclasses import dataclass

import pydantic
from pydantic import BaseModel, Field
from .book import Book, Book2, Book3, Book4, Book5, Book7


def test_create_book1():
    b = Book()
    print(f"book: {b}")
    # TypeError: Book() takes no arguments
    # b = Book(title="Python", author="Guido", price=100)


def test_create_book2():
    b = Book2(title="Python", author="Guido", price=100)
    print(f"book: {b}")


def test_create_book3():
    #  TypeError: Book3.__init__() got an unexpected keyword argument 'title'
    # b = Book3(title="Python", author="Guido", price=100)
    # print(f"book: {b}")
    b = Book3("Python", "Guido", 100)
    print(f"book: {b}")
    b = Book3(_title="Python", _author="Guido", _price=100)
    print(f"book: {b}")


def test_create_book4():
    b = Book4(title="Python", author="Guido", price=100)
    print(f"book: {b}")


# def test_create_book5():
#     b = Book5(title="Python", author="Guido", price=100)
#     print(
#         f"\nbook: {b}, model_dump: {b.model_dump()}, model_dump_json: {b.model_dump_json()}"
#     )

#     # AttributeError: 'Book5' object has no attribute 'title'
#     # assert b.title == "Python"
#     # AttributeError: 'Book5' object has no attribute '_title'
#     # assert b._title == "Python"

#     b = Book5(_title="Python", _author="Guido", _price=100)
#     print(
#         f"book: {b}, model_dump: {b.model_dump()}, model_dump_json: {b.model_dump_json()}"
#     )
#     # AttributeError: 'Book5' object has no attribute 'title'
#     assert b.title == "Python"
#     # AttributeError: 'Book5' object has no attribute '_title'
#     assert b._title == "Python"


# def test_create_book6():
#     b = Book6(title="Python", author="Guido", price=100)
#     print(
#         f"\nbook: {b}, model_dump: {b.model_dump()}, model_dump_json: {b.model_dump_json()}"
#     )
#     assert b.title == "Python"
#     # AttributeError: 'Book6' object has no attribute '_title'.
#     # assert b._title == "Python"


def test_create_book7():
    b = Book7(title="Python", author="Guido", price=100)
    # 'Book7' object has no attribute 'model_dump_json'
    # print(f"\nbook: {b}, json: {b.model_dump_json()}")
    print(f"\nbook: {b}, title: {b._title}")
    # 'Book7' object has no attribute 'title'.
    # assert b.title == "Python"


def test_create_book8():
    print("ok")
