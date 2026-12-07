print("Welcome to My First Chatbot!")
print("Type 'bye' to exit.")
while True:
    user_input = input("You: ").lower().strip()
    if user_input == "hello":
        print("Bot: Hello! How are you?")
    elif user_input == "hi":
        print("Bot: Hi! Welcome.")
    elif user_input == "how are you":
     print("Bot: I am fine")
    elif user_input == "what is your name":
        print("Bot: My name is Python Chatbot.")
    elif user_input == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")
    elif user_input == "what is python":
        print("Bot: Python is a programming language.")
    elif user_input == "bye":
     print("Bot: Goodbye! Have a nice day.")
     break
    else:
     print("Bot: Sorry, I don't understand.")