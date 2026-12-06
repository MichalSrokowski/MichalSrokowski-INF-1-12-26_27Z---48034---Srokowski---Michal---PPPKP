class Calculator:
    def add(self, a: float, b: float) -> float:
        # Use `+` operator.
        return a + b
    

    def subtract(self, a: float, b: float) -> float:
        # Use `-` operator.
        return a - b

    def multiply(self, a: float, b: float) -> float:
        # Use `*` operator.
        return a * b

    def divide(self, a: float, b: float) -> float:
        # Raise ValueError (cannot divide by zero)
        if b == 0:
            raise ValueError("cannot divide by zero")
        # Use `/` operator.
        return a / b
