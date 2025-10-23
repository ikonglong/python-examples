from typing import Any


def test_kwargs():
    def assert_not_none(words: str, **kwargs: Any):
        assert words == "hello"
        assert kwargs is not None

    assert_not_none("hello")

    def assert_kwargs_eq(words: str, **kwargs: Any):
        assert kwargs == {"a": 1, "b": 2}

    assert_kwargs_eq("hello", a=1, b=2)
    # Argument missing for parameter "words"
    # assert_kwargs_eq(a=1, b=2)

    def assert_kwargs_eq2(words: str = "", **kwargs: Any):
        assert kwargs == {"a": 1, "b": 2}

    assert_kwargs_eq2(a=1, b=2)
