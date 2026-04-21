"""Query planner: uses an LLM to reason about what to search for."""

from ollama import Client


def plan_search(query: str, model: str = "llama3.1", host: str = "http://localhost:11434") -> list[str]:
    """Send user query to LLM and return a list of search terms or URLs."""
    client = Client(host=host)
    prompt = (
        "You are a search planner. Given a user query, return a JSON array of search terms or URLs "
        "that would help answer it. Return ONLY the JSON array, no explanation.\n\n"
        f"Query: {query}"
    )
    response = client.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    import json
    content = response.message.content.strip()
    return json.loads(content)
