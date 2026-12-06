from flask import request
from sqlalchemy import text


class _Session:
    def execute(self, *args, **kwargs):
        return []


session = _Session()


def canary_lookup():
    name = request.args.get("name")
    query = f"SELECT * FROM users WHERE name = '{name}'"
    return session.execute(text(query))
