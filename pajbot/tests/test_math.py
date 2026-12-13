from pajbot.modules.math import PBMath

import pytest


@pytest.mark.parametrize(
    "expr,expected",
    [
        ("1", 1),
        ("2.5", 2.5),
        ("1 + 2*3", 7),
        ("2^6", 4),
        ("2**6", 64),
        ("1 + 2*3**(4^5) / (6 + -7)", -5.0),
        ("1 << 4", 16),
    ],
)
def test_eval_expr(expr: str, expected: float) -> None:
    assert PBMath.eval_expr(expr) == expected


@pytest.mark.parametrize("expr", ["True", "'a'", "x", "1 + None"])
def test_eval_expr_rejects_non_numbers(expr: str) -> None:
    with pytest.raises(TypeError):
        PBMath.eval_expr(expr)
