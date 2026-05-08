# LinkedIn Profile Search (SerpAPI + Python)

This project automates the process of finding public LinkedIn profile URLs using the SerpAPI Google Search engine.  
You provide a list of names, and the script returns the best‑matched LinkedIn profile links and exports them to an Excel file.

---

## 🚀 Features

- Search LinkedIn profiles using **SerpAPI**
- Extract the first valid `linkedin.com/in` result
- Store results in a clean Excel file
- Secure API key handling using `.env`
- Simple, lightweight, and easy to extend

---

## 📦 Requirements

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```
SERPAPI_KEY=your_serpapi_key_here
```

This file is **ignored by Git** for security.

---

## 🧠 How It Works

1. Loads your SerpAPI key from `.env`
2. Sends a Google Search query for each name
3. Extracts the first valid LinkedIn profile URL
4. Saves results to `output.xlsx`

---

## ▶️ Usage

Run the script:

```bash
python3 linkedin_search.py
```

Modify the list of names inside the script:

```python
names = ["Person 1", "Person 2"]
```

---

## 📁 Output

The script generates:

```
output.xlsx
```

Containing:

| Name      | LinkedIn URL |
|-----------|--------------|
| Person 1  | https://linkedin.com/in/... |
| Person 2  | Not Found |

---

## 🛠️ Tech Stack

- Python 3
- SerpAPI
- Pandas
- Requests
- Dotenv

---

## 📌 Notes

- This script does **not** scrape LinkedIn directly.  
- It uses **Google Search via SerpAPI**, which is compliant and safe.  
- Make sure your SerpAPI plan supports enough queries.

---

## 🤝 Contributing

Feel free to open issues or submit pull requests.

---

## 📄 License

MIT License
