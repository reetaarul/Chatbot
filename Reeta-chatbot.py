def chatbot():
    print("Welcome to Reeta Chatbot")

    user_name = input("Please enter your username: ").title()
    print(f"Bot: Welcome, {user_name}!")

    while True:
        name = input("You: ").lower()

        if name == "bye":
            print(f"Bot: Goodbye, {user_name}! Have a nice day.")
            break

        elif "hello" in name or "hi" in name:
            print(f"Bot: Hello, {user_name}!")

        elif "how are you" in name:
            print("Bot: I'm fine. How are you?")

        elif "my name is" in name:
            user_name = name.replace("my name is", "").strip().title()
            print(f"Bot: Nice to meet you, {user_name}!")

        else:
            print("Bot: I didn't understand.")

chatbot()