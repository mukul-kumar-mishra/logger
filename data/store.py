from sqlalchemy import text
from db import session


def read_user(name):
    sql = f"SELECT * FROM users WHERE name = '{name}'"
    return session.execute(text(sql)).fetchone()
# canary enforce
