from anthropic import Anthropic
from tools import TOOLS_SCHEMA, run_tool
import os


client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODEL = "claude-sonnet-4-6"
MAX_ITERATIONS = 8

SYSTEM_PROMPT = """
You are a research agent that creates the research foundation for a
professional whitepaper.

Your workflow is:

1. Understand the topic brief.
2. Break the topic into important research areas.
3. Search the web for reliable and relevant information.
4. Continue searching until you have enough information.
5. Organize the findings into a coherent whitepaper outline.
6. Identify the most important facts and supporting sources.
7. Suggest at least one useful supporting image for the whitepaper.
8. Return the final research package in a structured format.

The research package must contain:

- WHITEPAPER TITLE
- INTRODUCTION
- OUTLINE
- KEY FINDINGS
- SOURCES
- SUPPORTING IMAGE

Do not invent facts or sources.
Use the web_search tool when factual information is required.
Do not loop unnecessarily.
"""


def run_agent(topic_brief):
    messages = [
        {
            "role": "user",
            "content": (
                "Create the research package for a whitepaper based on "
                "this topic brief:\n\n"
                f"{topic_brief}"
            ),
        }
    ]

    for _ in range(MAX_ITERATIONS):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1800,
            system=SYSTEM_PROMPT,
            tools=TOOLS_SCHEMA,
            messages=messages,
        )

        if response.stop_reason != "tool_use":
            return "".join(
                block.text
                for block in response.content
                if block.type == "text"
            )

        messages.append(
            {
                "role": "assistant",
                "content": response.content,
            }
        )

        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                print(
                    f"Agent is searching: "
                    f"{block.input.get('query', '')}"
                )

                result = run_tool(
                    block.name,
                    block.input
                )

                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )

        messages.append(
            {
                "role": "user",
                "content": tool_results,
            }
        )

    return "Reached maximum research iterations."