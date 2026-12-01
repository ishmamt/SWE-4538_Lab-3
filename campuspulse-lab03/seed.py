import os
from sqlmodel import Session, select
from database import engine, create_db_and_tables
from models import User
from auth import hash_password

create_db_and_tables()

if os.environ["DEFAULT_ROLE"] == "student":
    accounts = [
        ("organizer1@example.com", "organizer"),
        ("organizer2@example.com", "organizer"),
        ("student@example.com", "student"),
    ]
else:
    accounts = [
        ("resident1@example.com", "resident"),
        ("resident2@example.com", "resident"),
        ("staff@example.com", "staff"),
    ]

with Session(engine) as session:
    for email, role in accounts:
        existing = session.exec(
            select(User).where(User.email == email)
        ).first()

        if existing is None:
            user = User(
                email=email,
                password_hash=hash_password("test1234"),
                role=role
            )
            session.add(user)

    session.commit()

print("Test accounts prepared successfully.")
