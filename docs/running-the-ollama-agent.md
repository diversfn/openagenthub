# Running the OpenAgentHub Ollama Agent

## Introduction

This guide explains how to run the local AI assistant included in OpenAgentHub.

The example uses Ollama to connect a Python application to a locally running language model.

## 1. Install Ollama

Download and install Ollama from its official website:

https://ollama.com/download

Ollama allows you to run supported AI models locally on your computer.

## 2. Download the AI Model

Open your terminal or Command Prompt and run:

```bash
ollama pull qwen2.5-coder:7b
```

This downloads the model used by the example.

The download may take some time depending on your internet connection.

## 3. Make Sure Ollama Is Running

Ollama normally runs in the background after installation.

You can check whether the model is available by running:

```bash
ollama list
```

You should see `qwen2.5-coder:7b` in the list.

## 4. Download OpenAgentHub

Clone the repository:

```bash
git clone https://github.com/diversfn/openagenthub.git
```

Move into the project directory:

```bash
cd openagenthub
```

Alternatively, download the repository as a ZIP file from GitHub.

## 5. Run the Python Example

Make sure Python is installed.

From the repository's main directory, run:

```bash
python examples/ollama_agent.py
```

The assistant should start and display:

```text
OpenAgentHub Local AI Assistant
Type 'exit' to quit or 'clear' to reset the conversation.
```

You can now enter messages and receive responses from your local model.

## 6. Troubleshooting

### Ollama connection error

Make sure Ollama is installed and running.

You can also check whether the local Ollama API is available at:

`http://localhost:11434`

### Model not found

Make sure you downloaded the correct model:

```bash
ollama pull qwen2.5-coder:7b
```

### Python command not recognized

Make sure Python is installed and available in your system PATH.

### Slow responses

Local model performance depends on your computer's hardware, available memory, and model size.

## Conclusion

You have now learned how to connect a Python application to a locally running language model using Ollama.

This example provides a starting point for exploring local AI development and more advanced agent functionality.

## Testing the Assistant

After starting the assistant, try asking it a question:

```text
You: Hi
```

You can also test whether it remembers earlier messages during the same session:

```text
You: My favorite color is blue.
You: What is my favorite color?
```

The assistant should use the conversation history to answer the second question.

To reset the conversation, type:

```text
clear
```

The assistant will clear the current conversation history and start fresh without restarting the program.

To exit the assistant, type:

```text
exit
```

**Note:** Conversation history is kept during the current session. It is not permanently saved after the program closes.

## Common Problems

### Ollama is not running

Make sure the Ollama application is open before starting the assistant.

### Model not found

Run this command to download the required model:

```bash
ollama pull qwen2.5-coder:7b
```

### Could not connect to Ollama

Make sure Ollama is running and available at:

`http://localhost:11434`

### The assistant responds slowly

Larger AI models require more computer resources. Response speed depends on your hardware and available memory.
