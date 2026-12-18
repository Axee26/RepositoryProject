import os
import sys

from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the project root

app_name = os.getenv("APP_NAME")
api_key = os.getenv("API_KEY")

missing = []
if not app_name:
    missing.append("APP_NAME")
if not api_key:
    missing.append("API_KEY")

if missing:
    sys.exit(
        "Error: missing or empty environment variable(s): "
        + ", ".join(missing)
        + ". Copy .env.example to .env and fill in the values."
    )

print(f"Application: {app_name}")
print(f"API_KEY loaded: {bool(api_key)}")