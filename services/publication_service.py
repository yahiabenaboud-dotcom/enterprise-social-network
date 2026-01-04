# services/publication_service.py
from database import PUBLICATIONS, USERS, generate_id
from models import Publication, Comment
from services.notification_service import send_notification

def create_publication(author_id: int, content: str):
    pub_id = generate_id(PUBLICATIONS)
    publication = Publication(pub_id, author_id, content)
    PUBLICATIONS[pub_id] = publication

    # Notify followers
    for user in USERS.values():
        if author_id in user.followers:
            send_notification(user.id, "New publication from followed user")

    return publication

def like_publication(pub_id: int, user_id: int):
    publication = PUBLICATIONS[pub_id]
    publication.like(user_id)
    send_notification(publication.author_id, "Someone liked your post")

def comment_publication(pub_id: int, user_id: int, text: str):
    publication = PUBLICATIONS[pub_id]
    comment = Comment(user_id, text)
    publication.comment(comment)
    send_notification(publication.author_id, "New comment on your post")
