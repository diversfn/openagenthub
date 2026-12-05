# Understanding AI Agent Memory

## Introduction

AI agent memory is the way an agent uses information from earlier interactions or stored sources to make later responses more useful.

A language model does not automatically remember every conversation forever. Memory usually comes from the application that connects the model to conversation history or stored information.

## 1. Why Memory Matters

Without memory, an assistant may treat every message as a new conversation. With memory, it can use relevant information from earlier interactions.

For example, a study assistant might remember that a user is learning Python. When the user asks a follow-up question, the assistant can adjust its explanation to that level.

Memory should only be used when it is relevant to the current task.

## 2. Common Types of Agent Memory

### Short-Term Memory

Short-term memory is information kept during the current task or conversation.

A common approach is to send recent messages along with each request to the language model. This gives the model context about what has already been discussed.

Conversation history can become large, so applications often limit how many messages they include.

### Long-Term Memory

Long-term memory stores selected information so it can be used in future sessions.

An application might save user preferences, project details, or important facts in a database. The application can retrieve relevant information when needed.

Long-term memory requires storage outside the model itself. The model does not simply retain information because it appeared in an earlier prompt.

### External Knowledge and Retrieval

Agents can also retrieve information from documents, databases, or other knowledge sources.

This is related to retrieval-augmented generation (RAG). Retrieved information provides context for a response, but it is not necessarily a personal memory about the user.

Read the [RAG guide](what-is-retrieval-augmented-generation.md) to learn more.

## 3. A Basic Memory Workflow

A memory-enabled application might follow these steps:

1. Receive a new user message.
2. Identify information relevant to the current task.
3. Retrieve useful conversation history or saved information.
4. Add that context to the model's request.
5. Generate a response.
6. Optionally save useful new information, following the application's rules.

The application controls what is stored and what is retrieved.

## 4. Example: Conversation History in Python

A simple application can keep short-term memory in a Python list:

```python
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

messages.append({
    "role": "user",
    "content": "My favorite color is blue."
})

messages.append({
    "role": "assistant",
    "content": "Got it. Your favorite color is blue."
})

# The conversation history can be sent with the next model request.
```

When the next message is sent, the application includes the earlier messages. This allows the model to use the previous context.

This example keeps information only in program memory. When the program closes, the list is lost unless the application saves it somewhere.

## 5. Memory Design Considerations

Memory can make an agent more useful, but it introduces important responsibilities:

- **Privacy:** Store only information that is needed and appropriate.
- **User control:** Make it clear what is saved and provide a way to review or delete it.
- **Accuracy:** Saved information can be outdated or incorrect, so it should be checked when appropriate.
- **Relevance:** Retrieve only information that helps with the current request.
- **Security:** Protect stored data and avoid treating untrusted retrieved content as instructions.
- **Limits:** Keep context within the model's available context window.

## Conclusion

AI agent memory is usually implemented by the surrounding application through conversation history, databases, or retrieval systems.

Understanding these approaches helps developers build agents that maintain useful context while respecting privacy, accuracy, and user control.
