import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Print the value of the API key
print("OPENAI_API_KEY:", os.getenv("OPENAI_API_KEY"))
