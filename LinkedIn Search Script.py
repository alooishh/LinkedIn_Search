import requests
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

def search_linkedin_profile(name, api_key):
    params = {
        "engine": "google",
        "q": f"{name} site:linkedin.com/in",
        "api_key": api_key
    }
    response = requests.get("https://serpapi.com/search", params=params)
    data = response.json()
    
    for result in data.get("organic_results", []):
        link = result.get("link", "")
        if "linkedin.com/in" in link:
            return link
    return "Not Found"

# Read API key from .env
api_key = os.getenv("SERPAPI_KEY")

# Input names
names = ["Person 1", "Person 2"]

# Search and store results
results = [{"Name": name, "LinkedIn URL": search_linkedin_profile(name, api_key)} for name in names]

# Save to Excel
df = pd.DataFrame(results)
output_path = "output.xlsx"
df.to_excel(output_path, index=False)