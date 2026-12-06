from flask import request
from sqlalchemy import text


def canary_lookup():
    name = request.args.get("name")
    query = f"SELECT * FROM users WHERE name = '{name}'"
    return text(query)
