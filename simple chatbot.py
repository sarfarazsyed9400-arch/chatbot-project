print("Simple chatbot")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! how are you")

    elif "how are you" in user:
        print("Bot: I am fine thanks for asking")
    
    elif "your name" in user:
        print("Bot: My name is chatbot")

    elif "climate condition" in user:
        print("Bot: climate is good in Shimoga")

    elif "Tell me the best course to study" in user:
        print("Bot: AI and ML is an exciting feild")

    elif "my princess" in user:
        print("Bot: Firdos Anjum")

    elif user == "bye":
        print("Bot: Goodbye Syed, Have a nice day")
        break

    else:
        print("Bot: Sorry, I don't understand what you are saying")
                    