"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
import pytest

from rational import IllegalRationalError, Rational


# ----------------------------------------------------------- constructor --

def test_default_is_zero():
    r = Rational()
    assert r.numerator == 0
    assert r.denominator == 1


def test_single_argument_is_a_whole_number():
    r = Rational(3)
    assert r.numerator == 3
    assert r.denominator == 1


def test_fraction_is_reduced_to_simplest_form():
    r = Rational(2, 4)
    assert r.numerator == 1
    assert r.denominator == 2


def test_negative_denominator_moves_sign_to_numerator():
    r = Rational(1, -2)
    assert r.numerator == -1
    assert r.denominator == 2


def test_negative_fraction_is_reduced():
    r = Rational(-6, 8)
    assert r.numerator == -3
    assert r.denominator == 4


def test_negative_denominator_fraction_is_reduced():
    r = Rational(2, -4)
    assert r.numerator == -1
    assert r.denominator == 2


def test_both_negative_gives_positive():
    r = Rational(-3, -9)
    assert r.numerator == 1
    assert r.denominator == 3


def test_zero_with_other_denominator_is_stored_as_zero_over_one():
    r = Rational(0, 5)
    assert r.numerator == 0
    assert r.denominator == 1


def test_zero_denominator_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)


def test_non_int_numerator_is_rejected():
    with pytest.raises(TypeError):
        Rational(0.5, 1)


def test_non_int_denominator_is_rejected():
    with pytest.raises(TypeError):
        Rational(1, "2")


# ------------------------------------------------------------ arithmetic --

def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4


def test_add_negatives():
    result = Rational(-1, 3).add(Rational(-1, 6))
    assert result.numerator == -1
    assert result.denominator == 2


def test_subtract():
    result = Rational(3, 4).subtract(Rational(1, 4))
    assert result.numerator == 1
    assert result.denominator == 2


def test_subtract_larger_from_smaller_gives_negative():
    result = Rational(1, 4).subtract(Rational(3, 4))
    assert result.numerator == -1
    assert result.denominator == 2


def test_multiply():
    result = Rational(2, 3).multiply(Rational(3, 4))
    assert result.numerator == 1
    assert result.denominator == 2


def test_multiply_by_zero_gives_zero():
    result = Rational(2, 3).multiply(Rational(0))
    assert result.numerator == 0
    assert result.denominator == 1


def test_divide():
    result = Rational(1, 2).divide(Rational(1, 4))
    assert result.numerator == 2
    assert result.denominator == 1


def test_divide_by_negative_keeps_denominator_positive():
    result = Rational(1, 2).divide(Rational(-3, 4))
    assert result.numerator == -2
    assert result.denominator == 3


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        Rational(1, 2).divide(Rational(0))


@pytest.mark.parametrize("operation", ["add", "subtract", "multiply", "divide"])
def test_arithmetic_does_not_change_operands(operation):
    x = Rational(1, 2)
    y = Rational(1, 3)

    getattr(x, operation)(y)

    assert x.numerator == 1 and x.denominator == 2
    assert y.numerator == 1 and y.denominator == 3


# -------------------------------------------------------------- equality --

def test_equal_fractions_with_different_forms():
    assert Rational(1, 2) == Rational(2, 4)


def test_same_numerator_different_denominator_not_equal():
    assert Rational(1, 2) != Rational(1, 3)


def test_opposite_signs_not_equal():
    assert Rational(1, 2) != Rational(-1, 2)


def test_not_equal_to_float_of_same_value():
    assert (Rational(1, 2) == 0.5) is False


# ------------------------------------------------------------------ text --

@pytest.mark.parametrize("numerator, denominator, expected", [
    (1, 2, "1/2"),
    (3, -4, "-3/4"),
    (5, 1, "5"),
    (10, 2, "5"),
    (0, 7, "0"),
    (-2, 1, "-2"),
])
def test_str(numerator, denominator, expected):
    assert str(Rational(numerator, denominator)) == expected
