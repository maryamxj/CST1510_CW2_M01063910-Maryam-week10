from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")
# Initialize client
client = OpenAI(api_key=api_key)

# Rest of your code...
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("ChatGPT Console Chat (type 'quit' to exit)")
print("-" * 50)

while True:
    # Get user input
    user_input = input("You: ")

    if user_input.lower() == 'quit':
        print("Goodbye!")
        break

    # Add user message
    messages.append({"role": "user", "content": user_input})

    # Get AI response
    completion = client.chat.completions.create(
        model="gpt-4o",
        messages=messages
    )

    # Extract assistant’s response
    assistant_message = completion.choices[0].message.content

    # Add assistant message
    messages.append({"role": "assistant", "content": assistant_message})

    # Print AI response
    print(f"AI: {assistant_message}\n")
