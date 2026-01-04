# database.py

USERS = {}
PUBLICATIONS = {}
GROUPS = {}
NOTIFICATIONS = {}

def generate_id(collection: dict) -> int:
    return len(collection) + 1
