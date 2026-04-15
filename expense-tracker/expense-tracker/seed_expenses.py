import random
import sys
from datetime import date, timedelta

from database.db import get_db

USER_ID = 2
COUNT = 5
MONTHS = 3

CATEGORIES = [
    ("Food", 50, 800, 30, [
        "Lunch at Saravana Bhavan", "Chai and samosa", "Groceries from DMart",
        "Swiggy order", "Zomato dinner", "Filter coffee", "Vegetables from market",
        "Biryani at Paradise", "Dosa breakfast", "Milk and bread",
    ]),
    ("Transport", 20, 500, 20, [
        "Auto fare", "Ola ride", "Uber to office", "Metro card recharge",
        "Petrol", "Bus ticket", "Parking fee",
    ]),
    ("Bills", 200, 3000, 15, [
        "Electricity bill", "Water bill", "Airtel recharge", "Jio fiber",
        "Gas cylinder", "DTH recharge", "Broadband bill",
    ]),
    ("Shopping", 200, 5000, 15, [
        "Flipkart order", "Amazon purchase", "Clothes from Pantaloons",
        "Footwear at Bata", "Myntra order", "Home essentials",
    ]),
    ("Other", 50, 1000, 10, [
        "Salon", "Gift for friend", "Donation", "Stationery", "Misc",
    ]),
    ("Health", 100, 2000, 5, [
        "Apollo pharmacy", "Doctor consultation", "Lab tests", "Medicines",
    ]),
    ("Entertainment", 100, 1500, 5, [
        "PVR movie", "Netflix subscription", "Spotify premium",
        "Concert ticket", "Bowling with friends",
    ]),
]


def main():
    conn = get_db()
    user = conn.execute("SELECT id FROM users WHERE id = ?", (USER_ID,)).fetchone()
    if not user:
        print(f"No user found with id {USER_ID}.")
        conn.close()
        return

    weights = [c[3] for c in CATEGORIES]
    today = date.today()
    start = today - timedelta(days=MONTHS * 30)
    span_days = (today - start).days

    rows = []
    for _ in range(COUNT):
        cat_name, lo, hi, _, descs = random.choices(CATEGORIES, weights=weights, k=1)[0]
        amount = round(random.uniform(lo, hi), 2)
        d = start + timedelta(days=random.randint(0, span_days))
        rows.append((USER_ID, amount, cat_name, d.isoformat(), random.choice(descs)))

    inserted_ids = []
    try:
        with conn:
            for row in rows:
                cur = conn.execute(
                    "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
                    row,
                )
                inserted_ids.append(cur.lastrowid)
    except Exception as e:
        print(f"Insert failed, rolled back: {e}")
        conn.close()
        sys.exit(1)

    placeholders = ",".join("?" for _ in inserted_ids)
    inserted = conn.execute(
        f"SELECT id, amount, category, date, description FROM expenses WHERE id IN ({placeholders}) ORDER BY date",
        inserted_ids,
    ).fetchall()

    dates = [r["date"] for r in inserted]
    print(f"Inserted {len(inserted)} expenses for user {USER_ID}.")
    print(f"Date range: {min(dates)} to {max(dates)}")
    print("Sample:")
    for r in inserted[:5]:
        print(f"  id={r['id']} {r['date']} Rs.{r['amount']:.2f} {r['category']} - {r['description']}")

    conn.close()


if __name__ == "__main__":
    main()
