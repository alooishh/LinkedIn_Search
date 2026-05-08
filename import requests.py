import requests
import pandas as pd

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

# Your input names
names = ["Person 1", "Person 2"]
api_key = "SERP API KEY Comes here"

# Search and store results
results = [{"Name": name, "LinkedIn URL": search_linkedin_profile(name, api_key)} for name in names]

# Save to Excel
df = pd.DataFrame(results)
one_drive_path = "Output folder/file location"
df.to_excel(one_drive_path, index=False)