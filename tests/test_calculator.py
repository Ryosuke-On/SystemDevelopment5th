"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange（準備）
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act（実行）
        result = calc.subtract(a, b)

        # Assert（確認）
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act（実行）
        result = calc.multiply(a, b)

        # Assert（確認）
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        calc = Calculator()
        a = 6
        b = 3
        expected = 2.0

        # Act（実行）
        result = calc.divide(a, b)

        # Assert（確認）
        assert result == expected

    def test_divide_with_remainder(self):
        """Test division that does not divide evenly."""
        calc = Calculator()
        a = 7
        b = 2
        expected = 3.5

        # Act（実行）
        result = calc.divide(a, b)

        # Assert（確認）
        assert result == expected

    def test_divide_by_zero_raises_value_error(self):
        """Test that dividing by zero raises ValueError."""
        calc = Calculator()
        a = 5
        b = 0
        expected = ValueError

        # Act & Assert
        with pytest.raises(ValueError):
            calc.divide(a, b)

class TestInputValidation:
    """Tests for the valid input range [-1000000, 1000000]."""

    def test_add_value_above_max_raises_a(self):
        """Test that adding 1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 1000001
        expected = InvalidInputException

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_add_value_above_max_raises_b(self):
        """Test that adding 1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 1000001
        b = 5
        expected = InvalidInputException

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_add_value_below_min_raises_a(self):
        """Test that adding -1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -1000001
        expected = InvalidInputException

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_add_value_below_min_raises_b(self):
        """Test that adding -1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = -1000001
        b = 5
        expected = InvalidInputException

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_subtract_value_above_max_raises(self):
        """Test that subtracting with 1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 1000001

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)

    def test_multiply_value_above_max_raises(self):
        """Test that multiplying with 1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 1000001

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)

    def test_divide_value_above_max_raises(self):
        """Test that dividing with 1000001 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 1000001

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)

    def test_add_max_boundary_is_accepted(self):
        """Test that exactly 1000000 is a valid input."""
        # Arrange
        calc = Calculator()
        a = 1000000
        b = 1000000
        expected = 2000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_min_boundary_is_accepted(self):
        """Test that exactly 1000000 is a valid input."""
        # Arrange
        calc = Calculator()
        a = -1000000
        b = -1000000
        expected = -2000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected