print("ChatBot: Hi! I am RuleBot. Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    # Exit condition
    if user == "bye":
        print("ChatBot: Goodbye! Have a nice day 🙂")
        break

    # Greeting
    elif "hello" in user or "hi" in user:
        print("ChatBot: Hello! How can I help you today?")

    # Asking name
    elif "your name" in user:
        print("ChatBot: I'm RuleBot, a simple chatbot built using if-else logic.")

    # Weather question
    elif "weather" in user:
        print("ChatBot: I can't check weather yet, but it looks like a good day!")

    # How are you?
    elif "how are you" in user:
        print("ChatBot: I'm good! Thanks for asking. What about you?")

    # About Python
    elif "python" in user:
        print("ChatBot: Python is a powerful, easy-to-learn programming language.")

    # Default fallback response
    else:
        print("ChatBot: Sorry, I don't understand that. Try asking something else.")
