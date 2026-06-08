from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

# 1. Initialize the chatbot
bot = ChatBot('InternBot')

# 2. Provide a sample conversation script
conversation = [
    "Hello",
    "Hi there! How can I help you today?",
    "What project is this?",
    "This is an AI chatbot built using the ChatterBot library!",
    "That is cool",
    "Thank you! I am learning more every day."
]

# 3. Train the bot
trainer = ListTrainer(bot)
trainer.train(conversation)

# 4. Start talking
print("\n🤖 InternBot is ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        print("Bot: Goodbye!")
        break
        
    response = bot.get_response(user_input)
    print(f"Bot: {response}")