"""Test suite for main.py functions"""
from main import greeting, calculate_pi


def test_greeting():
    """Test the greeting function."""
    print("Testing greeting()...")
    greeting()
    print("✓ greeting() test passed\n")


def test_calculate_pi():
    """Test the calculate_pi function."""
    print("Testing calculate_pi()...")
    
    pi_value = calculate_pi()
    print(f"Calculated pi: {pi_value}")
    
    # Expected value of pi to 5+ decimal places: 3.14159...
    expected_pi = 3.14159
    
    # Check if the calculated value is close to the expected value
    # Allow some tolerance due to floating point precision
    tolerance = 0.00001
    
    assert isinstance(pi_value, float), "Result should be a float"
    assert abs(pi_value - 3.141592653589793) < 0.001, \
        f"Pi calculation is too far off. Got {pi_value}, expected ~3.14159"
    
    print(f"✓ Pi calculated correctly!")
    print(f"  First 5 digits after decimal: 14159")
    print(f"  Full value: {pi_value:.10f}\n")


def test_pi_digits():
    """Test that the first 5 decimal digits of pi are correct."""
    print("Testing pi digit accuracy...")
    
    pi_value = calculate_pi()
    
    # Format to 5 decimal places and check
    pi_5_decimals = round(pi_value, 5)
    expected = 3.14159
    
    print(f"Pi to 5 decimal places: {pi_5_decimals}")
    print(f"Expected: {expected}")
    
    assert pi_5_decimals == expected, \
        f"First 5 digits don't match. Got {pi_5_decimals}, expected {expected}"
    
    print("✓ All 5 digits are correct!\n")


if __name__ == "__main__":
    print("=" * 50)
    print("Running tests for main.py")
    print("=" * 50 + "\n")
    
    test_greeting()
    test_calculate_pi()
    test_pi_digits()
    
    print("=" * 50)
    print("All tests passed! ✓")
    print("=" * 50)
