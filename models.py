# models.py
from datetime import datetime
from typing import List

class Notification:
    def __init__(self, content: str, user_id: int):
        self.content = content
        self.user_id = user_id
        self.date = datetime.now()

class User:
    def __init__(self, user_id: int, name: str, role: str = "USER"):
        self.id = user_id
        self.name = name
        self.role = role
        self.followers: List[int] = []

    def follow(self, user_id: int):
        self.followers.append(user_id)

class VIPUser(User):
    def __init__(self, user_id: int, name: str):
        super().__init__(user_id, name, role="VIP")

class Moderator(User):
    def __init__(self, user_id: int, name: str):
        super().__init__(user_id, name, role="MODERATOR")

class Administrator(User):
    def __init__(self, user_id: int, name: str):
        super().__init__(user_id, name, role="ADMIN")

class Comment:
    def __init__(self, author_id: int, content: str):
        self.author_id = author_id
        self.content = content
        self.date = datetime.now()

class Publication:
    def __init__(self, pub_id: int, author_id: int, content: str):
        self.id = pub_id
        self.author_id = author_id
        self.content = content
        self.date = datetime.now()
        self.likes: List[int] = []
        self.comments: List[Comment] = []

    def like(self, user_id: int):
        self.likes.append(user_id)

    def comment(self, comment: Comment):
        self.comments.append(comment)

class Group:
    def __init__(self, group_id: int, name: str, owner_id: int):
        self.id = group_id
        self.name = name
        self.owner_id = owner_id
        self.members: List[int] = [owner_id]
