# Streaming is true
# Prompt is given in the terminal

import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

import json

def ask_ai(question):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": question}
            ],
            "stream": True
        },
        stream=True,
        timeout=300
    )

    response.raise_for_status()

    answer = ""

    # iter_lines() reads HTTP response line by line. 
    for line in response.iter_lines():
        if line:
            # json.loads() converts JSON string into Python object. 
            data = json.loads(line)
            content = data["message"]["content"]

            # flush = True shows output immediately instead of keeping it temporarily in the output buffer. 
            print(content, end="", flush=True)
            answer += content

    print()
    return answer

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
            # print(f"\nAI: {answer}\n")

        except requests.RequestException as error:
            print(f"\nError communicating with Ollama: {error}\n")


# Called Python main guard
# Executes only when the py file is run directly, not when it is imported to another py file. 

if __name__ == "__main__":
    main()