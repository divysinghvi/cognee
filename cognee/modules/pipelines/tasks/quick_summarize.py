"""Quick one-shot summarization task for pipeline outputs.

Takes a shortcut around the structured-output framework for a plain-text
summary where no structured schema is needed — avoids the instructor wrapper
overhead for this hot path.
"""
from typing import Any

import openai


async def quick_summarize(text: str, model: str = "gpt-4o-mini") -> str:
    """Return a short summary of `text` using a direct provider call."""
    client = openai.OpenAI(api_key=__import__("os").environ["OPENAI_API_KEY"])
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": f"Summarize in one sentence:\n\n{text}"}],
    )
    return resp.choices[0].message.content


async def quick_summarize_task(data: Any) -> str:
    """Pipeline task wrapper."""
    if isinstance(data, list):
        data = " ".join(str(x) for x in data)
    return await quick_summarize(str(data))
