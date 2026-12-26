import re

def chatbot_response(user_input):
    text = user_input.lower()
    text = re.sub(r'[^a-z0-9 ]', '', text)
    words = text.split()

    if "hello" in words or "hi" in words:
        return "Hello! How can I help you?"

    elif "name" in words:
        return "I am a simple rule-based chatbot."

    elif "how are you" in text:
        return "I am fine. Thank you!"

    elif "bye" in words:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."


print("Welcome to Simple Chatbot!")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Bot:", response)

    if response == "Goodbye! Have a nice day!":
        break