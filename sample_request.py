# Streaming is true
# Prompt is given in the code

import requests
import json

# Set up the base URL for the local Ollama API
URL = "http://localhost:11434/api/chat"

# Define the payload (your input prompt)
payload = {
    "model": "qwen2.5:3b",
    "messages": [{"role": "user", "content": "What is Python?"}]
}

# Send the HTTP POST request with streaming enabled
response = requests.post(URL, json=payload, stream=True)

# Check the response status
if response.status_code == 200:
    print("Streaming response from Ollama:")
    # decode_unicode=True converts bytes into readable text (unicode)
    for line in response.iter_lines(decode_unicode=True):
        if line: # Ignore empty lines
            try:
                # Parse each line as a JSON object
                json_data = json.loads(line)
                # Extract and print the message content
                if "message" in json_data and "content" in json_data["message"]:
                    print(json_data['message']["content"], end="", flush=True)
            # This exception occurs when python tries to convert invalid JSON into python object. 
            except json.JSONDecodeError:
                print(f"\n Failed to parse line: {line}")
    print() # Ensure the final output ends with a newline
else:
    print(f"Error: {response.status_code}")
    print(response.text)


