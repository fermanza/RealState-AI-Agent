from dotenv import load_dotenv

load_dotenv()

from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from app.prompts import SYSTEM_PROMPT
from app.memory.checkpoint import memory
from app.tools.property_tools import search_properties
from app.tools.mortgage_tools import calculate_mortgage


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


agent = create_react_agent(
    llm,
    tools=[
        search_properties,
        calculate_mortgage
    ],
    prompt=SYSTEM_PROMPT,
    checkpointer=memory
)