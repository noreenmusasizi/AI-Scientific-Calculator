import math


class CalculatorDisplay:
    """Format calculator results for different display modes."""

    def __init__(self, modes):
        self.modes = modes

    def format_result(self, result):
        """Format a calculation result using current display settings."""

        try:
            value = float(result)
        except (TypeError, ValueError):
            return str(result)

        if not math.isfinite(value):
            return str(value)

        mode = self.modes.display_mode
        places = self.modes.decimal_places

        if mode == "NORM":
            return self._format_normal(value, places)

        if mode == "FIX":
            return f"{value:.{places}f}"

        if mode == "SCI":
            return f"{value:.{places}e}"

        if mode == "ENG":
            return self._format_engineering(value, places)

        raise ValueError("Unsupported display mode.")

    def _format_normal(self, value, places):
        """Display a normal decimal number."""

        formatted = f"{value:.{places}f}"

        if "." in formatted:
            formatted = formatted.rstrip("0").rstrip(".")

        return formatted

    def _format_engineering(self, value, places):
        """Display a number using powers of ten divisible by three."""

        if value == 0:
            return "0"

        exponent = math.floor(math.log10(abs(value)) / 3) * 3
        mantissa = value / (10 ** exponent)

        return f"{mantissa:.{places}f}e{exponent:+d}"
