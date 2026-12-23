
from agent import AiAgent

# Create AI Agent object
my_agent = AiAgent("Waqar AI")

print("Welcome to My AI Agent!")

while True:
    user_query = input("Ask your question: ")

    if user_query.lower() == "exit":
        print("Goodbye!")
        break

    respond = my_agent.respond(user_query)

    print("AI Agent:", respond)
