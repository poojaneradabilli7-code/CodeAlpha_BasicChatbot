print("===== BASIC CHATBOT =====")
print("Type 'bye' to exit")
def chatbot_response(user_input):

    if user_input == "hello":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "what is your name":
        return "I am a Python Chatbot."

    elif user_input == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."
while True:

    user = input("You: ").lower()

    response = chatbot_response(user)

    print("Bot:", response)

    if user == "bye":
        break
print("===== BASIC CHATBOT =====")
print("Type 'bye' to exit")


def chatbot_response(user_input):

    if user_input == "hello":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "what is your name":
        return "I am a Python Chatbot."

    elif user_input == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."


while True:

    user = input("You: ").lower()

    response = chatbot_response(user)

    print("Bot:", response)

    if user == "bye":
        break
