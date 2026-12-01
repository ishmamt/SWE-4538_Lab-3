# Local Lab 03 test accounts only. Register the account in Swagger first.
from sqlmodel import Session, select
from database import engine
from models import User


def main():
    email = "priv1@example.com"
    with Session(engine) as session:
        user = session.exec(select(User).where(User.email == email)).first()
        if user is None:
            raise SystemExit(f"Register {email} in Swagger first.")
        user.role = "moderator"
        session.add(user)
        session.commit()
    print(f"{email}: moderator")


if __name__ == "__main__":
    main()
