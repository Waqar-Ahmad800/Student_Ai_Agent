class AiAgent:
    def __init__(self,name):
        self.name=name
    
    def respond(self, user_query):

      user_query = user_query.strip().lower()

      if user_query == "hello":
        return "Hello! Welcome to Waqar AI. How can I help you today?"

      elif user_query == "what is your name":
        return f"My name is {self.name}."

      elif user_query == "what is ai":
        return "AI stands for Artificial Intelligence. It enables machines to perform tasks that normally require human intelligence."
      elif user_query== "how are you":
         return "I am doing great! Thanks for asking."
      elif user_query== "help":
         return "You can ask me about name, Ai or greetings."

      else:
        return "Sorry, I don't understand your question. Please try another question."
