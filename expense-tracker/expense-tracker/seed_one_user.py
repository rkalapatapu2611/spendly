import random
from datetime import datetime
from werkzeug.security import generate_password_hash
from database.db import get_db

FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Rohan", "Arjun", "Kabir", "Ishaan", "Rahul",
    "Siddharth", "Karthik", "Ananya", "Priya", "Diya", "Kavya", "Meera",
    "Neha", "Riya", "Sneha", "Aishwarya", "Pooja", "Vikram", "Rajesh",
    "Suresh", "Anil", "Deepak", "Lakshmi", "Sunita", "Divya", "Nandini",
]

LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Patel", "Reddy", "Nair", "Iyer", "Menon",
    "Rao", "Kulkarni", "Desai", "Chopra", "Kapoor", "Malhotra", "Khanna",
    "Joshi", "Shah", "Mehta", "Bose", "Banerjee", "Chatterjee", "Pillai",
    "Naidu", "Agarwal", "Mishra", "Singh", "Yadav",
]

conn = get_db()

while True:
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    name = f"{first} {last}"
    suffix = random.randint(10, 999)
    email = f"{first.lower()}.{last.lower()}{suffix}@gmail.com"

    row = conn.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone()
    if row is None:
        break

password_hash = generate_password_hash("password123")
created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

cursor = conn.execute(
    "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
    (name, email, password_hash, created_at),
)
user_id = cursor.lastrowid
conn.commit()
conn.close()

print(f"id: {user_id}")
print(f"name: {name}")
print(f"email: {email}")
