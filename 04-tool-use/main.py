def greeting():
    print("Hi there")


def calculate_pi():
    """
    Calculate pi to the 5th digit (3.14159) using the Machin formula.
    
    Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    
    Returns:
        float: Pi calculated to at least 5 decimal places (3.14159)
    """
    from decimal import Decimal, getcontext
    
    # Set precision high enough to get accurate 5th digit
    getcontext().prec = 50
    
    def arctan(x, num_terms=100):
        """Calculate arctan(x) using Taylor series expansion."""
        x = Decimal(x)
        result = Decimal(0)
        for n in range(num_terms):
            term = ((-1) ** n) * (x ** (2 * n + 1)) / (2 * n + 1)
            result += term
        return result
    
    # Apply Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    pi = 4 * (4 * arctan(Decimal(1) / Decimal(5)) - arctan(Decimal(1) / Decimal(239)))
    
    return float(pi)
    