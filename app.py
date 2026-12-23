# Streaming is false
# Prompt is given in the terminal

import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

def ask_ai(question):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", 
                "content": question}
            ],
            "stream": False
        },
        timeout=300
    )

    # To check whether the HTTP request failed and to raise an exception if it did. 
    response.raise_for_status()

    data = response.json()
    return data["message"]["content"]

def main():
    print("==== Local AI Assistant ====")
    print(f"Model: {MODEL}")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            answer = ask_ai(question)
            print(f"\nAI: {answer}\n")

        except requests.RequestException as error:
            print(f"\nError communicating with Ollama: {error}\n")


# Called Python main guard
# Executes only when the py file is run directly, not when it is imported to another py file. 

if __name__ == "__main__":
    main()