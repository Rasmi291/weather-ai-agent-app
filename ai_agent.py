from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from weather import get_weather
import os

load_dotenv()

# LLM setup
llm = ChatOpenAI(
    model="openai/gpt-4.1-mini",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    max_tokens=300
)

# Weather tool
@tool
def weather_tool(city: str):
    """Get weather information for any city."""
    return get_weather(city)

# Bind tool
llm_with_tools = llm.bind_tools([weather_tool])


def ask_weather_agent(query: str):

    response = llm_with_tools.invoke([
        HumanMessage(content=query)
    ])

    if response.tool_calls:

        tool_call = response.tool_calls[0]

        city = tool_call["args"]["city"]

        weather_result = weather_tool.invoke(city)

        final_response = llm.invoke(f"""
        Weather data:
        {weather_result}

        Based on this weather data:
        - give clothing advice
        - tell if umbrella is needed
        - suggest outdoor activities
        - give short travel advice if needed

        Keep response natural and user-friendly.
        """)

        return final_response.content

    return response.content