# Python API Integration: First Steps

## Introduction

An API (Application Programming Interface) lets one program request information or services from another program.

This guide uses Python's built-in tools to make a simple HTTP request to [JSONPlaceholder](https://jsonplaceholder.typicode.com/), a public demo API. The example retrieves a sample post and displays selected fields.

No API key or extra Python package is required.

## 1. What Is an HTTP Request?

An HTTP request is a message sent to a server.

A common request method is:

- **GET:** Ask a server to return information.

Other methods, such as POST, PUT, PATCH, and DELETE, are used for different kinds of operations. This beginner example only uses GET.

## 2. Run the Example

Make sure Python is installed, then download the OpenAgentHub repository:

```bash
git clone https://github.com/diversfn/openagenthub.git
cd openagenthub
```

Run the example from the project folder:

```bash
python examples/api_integration.py
```

The program requests this sample endpoint:

```text
https://jsonplaceholder.typicode.com/posts/1
```

If the request succeeds, it displays the post's ID, title, and body.

## 3. How the Code Works

### Send the Request

Python's built-in `urllib.request` module sends an HTTP GET request. The example sets a timeout so it does not wait indefinitely for a response.

### Read the Response

The server returns JSON data. JSON is a common text format for exchanging structured information between applications.

Python's `json` module converts that response into Python data.

### Validate the Data

The `parse_post` function checks that the response contains an integer ID and non-empty title and body strings.

Never assume that an API response always contains the fields your program expects.

### Handle Errors

The example handles common problems, including connection failures, HTTP errors, timeouts, and invalid JSON.

## 4. What Is an API Endpoint?

An endpoint is a specific URL where an API provides a resource or operation.

For example:

- `/posts/1` requests a sample post.
- `/posts/2` requests another sample post.

Different APIs use different endpoints and response formats. Always read the API provider's documentation before building an integration.

## 5. API Keys and Private Information

Some APIs require an API key or another form of authentication. Keep secret keys out of public source code and GitHub repositories. Use environment variables or a secure secrets manager when a project needs credentials.

Only send information that is necessary for the request, and understand the API provider's privacy and usage policies.

## 6. How APIs Fit into AI Agents

An AI agent can use an API as one of its tools.

A typical workflow might be:

1. The user asks for information.
2. The agent determines whether an API can help.
3. The application sends a request to the appropriate endpoint.
4. The application validates the response.
5. The agent uses the returned information to prepare an answer.

The application should control which endpoints and operations are allowed. Requests that change data or affect other people should have suitable checks and user approval.

## Important Limitations

- JSONPlaceholder is a demonstration service, not a source of real personal or current information.
- The example requires an internet connection.
- The API may be temporarily unavailable.
- A successful HTTP response does not automatically mean the returned data is accurate or suitable for every purpose.

## Conclusion

This example introduces the basic steps of API integration: sending a request, receiving JSON, validating fields, and handling errors. These are useful building blocks for applications and AI agents that need to work with external services.
