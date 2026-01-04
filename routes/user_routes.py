# routes/user_routes.py
from fastapi import APIRouter
from database import USERS, generate_id
from models import User, VIPUser

router = APIRouter()

@router.post("/users")
def create_user(name: str, vip: bool = False):
    user_id = generate_id(USERS)
    user = VIPUser(user_id, name) if vip else User(user_id, name)
    USERS[user_id] = user
    return {"id": user_id, "role": user.role}

@router.post("/follow")
def follow(user_id: int, target_id: int):
    USERS[target_id].follow(user_id)
    return {"message": "Followed successfully"}
