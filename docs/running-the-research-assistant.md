# Running the OpenAgentHub Research Assistant

## Introduction

The research assistant combines two services:

- **Wikipedia's public API** retrieves introductory information about matching pages.
- **Ollama** runs a local language model that summarizes the retrieved extracts.

The program displays links to the pages it used so you can check the original material.

This is a beginner demonstration, not a substitute for careful research. A generated summary can contain mistakes.

## 1. Install Ollama

Install Ollama from its official website:

https://ollama.com/download

Open Command Prompt or a terminal and download the model:

```bash
ollama pull qwen2.5:7b
```

Make sure Ollama is running before using the program.

## 2. Download OpenAgentHub

If you have not already downloaded the project:

```bash
git clone https://github.com/diversfn/openagenthub.git
cd openagenthub
```

If you already have the repository, open its main folder in a terminal.

## 3. Run the Research Assistant

Run:

```bash
python examples/research_assistant.py
```

Enter a research question, such as:

```text
Research question: How do solar panels generate electricity?
```

The program searches Wikipedia, retrieves up to three page introductions, and asks the local model to summarize the retrieved text.

Type `exit` to close the program.

## 4. How It Works

1. **Search:** Python sends a read-only search request to Wikipedia's API.
2. **Retrieve:** The program requests introductory extracts for selected pages.
3. **Validate:** Python checks the response structure and keeps usable text.
4. **Summarize:** The local Ollama model receives the question and retrieved extracts.
5. **Show sources:** The program prints page links so the user can review the original material.

The assistant does not edit Wikipedia or perform actions on external accounts.

## 5. Requirements

- Python 3.9 or newer.
- Ollama installed and running.
- The `qwen2.5:7b` model downloaded.
- An internet connection to access Wikipedia.

The Python example uses only standard-library modules; no additional Python packages are required.

## 6. Troubleshooting

### Could not connect to the research API

Check your internet connection and try again later. The public API may be temporarily unavailable.

### Could not connect to Ollama

Make sure Ollama is running and that the model is installed:

```bash
ollama list
```

### The summary is incomplete or incorrect

The model can misunderstand or omit details from the retrieved extracts. Open the listed source pages and verify important claims independently.

## Limitations and Responsible Use

- Search results and page extracts come from Wikipedia and may be incomplete or out of date.
- Only a small number of page introductions are retrieved; this is not an exhaustive literature search.
- The local model can make mistakes even when given source text.
- Source links identify the pages supplied to the model, but they do not prove that every generated statement is supported by those pages.
- Do not submit private or sensitive information as a research query.
- Respect the API provider's usage policies and avoid excessive requests.

## Conclusion

This project demonstrates a basic retrieval-and-summary workflow: an application retrieves information from an external API, supplies that information to a local language model, and displays source links for human review.
