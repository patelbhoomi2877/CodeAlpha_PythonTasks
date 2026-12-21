def get_reply(msg):
    msg = msg.lower()
    if "hello" in msg or "hi" in msg:
        return "Hi!"
    elif "how are you" in msg:
        return "I'm fine, thanks!"
    elif "your name" in msg:
        return "I'm a simple Python chatbot."
    elif "bye" in msg:
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."

print("Chatbot started. Type 'bye' to exit.")
while True:
    user = input("You: ")
    reply = get_reply(user)
    print("Bot:", reply)
    if "bye" in user.lower():
        break