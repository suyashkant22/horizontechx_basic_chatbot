# horizontechx_basic_chatbot
Rule-based Python chatbot using if-elif, functions, loops, and input/output

# 🤖 Python Rule-Based Chatbot

Task 4 – Basic Chatbot| Python Fundamentals Project

A simple command-line chatbot that responds to predefined phrases using core Python concepts.

---

## 📋 Features

| You type | Bot replies |
|---|---|
| `hello` / `hi` / `hey` | Hi there! 👋 Great to meet you! |
| `how are you` | I'm doing great, thanks for asking! 😊 |
| `bye` / `goodbye` | Goodbye! Come back anytime. 👋 |
| `what's your name` | I'm a simple rule-based chatbot built with Python! 🤖 |
| `thanks` / `thank you` | You're welcome! Happy to help. 😄 |
| `tell me a joke` | Why don't scientists trust atoms?... 😂 |
| `good morning` / `good evening` | Good day to you too! ☀️ |
| `help` | Lists all supported commands |
| anything else | Friendly "I don't understand yet" fallback |

---

## 🧠 Key Concepts Used

| Concept | Where |
|---|---|
| `if-elif-else` | `get_reply()` — matches user input to a response |
| **Functions** | `get_reply()`, `display_welcome()`, `run_chatbot()` |
| **Loops** | `while True` loop keeps the chat running |
| **Input / Output** | `input()` reads user text; `print()` shows replies |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher (no external libraries required)

### Run the chatbot
```bash
git clone https://github.com/YOUR_USERNAME/python-chatbot.git
cd python-chatbot
python chatbot.py
```

### Example session
```
=============================================
       Welcome to the Python ChatBot! 🤖
=============================================
Type 'help' to see available commands.
Type 'bye' to exit.

You: hello
Bot: Hi there! 👋 Great to meet you!

You: how are you
Bot: I'm doing great, thanks for asking! 😊

You: bye
Bot: Goodbye! Come back anytime. 👋
```

---

## 🧪 Running Tests

```bash
# Using unittest (built-in)
python test_chatbot.py

# Using pytest (install with: pip install pytest)
python -m pytest test_chatbot.py -v
```





## 📖 How It Works

```
User input
    │
    ▼
get_reply(user_input)
    │
    ├── strip() + lower()   ← normalise input
    │
    ├── if "hello"          ← rule 1
    ├── elif "how are you"  ← rule 2
    ├── elif "bye"          ← rule 3
    ├── ...
    └── else                ← fallback
    │
    ▼
Bot prints reply
    │
    ▼
Loop continues (until bye)
```

---

#
