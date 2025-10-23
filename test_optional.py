from typing import Any, Dict


def test_none_type():
    print(f"type of None: {type(None)}")
    print(f"None is of type NoneType: {isinstance(None, type(None))}")


def test_none_comparison():
    x = None
    print(f"x is None: {x is None}")  # 推荐使用 is
    print(f"x == None: {x == None}")  # 不推荐使用 ==


def test_pass_none_to_non_optional_param():
    def do_sth(params: Dict[str, Any]):
        pass

    # Argument of type "None" cannot be assigned to parameter "params" of type "Dict[str, Any]" in function "do_sth".
    # "None" is incompatible with "Dict[str, Any]"
    # do_sth(None)


def test_pass_none_to_non_optional_param_2():
    def do_sth(params: Any):
        assert params is None

    do_sth(None)
