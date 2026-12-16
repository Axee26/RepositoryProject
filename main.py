print (" Hello Everyone")

import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the project root

database_url = os.getenv("DATABASE_URL")
api_key = os.getenv("OPENAI_API_KEY")
debug= os.getenv("DEBUG")

print("Connecting to:", database_url)
print("openAI API Key:", api_key is not None)
print("Debug Mode:", debug)
