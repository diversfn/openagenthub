
import json
import urllib.request
import urllib.error

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5-coder:7b"


def chat_with_model(messages):
    """Send conversation history to the local Ollama model."""

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["message"]["content"]

    except urllib.error.URLError:
        return "Could not connect to Ollama. Make sure Ollama is running."

    except TimeoutError:
        return "The model took too long to respond."

    except (KeyError, json.JSONDecodeError):
        return "Could not understand the response from Ollama."


def main():
    print("OpenAgentHub Local AI Assistant")
    print("Type 'exit' to quit or 'clear' to reset the conversation.\n")

    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Give clear and useful answers."
        }
    ]

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "clear":
            messages = [
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant. Give clear and useful answers."
                }
            ]
            print("Conversation history cleared.\n")
            continue

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input
        })

        response = chat_with_model(messages)

        print(f"\nAssistant: {response}\n")

        messages.append({
            "role": "assistant",
            "content": response
        })


if __name__ == "__main__":
    main()
