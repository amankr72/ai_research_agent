from tavily import TavilyClient
import os

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

TOOLS_SCHEMA = [
    {
        "name": "web_search",
        "description": (
            "Search the web for reliable information about the topic. "
            "Return useful facts, explanations, sources, and supporting "
            "information for a research whitepaper."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The research query to search for."
                }
            },
            "required": ["query"],
        },
    }
]


def web_search(query):
    results = tavily.search(
        query=query,
        max_results=5
    )

    return "\n\n".join(
        f"TITLE: {r['title']}\n"
        f"CONTENT: {r['content'][:800]}\n"
        f"SOURCE: {r['url']}"
        for r in results["results"]
    )


def run_tool(name, tool_input):
    if name == "web_search":
        return web_search(tool_input["query"])

    return f"Unknown tool: {name}"