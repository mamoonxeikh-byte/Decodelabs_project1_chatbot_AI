# 🤖 Decodelabs_project1_chatbot_AI

> A rule-based AI chatbot built in Python using the IPO (Input → Process → Output) model and deterministic white-box logic.

---

## 📌 Project Info

| Field        | Details                                      |
|--------------|----------------------------------------------|
| Project Name | EduBot — Intelligent Interface v1.0          |
| Language     | Python 3.x                                   |
| Architecture | Rule-Based / White Box / Deterministic       |
| Author       | Muhammad Mamoon                              |
| Institution  | Riphah International College                 |
| Program      | NAVTTC ADP in Computing                      |

---

## 📖 Overview

EduBot is a rule-based AI chatbot built entirely in Python. It uses the classic **IPO model** and a chain of **if-else logic gates** to simulate intelligent conversation. Every decision path is fully traceable — no machine learning, no randomness, no black-box behavior.

---

## ✨ Features

- 👋 Greeting detection (`hello`, `hi`, `hey`, `good morning`)
- 🤖 Identity responses (name, creator, purpose)
- 🧠 Informational Q&A (What is AI? What is Python? What is a chatbot?)
- 😄 Joke command with programmer humor
- ❌ Graceful exit handling (`bye`, `exit`, `quit`, `goodbye`)
- ⌨️ Keyboard interrupt (`Ctrl+C`) handled safely
- 🔁 Continuous loop until user exits
- 🛡️ Input sanitization (strip, lowercase, normalize)
- 💬 Fallback response for unknown inputs

---

## 🏗️ IPO Model Architecture
User Input
│
▼
sanitize()  ──→  strip + lowercase + normalize
│
▼
is_exit()?  ──→  YES → print farewell → break loop
│ NO
▼
process()
├── Exact match in RESPONSES dict?  ──→  return response
├── Partial keyword match?          ──→  return response
└── No match                        ──→  return FALLBACK
│
▼
print(response)
│
└──────────────────── loop back ↑

---

## 📂 File Structure
Decodelabs_project1_chatbot_AI/
│
├── chatbot.py       ← Main Python chatbot (single-file)
├── README.md        ← This documentation
└── LICENSE

---

## ⚙️ Requirements

- Python 3.6 or higher
- **No external libraries required** — pure Python stdlib only

---

## ▶️ How to Run

```bash
# Navigate to the project folder
cd Decodelabs_project1_chatbot_AI

# Run the chatbot
python chatbot.py

# On some systems:
python3 chatbot.py
```

---

## 💬 Sample Session
==================================================
🤖  EduBot — Intelligent Interface v1.0
Built on: IPO Model + White Box Logic
Type 'help' for commands | 'bye' to exit
You: hello
Bot: Hello! Welcome. How can I assist you today?
You: what is python
Bot: Python is a high-level programming language widely used in AI and data science.
You: tell me a joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs! 😄
You: bye
Bot: Goodbye! Have a wonderful day. 👋

---

## 📋 Supported Commands

| User Input              | Bot Response                      |
|-------------------------|-----------------------------------|
| `hello` / `hi` / `hey`  | Greeting response                 |
| `good morning`          | Time-aware greeting               |
| `what is your name`     | Reveals bot identity              |
| `who made you`          | Credits Muhammad Mamoon           |
| `how are you`           | Status: fully operational         |
| `what can you do`       | Lists bot capabilities            |
| `help`                  | Shows available commands          |
| `what is ai`            | Explains Artificial Intelligence  |
| `what is python`        | Explains Python language          |
| `what is chatbot`       | Explains chatbot concept          |
| `tell me a joke`        | Programmer humor joke             |
| `what time is it`       | Defers to system clock            |
| `bye` / `exit` / `quit` | Exits the chatbot loop            |

---

## 🔧 Code Components

| Function     | Stage   | Purpose                                    |
|--------------|---------|--------------------------------------------|
| `sanitize()` | INPUT   | Cleans and normalizes raw user text        |
| `process()`  | PROCESS | If-else logic gates for intent matching    |
| `is_exit()`  | PROCESS | Detects termination commands               |
| `main()`     | OUTPUT  | Continuous loop orchestrating IPO cycle    |

---

## ⚠️ Known Limitations

- Context-unaware: no memory of past messages
- Typo-sensitive: misspellings may hit the fallback
- English only
- No real-time data (time/date deferred to system)

---

## 🚀 Possible Extensions

- Add `datetime` for live time/date answers
- Implement fuzzy matching with `difflib`
- Build a GUI using `tkinter`
- Connect to external APIs (weather, Wikipedia)
- Add conversation history tracking

---

## 👨‍💻 Author

**Muhammad Mamoon**
GitHub: [@mamoonxeikh-byte](https://github.com/mamoonxeikh-byte)
