import re
from datetime import datetime
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import tool

wiki = WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=1500)

@tool
def search_tool(query: str) -> str:
    """Search the web and recent news for up-to-date information."""
    results = []
    try:
        wiki_result = wiki.run(query)
        if wiki_result and "No good Wikipedia Search Result was found" not in wiki_result:
            results.append(f"[Wikipedia]\n{wiki_result}")
    except Exception:
        pass
    if not results:
        return f"No results found for '{query}'."
    return "\n\n".join(results)

@tool
def get_current_date() -> str:
    """Get today's current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def calculator_tool(expression: str) -> str:
    """Evaluate a basic math expression like '(15 * 4) + 10'."""
    if not re.fullmatch(r"[0-9+\-*/().%\s]+", expression):
        return "Error: Only numbers and basic math operators (+, -, *, /, %, **) are allowed."
    try:
        result = str(eval(expression, {"__builtins__": None}, {}))
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {e}"