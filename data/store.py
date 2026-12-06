from sqlalchemy import text
from db import session


def read_user(name):
    return session.execute(
        text("SELECT * FROM users WHERE name = :name"),
        {"name": name}).fetchone()
