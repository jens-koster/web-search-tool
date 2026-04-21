"""Extractor: uses a local LLM to extract focused context from raw web content."""

from ollama import Client


def extract_context(query: str, raw_content: str, model: str = "llama3.1", host: str = "http://localhost:11434", max_chars: int = 8000) -> str:
    """Extract relevant context from raw web content given the original query."""
    client = Client(host=host)
    truncated = raw_content[:max_chars]
    prompt = (
        f"Given this user query:\n{query}\n\n"
        f"Extract only the relevant information from the following web content. "
        f"Be concise. Discard irrelevant content.\n\n{truncated}"
    )
    response = client.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.message.content.strip()
