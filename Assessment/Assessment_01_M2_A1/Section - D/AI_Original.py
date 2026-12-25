import requests
import json
from pathlib import Path

def calculate_fee(amount):
    if amount <= 200:
        return amount * 0.10
    elif amount <= 500:
        return amount * 0.15
    return amount * 0.20

try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"_limit": 5}, timeout=10)
    if response.status_code != 200:
        print("API error:", response.status_code)
    else:
        records = response.json()
        for record in records:
            print(record["id"], record["title"])
        amounts = [100, 200, 250, 500, 600, 800]
        commissions = list(map(lambda amount: calculate_fee(amount), amounts))
        for amount, commission in zip(amounts, commissions):
            print(amount, commission)
        path = Path("data/processed/records.json")
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=2)
except (requests.RequestException, ValueError, OSError) as error:
    print("Operation failed:", error)
