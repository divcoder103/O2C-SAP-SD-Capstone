# utils/helpers.py
import random, datetime

def gen_doc_no(prefix):
    return f"{prefix}-{random.randint(100000, 999999)}"

def today():
    return datetime.date.today()

def future_date(days):
    return datetime.date.today() + datetime.timedelta(days=days)

def pick_from(items: dict, label: str):
    """Display a numbered list and return the selected item."""
    keys = list(items.keys())
    print(f"\n  Available {label}s:")
    for i, k in enumerate(keys, 1):
        obj = items[k]
        if hasattr(obj, "description"):
            print(f"    {i}. [{k}] {obj.description}  — INR {obj.price:,.0f} | Stock: {obj.stock_qty}")
        else:
            print(f"    {i}. [{k}] {obj.name}  — {obj.city} | Credit: INR {obj.credit_limit:,.0f}")
    while True:
        try:
            choice = int(input(f"\n  Select {label} (1-{len(keys)}): "))
            if 1 <= choice <= len(keys):
                return items[keys[choice - 1]]
            print("  Invalid selection.")
        except ValueError:
            print("  Please enter a number.")
