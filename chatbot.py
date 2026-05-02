# ============================================================
# INTELLIGENT INTERFACE — Rule-Based Chatbot
# IPO Model: Input → Process → Output
# Author: Muhammad Mamoon
# ============================================================

# ── PREDEFINED KNOWLEDGE BASE (Hard-coded intents) ──────────
RESPONSES = {
    # Greetings
    "hello":       "Hello! Welcome. How can I assist you today?",
    "hi":          "Hi there! How can I help you?",
    "hey":         "Hey! What can I do for you?",
    "good morning":"Good morning! Hope you're having a great day!",
    "good evening":"Good evening! How may I assist you?",

    # Identity
    "what is your name": "I am EduBot — your intelligent assistant.",
    "who are you":       "I am EduBot, a rule-based intelligent interface.",
    "who made you":      "I was created by Muhammad Mamoon as a logic-based AI project.",

    # Feelings
    "how are you":       "I am fully operational and ready to assist you!",
    "are you okay":      "Yes! All systems are running perfectly.",

    # Information
    "what can you do":   "I can answer your questions using deterministic logic — no guessing!",
    "help":              "Available commands: hello, how are you, what is your name, bye, and more!",
    "what is ai":        "AI stands for Artificial Intelligence — machines simulating human thinking.",
    "what is python":    "Python is a high-level programming language widely used in AI and data science.",
    "what is chatbot":   "A chatbot is a program that simulates human conversation using logic or AI.",

    # Date / Time
    "what time is it":   "I don't have a clock, but your system clock does!",
    "what is today":     "I don't track dates, but your calendar does!",

    # Fun
    "tell me a joke":    "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
    "say something":     "Logic is the foundation of intelligence!",

    # Exit commands
    "bye":       "Goodbye! Have a wonderful day. 👋",
    "exit":      "Exiting chatbot. See you next time!",
    "quit":      "Quitting now. Goodbye!",
    "goodbye":   "Take care! Goodbye! 👋",
}

# ── FALLBACK RESPONSE ────────────────────────────────────────
FALLBACK = "I don't understand that yet. Try: hello, help, or bye."

# ── EXIT KEYWORDS ────────────────────────────────────────────
EXIT_COMMANDS = ["bye", "exit", "quit", "goodbye"]


# ============================================================
# FUNCTION 1 — INPUT SANITIZATION (Normalization)
# ============================================================
def sanitize(raw_input):
    """
    Clean and normalize raw user input.
    IPO Step: INPUT
    - Strip whitespace
    - Convert to lowercase
    - Remove extra spaces
    """
    cleaned = raw_input.strip()       # Remove leading/trailing spaces
    cleaned = cleaned.lower()         # Convert to lowercase
    cleaned = " ".join(cleaned.split()) # Remove extra inner spaces
    return cleaned


# ============================================================
# FUNCTION 2 — INTENT MATCHING (Logic Gate)
# ============================================================
def process(user_input):
    """
    Match sanitized input to predefined intents.
    IPO Step: PROCESS
    - Uses explicit if-else logic gates
    - 100% deterministic — no randomness
    - White Box: every path is traceable
    """

    # Logic Gate 1: Check for exact match
    if user_input in RESPONSES:
        return RESPONSES[user_input]

    # Logic Gate 2: Check for partial keyword match
    elif "joke" in user_input:
        return RESPONSES["tell me a joke"]

    elif "name" in user_input:
        return RESPONSES["what is your name"]

    elif "hello" in user_input or "hi" in user_input:
        return RESPONSES["hello"]

    elif "help" in user_input:
        return RESPONSES["help"]

    elif "python" in user_input:
        return RESPONSES["what is python"]

    elif "ai" in user_input or "artificial intelligence" in user_input:
        return RESPONSES["what is ai"]

    elif "chatbot" in user_input or "bot" in user_input:
        return RESPONSES["what is chatbot"]

    elif "how are you" in user_input or "how r u" in user_input:
        return RESPONSES["how are you"]

    elif "time" in user_input:
        return RESPONSES["what time is it"]

    # Logic Gate 3: Unknown input → Fallback
    else:
        return FALLBACK


# ============================================================
# FUNCTION 3 — CHECK EXIT COMMAND
# ============================================================
def is_exit(user_input):
    """
    Check if the user wants to quit.
    Returns True if exit command detected.
    """
    for command in EXIT_COMMANDS:
        if command in user_input:
            return True
    return False


# ============================================================
# MAIN — CONTINUOUS LOOP (The Persistent Loop)
# ============================================================
def main():
    print("=" * 50)
    print("   🤖  EduBot — Intelligent Interface v1.0")
    print("   Built on: IPO Model + White Box Logic")
    print("=" * 50)
    print("   Type 'help' for commands | 'bye' to exit")
    print("=" * 50)
    print()

    # ── CONTINUOUS LOOP ──────────────────────────────────────
    while True:

        # ── STEP 1: INPUT ────────────────────────────────────
        try:
            raw = input("You: ")
        except KeyboardInterrupt:
            print("\nBot: Interrupted. Goodbye!")
            break

        # ── STEP 1b: SANITIZATION ────────────────────────────
        clean_input = sanitize(raw)

        # Skip empty input
        if not clean_input:
            print("Bot: Please type something.\n")
            continue

        # ── STEP 2: PROCESS ──────────────────────────────────
        # Check exit first
        if is_exit(clean_input):
            response = process(clean_input)
            print(f"Bot: {response}\n")
            break  # Exit the loop

        # Match intent and get response
        response = process(clean_input)

        # ── STEP 3: OUTPUT ───────────────────────────────────
        print(f"Bot: {response}\n")


# ── ENTRY POINT ──────────────────────────────────────────────
if __name__ == "__main__":
    main()