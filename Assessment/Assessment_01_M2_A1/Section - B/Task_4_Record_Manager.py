import json
from pathlib import Path

class Order:
    def __init__(self, order_id, restaurant_name, amount, delivery_time_minutes=0, is_delivered=False):
        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.delivery_time_minutes = delivery_time_minutes
        self.is_delivered = is_delivered

    def to_dict(self):
        return vars(self).copy()

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

def save_records(records, filepath):
    try:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix(".tmp")
        with open(temporary, "w", encoding="utf-8") as file:
            json.dump([record.to_dict() for record in records], file, indent=2)
        temporary.replace(path)
        return True
    except Exception as error:
        print("Save failed:", error)
        return False
    finally:
        print("Operation complete")

def load_records(filepath):
    try:
        with open(filepath, encoding="utf-8") as file:
            return [Order.from_dict(row) for row in json.load(file)]
    except FileNotFoundError:
        print("No saved records")
        return []
    except Exception as error:
        print("Load failed:", error)
        return None
    finally:
        print("Operation complete")

if __name__ == "__main__":
    records = [Order(1, "Subway", 250, 30, True), Order(2, "KFC", 600, 25, False)]
    filepath = "data/processed/records.json"
    if save_records(records, filepath):
        for record in load_records(filepath) or []:
            print(record.to_dict())
