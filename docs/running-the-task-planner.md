# Running the OpenAgentHub Task Planner

## Introduction

This example uses a local language model through Ollama to turn a goal into an ordered list of suggested steps.

It demonstrates a simple planning workflow:

1. The user describes a goal.
2. The model proposes steps in JSON format.
3. Python parses and validates the response.
4. The program displays the plan for the user to review.

The program only suggests steps. It does not execute them or make changes on the user's behalf.

## 1. Install Ollama and Download the Model

Install Ollama from its official website:

https://ollama.com/download

Then open Command Prompt or a terminal and run:

```bash
ollama pull qwen2.5:7b
```

Make sure Ollama is running before starting the example.

## 2. Get OpenAgentHub

If you have not already downloaded the repository, clone it:

```bash
git clone https://github.com/diversfn/openagenthub.git
cd openagenthub
```

If you already have the project, open its main folder in your terminal.

## 3. Run the Planner

Run:

```bash
python examples/task_planner.py
```

Enter a goal when prompted. For example:

```text
Your goal: Organize a weekend study schedule for three school subjects
```

The model should return a numbered list of suggested steps.

Type `exit` to close the program.

## 4. How It Works

### Asking the Model for a Plan

The Python program sends the goal and instructions to Ollama's local chat API. It requests a JSON response with a `steps` list.

### Validating the Response

The program checks that the response is valid JSON and contains between one and ten non-empty text steps. This helps prevent malformed model output from being displayed as a usable plan.

Validation does not guarantee that the plan itself is correct or appropriate. Review the suggestions before using them.

### Displaying the Plan

The program numbers the steps and displays them in order. A person remains responsible for deciding whether the plan makes sense and what to do next.

## 5. Troubleshooting

### Could not connect to Ollama

Make sure Ollama is installed and running. Its local API normally uses:

`http://localhost:11434`

### Model not found

Download the model:

```bash
ollama pull qwen2.5:7b
```

### The response is invalid

Model output can vary. Try describing the goal more clearly or running the request again.

### Python command not recognized

Install Python and make sure it is available in your system PATH.

## Important Limitations

- The model may suggest incomplete, inaccurate, or impractical steps.
- JSON validation checks the response structure, not the quality of the plan.
- The example does not perform the suggested tasks.
- Do not enter private or sensitive information into prompts unless you understand how your local setup handles it.

## Conclusion

This project demonstrates how an AI application can convert a goal into a structured plan, validate the model's response, and present the result for human review. It is a starting point for more advanced planning agents.
