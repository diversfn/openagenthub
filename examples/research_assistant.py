import json
import urllib.error
import urllib.parse
import urllib.request

WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"
USER_AGENT = "OpenAgentHubResearchAssistant/1.0 (educational example)"


def request_json(url):
    """Request JSON from an API and handle common connection errors."""

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": USER_AGENT
        }
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        raise RuntimeError(
            f"The API returned HTTP status {error.code}."
        ) from None
    except urllib.error.URLError:
        raise RuntimeError(
            "Could not connect to the research API. Check your internet connection."
        ) from None
    except TimeoutError:
        raise RuntimeError("The API request timed out.") from None
    except json.JSONDecodeError:
        raise RuntimeError("The API returned invalid JSON.") from None


def parse_search_results(data, limit=3):
    """Validate Wikipedia search results and keep a small number of matches."""

    if not isinstance(data, dict):
        raise ValueError("The search response must be a JSON object.")

    query = data.get("query")
    if not isinstance(query, dict):
        raise ValueError("The search response must contain a query object.")

    results = query.get("search")
    if not isinstance(results, list):
        raise ValueError("The search response did not contain results.")

    matches = []
    for item in results[:limit]:
        if not isinstance(item, dict):
            continue

        title = item.get("title")
        page_id = item.get("pageid")

        if isinstance(title, str) and title.strip() and isinstance(page_id, int):
            matches.append({"title": title.strip(), "pageid": page_id})

    return matches


def search_wikipedia(query):
    """Search Wikipedia for a few pages related to the user's question."""

    parameters = urllib.parse.urlencode({
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": 3,
        "format": "json"
    })
    data = request_json(f"{WIKIPEDIA_API}?{parameters}")
    return parse_search_results(data)


def parse_page_summaries(data, search_results):
    """Match returned page extracts to the original search result order."""

    if not isinstance(data, dict):
        raise ValueError("The page response must be a JSON object.")

    query = data.get("query")
    if not isinstance(query, dict):
        raise ValueError("The page response must contain a query object.")

    pages = query.get("pages")
    if not isinstance(pages, dict):
        raise ValueError("The page response did not contain page data.")

    summaries = []
    for result in search_results:
        page = pages.get(str(result["pageid"]), {})
        extract = page.get("extract") if isinstance(page, dict) else None

        if isinstance(extract, str) and extract.strip():
            title = result["title"]
            page_name = urllib.parse.quote(title.replace(" ", "_"), safe="()")
            summaries.append({
                "title": title,
                "extract": extract.strip(),
                "url": f"https://en.wikipedia.org/wiki/{page_name}"
            })

    return summaries


def fetch_page_summaries(search_results):
    """Retrieve introductory extracts for the selected Wikipedia pages."""

    if not search_results:
        return []

    page_ids = "|".join(str(item["pageid"]) for item in search_results)
    parameters = urllib.parse.urlencode({
        "action": "query",
        "pageids": page_ids,
        "prop": "extracts",
        "exintro": 1,
        "explaintext": 1,
        "exchars": 1200,
        "format": "json"
    })
    data = request_json(f"{WIKIPEDIA_API}?{parameters}")
    return parse_page_summaries(data, search_results)


def summarize_with_ollama(question, sources):
    """Ask the local model to summarize retrieved source extracts."""

    source_text = "\n\n".join(
        f"Source {number}: {source['title']}\n{source['extract']}"
        for number, source in enumerate(sources, start=1)
    )

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Answer the user's research question using only the supplied "
                    "source extracts. If the extracts do not answer the question, "
                    "say so. Do not invent facts or sources. Refer to evidence as "
                    "Source 1, Source 2, and so on. Keep the answer concise."
                )
            },
            {
                "role": "user",
                "content": f"Question: {question}\n\nSource extracts:\n{source_text}"
            }
        ],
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
            answer = result["message"]["content"]
            if not isinstance(answer, str) or not answer.strip():
                raise RuntimeError("The local model returned an empty answer.")
            return answer.strip()
    except urllib.error.URLError:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is running."
        ) from None
    except TimeoutError:
        raise RuntimeError("The local model took too long to respond.") from None
    except (KeyError, json.JSONDecodeError):
        raise RuntimeError("Ollama returned an unexpected response.") from None


def main():
    print("OpenAgentHub Research Assistant")
    print("Searches Wikipedia and summarizes results with a local Ollama model.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Research question: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        try:
            results = search_wikipedia(question)
            if not results:
                print("\nNo matching pages were found. Try another search.\n")
                continue

            sources = fetch_page_summaries(results)
            if not sources:
                print("\nNo page summaries were available for that search.\n")
                continue

            answer = summarize_with_ollama(question, sources)
        except (RuntimeError, ValueError) as error:
            print(f"\nResearch request failed: {error}\n")
            continue

        print(f"\nResearch summary:\n{answer}")
        print("\nSources:")
        for number, source in enumerate(sources, start=1):
            print(f"{number}. {source['title']}: {source['url']}")

        print("\nCheck the original sources before relying on the summary.\n")


if __name__ == "__main__":
    main()
