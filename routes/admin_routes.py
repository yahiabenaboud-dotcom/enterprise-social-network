# routes/admin_routes.py
from fastapi import APIRouter
from database import USERS, PUBLICATIONS

router = APIRouter()

@router.get("/stats")
def statistics():
    return {
        "users": len(USERS),
        "publications": len(PUBLICATIONS)
    }
