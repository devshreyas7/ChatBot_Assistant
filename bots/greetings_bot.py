import datetime
import re


class GreetingBot:
    """
    Functional greeting and time-context assistant.
    Handles greetings, time/date queries, and session context.
    """

    def __init__(self, user_name: str | None = None):
        self.user_name = user_name

    # ------------------ INPUT NORMALIZATION ------------------ #

    def _normalize(self, text: str) -> str:
        """Removes punctuation and converts to lowercase for easier matching."""
        return re.sub(r"[^\w\s]", "", text.lower()).strip()

    # ------------------ INTENT DETECTION ------------------ #

    def detect_intent(self, text: str) -> str:
        """Scans the text for keywords to determine what the user wants."""
        if any(k in text for k in ["time", "clock"]): return "time"
        if any(k in text for k in ["date", "day", "today"]): return "date"
        if any(k in text for k in ["night", "sleep"]): return "night"
        if any(k in text for k in ["morning", "afternoon", "evening", "hello", "hi", "hey"]): return "greet"
        return "unknown"

    # ------------------ CORE UTILITIES ------------------ #

    def _get_time(self, time_format="24") -> str:
        now = datetime.datetime.now()
        return (now.strftime("%I:%M %p") if time_format == "12" else now.strftime("%H:%M"))

    def _get_date(self) -> str:
        now = datetime.datetime.now()
        return now.strftime("%A, %d %B %Y")

    def _time_context(self) -> str:
        """Determines if it is morning, afternoon, or evening."""
        hour = datetime.datetime.now().hour
        if 5 <= hour < 12: return "morning"
        if 12 <= hour < 17: return "afternoon"
        if 17 <= hour < 21: return "evening"
        return "night"

    # ------------------ RESPONSE GENERATION ------------------ #

    def respond(self, user_input: str, time_format: str = "24") -> str:
        text = self._normalize(user_input)
        intent = self.detect_intent(text)
        name = f", {self.user_name}" if self.user_name else ""

        if intent == "time":
            return f"The current time is {self._get_time(time_format)}."
        if intent == "date":
            return f"Today is {self._get_date()}."
        if intent == "night":
            return "It’s getting late. Consider wrapping things up and getting some rest."
        if intent == "greet":
            period = self._time_context()
            return f"Good {period}{name}. I can help with time, date, or simple guidance."

        return "Hello. I can tell you the current time, today’s date, or respond to basic greetings."