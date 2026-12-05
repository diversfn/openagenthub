import json
import urllib.error
import urllib.request

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_post():
    """Request one example post from the JSONPlaceholder demo API."""

    request = urllib.request.Request(
        API_URL,
        headers={"Accept": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            if response.status != 200:
                raise RuntimeError(
                    f"The API returned HTTP status {response.status}."
                )
            return json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        raise RuntimeError(
            f"The API returned HTTP status {error.code}."
        ) from None
    except urllib.error.URLError:
        raise RuntimeError(
            "Could not connect to the API. Check your internet connection."
        ) from None
    except TimeoutError:
        raise RuntimeError("The API request timed out.") from None
    except json.JSONDecodeError:
        raise RuntimeError("The API returned invalid JSON.") from None


def parse_post(data):
    """Validate and format the fields expected from the demo API."""

    if not isinstance(data, dict):
        raise ValueError("The API response must be a JSON object.")

    post_id = data.get("id")
    title = data.get("title")
    body = data.get("body")

    if not isinstance(post_id, int):
        raise ValueError("The post ID is missing or invalid.")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("The post title is missing or invalid.")

    if not isinstance(body, str) or not body.strip():
        raise ValueError("The post body is missing or invalid.")

    return {
        "id": post_id,
        "title": title.strip(),
        "body": body.strip()
    }


def main():
    print("OpenAgentHub API Integration Example")
    print("Requesting a sample post from JSONPlaceholder...\n")

    try:
        post = parse_post(fetch_post())
    except (RuntimeError, ValueError) as error:
        print(f"Request failed: {error}")
        return

    print(f"Post ID: {post['id']}")
    print(f"Title: {post['title']}")
    print(f"Body: {post['body']}")


if __name__ == "__main__":
    main()
