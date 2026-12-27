import json
import os
from datetime import date, timedelta

FILE_NAME = "jar_data.json"


def load_items():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_items(items):
    with open(FILE_NAME, "w") as f:
        json.dump(items, f, indent=4)


# costlier things need more time to think
def waiting_days(price):
    if price < 500:
        return 1
    elif price < 2000:
        return 3
    elif price < 10000:
        return 7
    return 30


def new_item(name, price):
    today = date.today()
    unlock = today + timedelta(days=waiting_days(price))
    return {
        "name": name,
        "price": price,
        "added_on": str(today),
        "unlock_on": str(unlock),
        "status": "waiting",
    }


def days_left(item):
    unlock = date.fromisoformat(item["unlock_on"])
    left = (unlock - date.today()).days
    return max(left, 0)


def total_by_status(items, status):
    total = 0
    for item in items:
        if item["status"] == status:
            total += item["price"]
    return total
