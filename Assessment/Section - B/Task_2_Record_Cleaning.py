names = ["  pizza HUT ", "DOMINOS", "  subway ", "", "1234", "burger-king", "  kfc ", "  taco bell "]
amounts = ["Rs 150", "200.50", "Rs 300", "0", "0", "Rs 250", "400", "Rs 180"]
valid = skipped = 0
total = 0.0
for name, amount in zip(names, amounts):
    clean = name.strip().replace("-", " ").title()
    if not clean or clean.isnumeric():
        print("Skipped:", repr(name))
        skipped += 1
        continue
    value = float(amount.replace("Rs", "").replace("₹", "").strip())
    valid += 1
    total += value
    print(f"{clean}: Rs {value:.2f} | Running total: {total:.2f}")
print(f"Valid: {valid} | Skipped: {skipped} | Total: Rs {total:.2f}")
