class CalculatorMemory:
    """Manage calculator memory registers."""

    REGISTERS = ("A", "B", "C", "D", "E", "F", "X", "Y", "M")

    def __init__(self):
        self.clear_all()

    def _validate_register(self, register):
        if not isinstance(register, str):
            raise ValueError("Register must be a string.")

        register = register.upper()

        if register not in self.REGISTERS:
            raise ValueError(
                f"Invalid memory register: {register}. "
                f"Available registers: {', '.join(self.REGISTERS)}"
            )

        return register

    def store(self, register, value):
        """Store a value in a memory register."""
        register = self._validate_register(register)
        self.values[register] = value
        return value

    def recall(self, register):
        """Recall a value from a memory register."""
        register = self._validate_register(register)
        return self.values[register]

    def add(self, value, register="M"):
        """Add a value to a memory register."""
        register = self._validate_register(register)
        self.values[register] += value
        return self.values[register]

    def subtract(self, value, register="M"):
        """Subtract a value from a memory register."""
        register = self._validate_register(register)
        self.values[register] -= value
        return self.values[register]

    def clear(self, register):
        """Clear one memory register."""
        register = self._validate_register(register)
        self.values[register] = 0
        return self.values[register]

    def clear_all(self):
        """Clear all memory registers."""
        self.values = {register: 0 for register in self.REGISTERS}
        return self.values.copy()

    def get_all(self):
        """Return a copy of all memory registers."""
        return self.values.copy()
