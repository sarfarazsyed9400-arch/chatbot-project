# load the key
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
 
# Connect to Groq using that key
client = Groq(api_key=api_key)

# Conversation memory
conversation_history = [
    {"role": "system", "content": "You are a Python tutor who explains things simply to beginners."}
]

# Chat function
def chat(user_message):
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=conversation_history
    )

    bot_reply = response.choices[0].message.content

    conversation_history.append({
        "role": "assistant",
        "content": bot_reply
    })

    with open("chat_history.txt", "a") as f:
        f.write(f"You: {user_input}\n")
        f.write(f"Bot: {bot_reply}\n")

    return bot_reply

# Run it 
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print(f"Bot: {chat(user_input)}")           

