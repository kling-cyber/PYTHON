from functools import reduce

def calculate_fee(amount):
    if amount <= 200:
        return amount * 0.10
    elif amount <= 500:
        return amount * 0.15
    return amount * 0.20

records = [
    {"id": i, "name": name, "amount": amount}
    for i, (name, amount) in enumerate(zip(
        ["Pizza Hut", "Subway", "KFC", "Dominos", "Taco Bell", "Burger King"],
        [150, 200, 250, 500, 600, 800]), 1)
]
records = list(map(lambda r: {**r, "fee": calculate_fee(r["amount"])}, records))
for record in records:
    print(record)
print("Audit (fee above Rs 50):")
for record in filter(lambda r: r["fee"] > 50, records):
    print(record)
print("Total fee:", round(reduce(lambda total, r: total + r["fee"], records, 0), 2))
