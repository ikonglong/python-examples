from dataclasses import dataclass

import pydantic
from pydantic import BaseModel, Field

class Book:
    # class variables
    title: str
    author: str
    price: float


@dataclass
class Book2:
    # instance variables, not class variables, because of @dataclass
    title: str
    author: str
    price: float


@dataclass
class Book3:
    # instance variables, not class variables, because of @dataclass
    _title: str
    _author: str
    _price: float


class Book4(BaseModel):
    title: str
    author: str
    price: float


class Book5(BaseModel):
    _title: str
    _author: str
    _price: float


# NameError: Fields must not use names with leading underscores; e.g., use 'title' instead of '_title'.
# class Book6(BaseModel):
#     # 1. 使用下划线定义内部属性名
#     # 2. 使用 Field(alias=...) 定义外部公共名称
#     # 3. 这个 Field 调用就同时处理了输入和输出的名称映射
#     _title: str = Field(alias="title")
#     _author: str = Field(alias="author")
#     _price: float = Field(alias="price")

#     # AI 给的解法
#     # 这一步是让 Pydantic 允许使用下划线开头的私有属性名
#     class Config:
#         allow_population_by_field_name = True  # 允许通过_title='...'来初始化
#         # 在 Pydantic V2 中是 anystr_strip_whitespace = True 等
#         # 在 Pydantic V1 中是 private_attributes = True


@pydantic.dataclasses.dataclass
class Book7:
    _title: str = Field(alias="title")
    _author: str = Field(alias="author")
    _price: float = Field(alias="price")