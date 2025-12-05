import os
from dotenv import load_dotenv
import requests

# Load .env file
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("ERROR: API key not found. Check your .env file.")
else:
    print("API key loaded successfully!")

# Optional: make a small test request
url = "https://api.openai.com/v1/models"
headers = {"Authorization": f"Bearer {api_key}"}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    print("API request successful!")
    models = response.json().get("data", [])
    print(f"Available models: {[m['id'] for m in models][:5]} ...")
else:
    print(f"API request failed: {response.status_code} - {response.text}")
