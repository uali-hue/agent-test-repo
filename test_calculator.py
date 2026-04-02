"""
test_calculator.py — Tests for the calculator module.
"""

from calculator import add, subtract, multiply, divide, calculate_average, percentage


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 3) == -6
    assert multiply(0, 100) == 0


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    """This test SHOULD pass but currently FAILS because divide() has no zero check."""
    try:
        divide(10, 0)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected


def test_calculate_average():
    assert calculate_average([1, 2, 3, 4, 5]) == 3.0
    assert calculate_average([10]) == 10.0


def test_calculate_average_empty():
    """This test SHOULD pass but currently FAILS because calculate_average() has no empty check."""
    try:
        calculate_average([])
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected


def test_percentage():
    assert percentage(50, 200) == 25.0
    assert percentage(1, 4) == 25.0


def test_percentage_zero_total():
    """This test SHOULD pass but currently FAILS because percentage() has no zero check."""
    try:
        percentage(10, 0)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected


if __name__ == "__main__":
    tests = [
        test_add, test_subtract, test_multiply,
        test_divide, test_divide_by_zero,
        test_calculate_average, test_calculate_average_empty,
        test_percentage, test_percentage_zero_total,
    ]
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✓ {test.__name__}")
            passed += 1
        except (AssertionError, Exception) as e:
            print(f"  ✗ {test.__name__}: {e}")
            failed += 1
    print(f"\nResults: {passed} passed, {failed} failed")
