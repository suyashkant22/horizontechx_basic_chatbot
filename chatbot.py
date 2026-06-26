# ============================================================
#  chatbot.py — Rule-Based Chatbot
#  Task 4: Basic Chatbot
#  Concepts: if-elif, functions, loops, input/output
# ============================================================

def get_reply(user_input):
    """
    Return a predefined reply based on the user's input.
    Uses if-elif chain (rule-based logic).
    """
    # Normalise: strip whitespace, convert to lowercase
    msg = user_input.strip().lower()

    # ── Greetings ──────────────────────────────────────────
    if msg in ("hello", "hi", "hey", "howdy", "greetings"):
        return "Hi there! 👋 Great to meet you!"

    # ── How are you ────────────────────────────────────────
    elif msg in ("how are you", "how are you?", "how's it going", "what's up"):
        return "I'm doing great, thanks for asking! 😊"

    # ── Farewell ───────────────────────────────────────────
    elif msg in ("bye", "goodbye", "see you", "take care", "farewell"):
        return "Goodbye! Come back anytime. 👋"

    # ── Bot identity ───────────────────────────────────────
    elif msg in ("what's your name", "who are you", "what are you"):
        return "I'm a simple rule-based chatbot built with Python! 🤖"

    # ── Thanks ─────────────────────────────────────────────
    elif msg in ("thanks", "thank you", "ty", "thx"):
        return "You're welcome! Happy to help. 😄"

    # ── Help ───────────────────────────────────────────────
    elif msg == "help":
        return (
            "I understand these inputs:\n"
            "  hello / hi / hey\n"
            "  how are you\n"
            "  what's your name\n"
            "  tell me a joke\n"
            "  thanks\n"
            "  bye"
        )

    # ── Joke ───────────────────────────────────────────────
    elif msg in ("tell me a joke", "joke", "say something funny"):
        return "Why don't scientists trust atoms? Because they make up everything! 😂"

    # ── Good morning / evening etc. ────────────────────────
    elif msg in ("good morning", "good afternoon", "good evening", "good night"):
        return "Good day to you too! ☀️"

    # ── Empty input ────────────────────────────────────────
    elif msg == "":
        return "You didn't type anything! Try 'hello' or 'help'."

    # ── Default fallback ───────────────────────────────────
    else:
        return (
            f"Sorry, I don't understand '{user_input}' yet.\n"
            "Type 'help' to see what I can do."
        )


def display_welcome():
    """Print a welcome banner when the chatbot starts."""
    print("=" * 45)
    print("       Welcome to the Python ChatBot! 🤖")
    print("=" * 45)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit.\n")


def run_chatbot():
    """
    Main loop: repeatedly read user input and print the bot's reply.
    Exits when the user types 'bye' (or a synonym).
    """
    display_welcome()

    exit_words = {"bye", "goodbye", "see you", "take care", "farewell"}

    # ── Main conversation loop ─────────────────────────────
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            # Handle Ctrl-D / Ctrl-C gracefully
            print("\nBot: Goodbye! See you next time. 👋")
            break

        reply = get_reply(user_input)
        print(f"Bot: {reply}\n")

        # Exit the loop when the user says goodbye
        if user_input.strip().lower() in exit_words:
            break


# ── Entry point ───────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
