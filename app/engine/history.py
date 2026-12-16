class CalculatorHistory:
    """Manage calculation history and previous answers."""

    def __init__(self):
        self.history = []
        self.last_answer = None
        self.current_index = -1

    def add_calculation(self, expression, result):
        """Save a calculation and its result."""

        entry = {
            "expression": expression,
            "result": result,
        }

        self.history.append(entry)
        self.last_answer = result
        self.current_index = len(self.history) - 1

    def get_history(self):
        return self.history.copy()

    def get_last_answer(self):
        return self.last_answer

    def get_calculation(self, index):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("History index must be an integer.")

        if not 0 <= index < len(self.history):
            raise IndexError("Calculation not found.")

        self.current_index = index
        return self.history[index]

    def get_previous(self):
        """Navigate to the previous calculation."""

        if not self.history:
            raise IndexError("History is empty.")

        if self.current_index <= 0:
            raise IndexError("No earlier calculation.")

        self.current_index -= 1
        return self.history[self.current_index]

    def get_next(self):
        """Navigate to the next calculation."""

        if not self.history:
            raise IndexError("History is empty.")

        if self.current_index >= len(self.history) - 1:
            raise IndexError("No later calculation.")

        self.current_index += 1
        return self.history[self.current_index]

    def clear_history(self):
        self.history.clear()
        self.last_answer = None
        self.current_index = -1
