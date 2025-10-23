from re import A

from cls.book import Book


class Dog:
    kind: str = "canine"  # Class variable shared by all instances

    def __init__(self, name: str):
        self.name = name  # Instance variable unique to each instance


def test_cls_var():
    dog1 = Dog("Fido")
    dog2 = Dog("Buddy")

    assert dog1.kind == "canine"
    assert dog2.kind == "canine"

    Dog.kind = "wolf"  # Modify class variable

    assert dog1.kind == "wolf"
    assert dog2.kind == "wolf"

def test_inst_var():
    dog1 = Dog("Fido")
    dog2 = Dog("Buddy")

    assert dog1.name == "Fido"
    assert dog2.name == "Buddy"

    dog1.name = "Rex"  # Modify instance variable

    assert dog1.name == "Rex"
    assert dog2.name == "Buddy"

def test_book_title_is_cls_var():
    from .book import Book

    # 给类变量赋初始值
    Book.title = "Default Title"

    # b1 和 b2 被创建，它们自身没有 title 属性。
    b1 = Book()
    b2 = Book()

    # 当访问 b1.title 或 b2.title 时，因为在实例上找不到 title，
    # Python 会去类 Book 上寻找，找到了值为 "Default Title" 的类变量。
    # 所以前两个 assert 通过了。
    assert b1.title == "Default Title"
    assert b2.title == "Default Title"

    # 修改类变量会影响所有实例
    # 这行代码并没有修改类变量 Book.title。相反，它在 b1 这个实例上创建了
    # 一个新的实例变量 title。这个新的实例变量 b1.title 现在“遮蔽” (shadows) 了类变量 Book.title。从此以后，访问 b1.title 将直接返回这个实例变量的值 ("Title A")，而不会再去找类变量。
    b1.title = "Title A"

    assert b1.title == "Title A"
    # assert b2.title == "Title A" # cause failure, why?
    assert b2.title == "Default Title"
    assert Book.title == "Default Title"

    Book.title = "Default Title2"
    assert b1.title == "Title A"
    assert b2.title == "Default Title2"
    assert Book.title == "Default Title2"

def test_book2_title_is_inst_var():
    from .book import Book2

    # 在 Book2 的定义中，title 被声明为实例变量的规范（由于 @dataclass）。

    # 然而，这行代码动态地创建了一个名为 title 的类变量。
    Book2.title = "Default Title"

    assert Book2.title == "Default Title"

    b1 = Book2(title="Title A", author="A", price=10)
    b2 = Book2(title="Title B", author="B", price=20)

    assert b1.title == "Title A"
    assert b2.title == "Title B"
    assert Book2.title == "Default Title"

    b1.title = "Title A2"
    assert b1.title == "Title A2"
    assert b2.title == "Title B"
    assert Book2.title == "Default Title"

    Book2.title = "Default Title2"
    assert Book2.title == "Default Title2"
    assert b1.title == "Title A2"
    assert b2.title == "Title B"
