# services/notification_service.py
from database import NOTIFICATIONS, generate_id
from models import Notification

def send_notification(user_id: int, message: str):
    notif_id = generate_id(NOTIFICATIONS)
    NOTIFICATIONS[notif_id] = Notification(message, user_id)
