from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def extract_city(user_query):

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": f"""
                Extract only the city name from this sentence.

                Sentence: {user_query}

                Return ONLY the city name.
                If no city is found, return NONE.
                """
            }
        ]
    )

    city = response.choices[0].message.content.strip()

    if city.upper() == "NONE":
        return None

    return city


def ask_llm(weather_data, city):

    prompt = f"""
You are an advanced AI Weather Intelligence Assistant.

Analyze the following live weather data carefully and provide a detailed human-friendly weather intelligence report.

City: {city}

Weather Data:
- Temperature: {weather_data['temp']}°C
- Condition: {weather_data['condition']}

Your response should include:

1. Overall weather summary
2. Feels-like comfort level
3. Umbrella recommendation
4. Clothing recommendation
5. Travel safety advice
6. Outdoor activity suitability
7. Health precautions
8. Hydration recommendation
9. Best time to go outside
10. Mood/environment description
11. Risk alerts if any
12. One smart lifestyle tip based on weather

Make the response conversational, intelligent, and practical.
"""

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content