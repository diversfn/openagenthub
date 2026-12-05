# Running the OpenAgentHub Tool-Using Ollama Agent

## Introduction

This guide explains how to run the tool-using AI assistant included in OpenAgentHub.

The example uses Ollama to connect a Python application to a local language model. The model can request a calculator tool, the Python application runs the calculation, and the result is sent back to the model.

## 1. Install Ollama

Download and install Ollama from its official website:

https://ollama.com/download

Ollama allows you to run supported AI models locally on your computer.

## 2. Download the Model

Open Command Prompt or a terminal and run:

```bash
ollama pull qwen2.5:7b
```

This example uses `qwen2.5:7b` because the tool-calling behavior of `qwen2.5-coder:7b` may be unreliable in some Ollama setups.

The download may take some time depending on your internet connection.

## 3. Make Sure Ollama Is Running

Ollama normally runs in the background after installation.

Check that the model is available:

```bash
ollama list
```

You should see `qwen2.5:7b` in the list.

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
You can ask it to calculate expressions.
Type 'exit' to quit or 'clear' to reset the conversation.
```

## 6. Try the Calculator Tool

Ask the assistant to calculate something, for example:

```text
You: What is 125 multiplied by 8?
```

When the model requests the calculator, the Python application runs the calculation and sends the result back to the model.

The calculator supports basic arithmetic, including addition, subtraction, multiplication, division, powers, and parentheses. It does not run arbitrary Python code.

Tool calling depends on the model and its chat template. If the model answers a calculation without requesting the tool, it may not have made a tool call.

## 7. Conversation Commands

To reset the conversation, type:

```text
clear
```

The assistant clears the current conversation history without restarting the program.

To exit, type:

```text
exit
```

Conversation history is kept during the current session. It is not permanently saved after the program closes.

## Troubleshooting

### Ollama connection error

Make sure Ollama is installed and running. Its local API normally uses:

`http://localhost:11434`

### Model not found

Run:

```bash
ollama pull qwen2.5:7b
```

### The assistant does not use the calculator

Check that you are running the expected model:

```bash
ollama list
```

The model must support tool calling. Some model versions may respond to a math question without returning a structured tool call.

### Python command not recognized

Make sure Python is installed and available in your system PATH.

### Slow responses

Local model performance depends on your computer's hardware, available memory, and model size.

## Conclusion

This example demonstrates a basic tool-calling workflow: the model requests a tool, the application executes it, and the result is returned to the model. It is a starting point for learning how AI agents can interact with tools.
