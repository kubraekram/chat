from model_loader import load_model
from chat_memory import ChatMemory

def main():
    print("🤖 Local Chatbot (type /exit to quit)")
    generator = load_model()
    memory = ChatMemory(window_size=3)

    while True:
        user_input = input("User: ")
        if user_input.strip().lower() == "/exit":
            print("Exiting chatbot. Goodbye!")
            break

        # Format prompt for Flan-T5 (better Q&A output)
        prompt = f"Question: {user_input} Answer:"

        response = generator(
            prompt,
            max_new_tokens=100,
            temperature=0.7,
            top_p=0.9
        )

        bot_reply = response[0]["generated_text"].strip()
        print("Bot:", bot_reply)

        memory.add(user_input, bot_reply)

if __name__ == "__main__":
    main()
