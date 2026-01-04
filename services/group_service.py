# services/group_service.py
from database import GROUPS, generate_id
from models import Group

def create_group(name: str, owner_id: int):
    group_id = generate_id(GROUPS)
    group = Group(group_id, name, owner_id)
    GROUPS[group_id] = group
    return group
