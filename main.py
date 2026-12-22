import json
import os
import re
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, get_current_date, calculator_tool

load_dotenv()

class AgentResponse(BaseModel):
    answer: str
    sources: list[str]
    tools_used: list[str]

llm = ChatOpenAI(
    base_url=os.getenv("OPENAI_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY"),
    model=os.getenv("OPENAI_MODEL"),
    temperature=0,
)

tools = [search_tool, get_current_date, calculator_tool]
parser = PydanticOutputParser(pydantic_object=AgentResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a helpful AI assistant. Use tools when needed for dates, searches, or math.
            Return ONLY flat JSON: {{"answer": "...", "sources": [], "tools_used": []}}
            {format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools,
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=False)
query = input("Hi, How can I help you? ")
raw_response = agent_executor.invoke({"query": query})

try:
    output_text = raw_response.get("output", "")
    print(output_text)
    data = json.loads(output_text)
    if "properties" in data and isinstance(data["properties"], dict):
        data = data["properties"]

    structured_response = AgentResponse.model_validate(data)
    print(structured_response)

    print("\nAnswer:", structured_response.answer)

except Exception as e:
    print("Error parsing response:", e, "\nRaw Response -", raw_response)
