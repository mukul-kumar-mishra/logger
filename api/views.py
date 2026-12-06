from data.store import read_user


def show(name):
    return read_user(name)
