class CalculatorReset:
    """Manage calculator clearing and reset operations."""

    def __init__(self):
        self.expression = ""
        self.history = []
        self.ai_conversation = []

    def clear_expression(self):
        """Clear the current mathematical expression."""
        self.expression = ""

    def reset_session(self):
        """Clear the current session data."""
        self.expression = ""
        self.history.clear()
        self.ai_conversation.clear()

    def factory_reset(self, modes, confirmation=False):
        """Restore default settings after confirmation."""

        if confirmation is not True:
            raise ValueError("Factory reset requires confirmation.")

        self.reset_session()
        modes.reset_settings()

    def get_session_data(self):
        """Return the current session information."""

        return {
            "expression": self.expression,
            "history": self.history.copy(),
            "ai_conversation": self.ai_conversation.copy(),
        }


reset = CalculatorReset()
