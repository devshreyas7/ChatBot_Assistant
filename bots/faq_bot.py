class FAQBot:
    def __init__(self):
        self.faqs = {
            # --- BASIC QUESTIONS ---
            "General": {
                "What is this assistant?":
                    "This is a modular personal assistant built using Python and wxPython.",

                "What can this assistant do?":
                    "It includes a chat interface, To-Do manager, File Organizer, Greeting bot, and FAQ system.",

                "Is internet required?":
                    "No. All current features work completely offline."
            },

            # --- DETAILED GUIDES FOR OTHER BOTS ---
            
            "To-Do Bot": {
                "How do I add a new task?":
                    "Type your task description in the text box at the top and click 'Add Task'. It will appear in the list below.",

                "What do the symbols mean?":
                    "A red exclamation mark (❗) means the task is pending. A green checkmark (✔) means it is completed.",

                "How do I mark a task as done?":
                    "Click on the specific task in the list to highlight it, then click the 'Mark Completed' button.",
                
                "Can I remove tasks permanently?":
                    "Yes. Select the task and click 'Remove Task'. Warning: This cannot be undone."
            },

            "File Organizer": {
                "How does 'Organize by Type' work?":
                    "It scans your folder and moves files into subfolders like 'images/', 'videos/', or 'documents/' based on their extension (e.g., .jpg, .pdf).",

                "How does 'Organize by Size' work?":
                    "It sorts files into 'small' (under 1MB), 'medium' (1MB-10MB), and 'large' (over 10MB) folders.",

                "Will it overwrite my files?":
                    "No. If a file named 'photo.jpg' already exists in the destination, the bot renames the new one to 'photo_1.jpg' to keep both safe.",
                
                "Which file types are supported?":
                    "It recognizes most common types: Images, Videos, Audio, Documents (PDF/Docx), Archives (Zip/Rar), and Code files."
            },

            "Greeting Bot": {
                "What commands can I use here?":
                    "You can type simple greetings ('Hello', 'Hi'), ask for the 'time', or ask for the 'date'.",

                "How does the time context work?":
                    "If you say 'Hello', the bot checks your system clock to reply with 'Good Morning', 'Afternoon', or 'Evening' automatically.",
                
                "Can I change the time format?":
                    "Yes. Use the buttons '12-Hour Greeting' or '24-Hour Greeting' to switch how the time is displayed."
            },

            # --- TECHNICAL DETAILS (Kept as requested) ---
            "Technical": {
                "Which GUI framework is used?":
                    "wxPython is used for the graphical interface.",

                "Is this project extensible?":
                    "Yes. The architecture supports adding new bots or AI models.",

                "Can this use ChatGPT or Gemini later?":
                    "Yes. The design allows future integration of LLMs."
            }
        }

    def get_categories(self):
        return list(self.faqs.keys())

    def get_questions(self, category):
        return list(self.faqs.get(category, {}).keys())

    def get_answer(self, category, question):
        return self.faqs.get(category, {}).get(
            question, "Answer not available."
        )

    def get_related_questions(self, category, exclude_question, limit=2):
        questions = self.get_questions(category)
        related = [q for q in questions if q != exclude_question]
        return related[:limit]