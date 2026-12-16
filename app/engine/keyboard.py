class CalculatorKeyboard:
    """Manage calculator keyboard input and expression editing."""

    def __init__(self, history=None):
        self.expression = ""
        self.history = history

    def input_key(self, key):
        """Process a key pressed by the user."""

        allowed_keys = "0123456789+-*/().^%"

        if not isinstance(key, str):
            raise TypeError("Key must be a string.")

        if key in allowed_keys:
            self.expression += key
            return self.expression

        if key == " ":
            self.expression += " "
            return self.expression

        if key == "ANS":
            if self.history is None:
                raise ValueError("History is not connected.")

            answer = self.history.get_last_answer()

            if answer is None:
                raise ValueError("No previous answer available.")

            self.expression += f"({answer})"
            return self.expression

        if key == "DEL":
            self.delete_last()
            return self.expression

        if key == "AC":
            self.clear()
            return self.expression

        raise ValueError(f"Unsupported key: {key}")

    def delete_last(self):
        self.expression = self.expression[:-1]

    def clear(self):
        self.expression = ""

    def get_expression(self):
        return self.expression

    def submit(self, calculator):
        """Submit the current expression to the calculator."""

        if not self.expression.strip():
            raise ValueError("Expression cannot be empty.")

        result = calculator.evaluate(self.expression)
        calculator.history.add_calculation(self.expression, result)

        return result
