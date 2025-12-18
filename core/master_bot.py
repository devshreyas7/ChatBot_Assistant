from bots.file_organizer_bot import FileOrganizerBot
from bots.todo_bot import ToDoBot
from bots.greetings_bot import GreetingBot
from bots.faq_bot import FAQBot

class MasterBot:
    def __init__(self):
        # Initialize instances of all specific bots
        self.file_bot = FileOrganizerBot()
        self.todo_bot = ToDoBot()
        self.greeting_bot = GreetingBot()
        self.faq_bot = FAQBot()

    def handle_command(self, command, **kwargs):
        """
        Central command dispatcher.
        Receives a string command (e.g., 'greet', 'add_task') and routes it
        to the correct bot with the provided arguments (kwargs).
        """
        # ----------FAQ Bot ---------------
        if command == "faq":
            return self.faq_bot.get_answer(kwargs.get("question", ""))

        # ---------- File Organizer ----------
        if command == "organize_files":
            return self.file_bot.organize(
                kwargs.get("path"),
                kwargs.get("mode", "type")
            )

        # ---------- Greeting ----------
        if command == "greet":
            return self.greeting_bot.respond(
                kwargs.get("text", ""),
                kwargs.get("time_format", "24")
            )

        # ---------- To-Do ----------
        if command == "add_task":
            return self.todo_bot.add_task(kwargs.get("task"))
        if command == "get_tasks":
            return self.todo_bot.get_all_tasks()
        if command == "complete_task":
            return self.todo_bot.complete_task(kwargs.get("index"))
        if command == "remove_task":
            return self.todo_bot.remove_task(kwargs.get("index"))

        return "Unknown command."
    
    # Passthrough methods for specific FAQ retrieval
    def handle_faq(self, category, question):
        return self.faq_bot.get_answer(category, question)

    def get_faq_categories(self):
        return self.faq_bot.get_categories()

    def get_faq_questions(self, category):
        return self.faq_bot.get_questions(category)

    def get_related_faqs(self, category, question):
        return self.faq_bot.get_related_questions(category, question)

    def handle(self, text):
        return "Chat handling not implemented yet."