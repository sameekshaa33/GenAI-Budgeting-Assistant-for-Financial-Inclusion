import openai

# Set your OpenAI API key here
openai.api_key = "YOUR_OPENAI_API_KEY"

def get_finance_advice(user_input, chat_history=[]):
    chat_history.append({"role": "user", "content": user_input})
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=chat_history,
        max_tokens=150,
        temperature=0.7
    )
    answer = response['choices'][0]['message']['content']
    chat_history.append({"role": "assistant", "content": answer})
    return answer, chat_history

def demo():
    print("Welcome to GenAI Budgeting Assistant Demo!")
    print("Ask me anything about your budgeting, expenses, or savings.")
    chat_history = []
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Thank you for using the GenAI Budgeting Assistant. Goodbye!")
            break
        answer, chat_history = get_finance_advice(user_input, chat_history)
        print("Bot:", answer)

if __name__ == "__main__":
    demo()
