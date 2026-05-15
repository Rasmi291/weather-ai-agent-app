from ai_agent import ask_weather_agent

print("🌦 Weather AI Agent Started!")
print("Type 'exit' to stop.\n")

while True:

    query = input("Ask your weather question: ")

    if query.lower() == "exit":
        print("Goodbye!")
        break

    response = ask_weather_agent(query)

    print("\n🌤 AI Response:\n")
    print(response)

    print("\n" + "-"*50 + "\n")