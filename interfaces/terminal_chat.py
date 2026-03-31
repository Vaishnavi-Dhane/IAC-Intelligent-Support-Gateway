from core.chatbot import pipeline


print("\n🤖 IAC Chatbot Ready!")
print("Type 'exit' to stop the chat.\n")

while True:

    user_query = input("You: ")

    if user_query.lower() == "exit":
        print("Chat ended.")
        break

    response = pipeline.ask(user_query)

    print("\nBot:", response)