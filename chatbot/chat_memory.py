class ChatMemory:
    def __init__(self, window_size=3):
        self.window_size = window_size
        self.history = []

    def add(self, user_input, bot_reply):
        self.history.append(f"User: {user_input}\nBot: {bot_reply}")
        if len(self.history) > self.window_size:
            self.history.pop(0)

    def get_context(self):
        return "\n".join(self.history)
