class CalculatorModes:
    """Manage scientific calculator modes and settings."""

    def __init__(self):
        self.reset_settings()

    def reset_settings(self):
        """Restore default calculator settings."""

        self.angle_mode = "RAD"
        self.display_mode = "NORM"
        self.decimal_places = 2
        self.calculation_mode = "SCI"

    def set_angle_mode(self, mode):
        """Set the calculator angle mode."""

        if not isinstance(mode, str):
            raise ValueError("Angle mode must be DEG, RAD or GRAD.")

        mode = mode.upper()

        if mode not in ("DEG", "RAD", "GRAD"):
            raise ValueError("Angle mode must be DEG, RAD or GRAD.")

        self.angle_mode = mode

    def set_display_mode(self, mode):
        """Set the calculator display mode."""

        if not isinstance(mode, str):
            raise ValueError("Display mode must be a string.")

        mode = mode.upper()

        if mode not in ("NORM", "FIX", "SCI", "ENG"):
            raise ValueError("Unsupported display mode.")

        self.display_mode = mode

    def set_decimal_places(self, places):
        """Set the number of decimal places."""

        if (
            isinstance(places, bool)
            or not isinstance(places, int)
            or not 0 <= places <= 15
        ):
            raise ValueError("Decimal places must be between 0 and 15.")

        self.decimal_places = places

    def set_calculation_mode(self, mode):
        """Set the calculator calculation mode."""

        if not isinstance(mode, str):
            raise ValueError("Calculation mode must be a string.")

        mode = mode.upper()

        allowed_modes = (
            "SCI",
            "STAT",
            "EQN",
            "MATRIX",
            "COMPLEX",
        )

        if mode not in allowed_modes:
            raise ValueError("Unsupported calculation mode.")

        self.calculation_mode = mode

    def get_settings(self):
        """Return all calculator settings."""

        return {
            "angle_mode": self.angle_mode,
            "display_mode": self.display_mode,
            "decimal_places": self.decimal_places,
            "calculation_mode": self.calculation_mode,
        }


modes = CalculatorModes()
