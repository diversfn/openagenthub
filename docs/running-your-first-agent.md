# Running Your First Agent

This guide explains how to run the simple Python agent example included in OpenAgentHub.

## Requirements

You need:

- A computer running Windows, macOS, or Linux.
- Python 3 installed.
- A copy of the OpenAgentHub repository.

No API key or paid AI subscription is required.

## Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Follow the installation instructions for your operating system.

## Step 2: Get the Project

Clone the repository using:

```bash
git clone https://github.com/diversfn/openagenthub.git
```

Enter the project folder:

```bash
cd openagenthub
```

Alternatively, download the repository as a ZIP file from GitHub.

## Step 3: Run the Example

Execute:

```bash
python examples/simple-agent.py
```

On some systems, you may need:

```bash
python3 examples/simple-agent.py
```

## Step 4: Understand the Output

The example runs two calculations:

- 10 + 5
- 8 × 4

The agent identifies the requested operation, selects its calculator tool, and returns the result.

Expected output:

```text
Agent received task: calculate: 10 add 5
Agent result: 15.0
Agent received task: calculate: 8 multiply 4
Agent result: 32.0
```

## How It Works

The example contains two main functions:

**calculator():** Performs a supported mathematical operation.

**simple_agent():** Interprets a task and decides whether to use the calculator tool.

This is a simple educational demonstration of tool selection. It does not use a large language model.

## Troubleshooting

**Python is not recognized**

Make sure Python is installed and available in your system PATH.

**File not found**

Check that you are inside the OpenAgentHub project directory.

**Unsupported operation**

The example currently supports addition, subtraction, and multiplication.

## What's Next?

Future OpenAgentHub examples will explore:

- AI-powered agents using language models.
- Tool calling and API integrations.
- Agent memory and planning.
- Local AI models.

---

**OpenAgentHub | Practical AI Agent Education**
