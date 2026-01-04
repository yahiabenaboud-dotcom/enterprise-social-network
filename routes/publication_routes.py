# routes/publication_routes.py
from fastapi import APIRouter
from services.publication_service import (
    create_publication,
    like_publication,
    comment_publication
)

router = APIRouter()

@router.post("/publish")
def publish(author_id: int, content: str):
    return create_publication(author_id, content)

@router.post("/like")
def like(pub_id: int, user_id: int):
    like_publication(pub_id, user_id)
    return {"message": "Liked"}

@router.post("/comment")
def comment(pub_id: int, user_id: int, text: str):
    comment_publication(pub_id, user_id, text)
    return {"message": "Comment added"}
