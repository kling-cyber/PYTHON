import math
import requests
from pathlib import Path
from record_manager import Order, save_records, load_records

def calculate_fee(amount):
    if amount <= 200:
        return amount * 0.10
    elif amount <= 500:
        return amount * 0.15
    return amount * 0.20

FILE = Path(__file__).resolve().parents[1] / "data/processed/records.json"

def number(prompt, convert, minimum=0):
    while True:
        try:
            value = convert(input(prompt))
            if not math.isfinite(value) or value < minimum:
                raise ValueError()
            return value
        except (ValueError, OverflowError):
            print("Enter a valid number.")

def fetch(records):
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"_limit": 10}, timeout=10)
        if response.status_code != 200:
            print("API error:", response.status_code)
            return
        for row in response.json():
            print(row["id"], row["title"])
            if not any(r.order_id == row["id"] for r in records):
                records.append(Order(row["id"], row["title"], 0))
    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        print("Fetch failed:", error)

def main():
    records = []
    while True:
        print("\n1. Fetch restaurants\n2. Add restaurant\n3. Commission\n4. Save and load\n5. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            fetch(records)
        elif choice == "2":
            order_id = number("ID: ", int, 1)
            if any(r.order_id == order_id for r in records):
                print("ID already exists.")
                continue
            name = input("Restaurant: ").strip()
            if not name:
                print("Name required.")
                continue
            amount = number("Amount: ", float)
            minutes = number("Delivery minutes: ", int)
            status = input("Delivered (y/n): ").strip().lower()
            while status not in ("y", "n"):
                status = input("Enter y or n: ").strip().lower()
            records.append(Order(order_id, name, amount, minutes, status == "y"))
        elif choice == "3":
            fees = list(map(lambda r: (r.restaurant_name, calculate_fee(r.amount)), records))
            for name, fee in fees:
                print(f"{name}: Rs {fee:.2f}")
            print("Audit above Rs 50:", list(filter(lambda item: item[1] > 50, fees)))
        elif choice == "4":
            if save_records(records, FILE):
                loaded = load_records(FILE)
                if loaded is not None:
                    records = loaded
                    print("Loaded", len(records), "records")
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
