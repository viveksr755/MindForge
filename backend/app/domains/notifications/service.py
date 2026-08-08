from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.notifications.model import Notification
from app.domains.notifications.repository import NotificationRepository
from app.domains.notifications.schema import CreateNotificationRequest, UpdateNotificationRequest


class NotificationService:
    """Business logic for notifications."""

    def __init__(self, repository: NotificationRepository, db: Session) -> None:
        self.repository = repository
        self.db = db

    def create_notification(
        self,
        *,
        user_id: UUID,
        request: CreateNotificationRequest,
    ) -> Notification:
        notification = Notification(
            user_id=user_id,
            title=request.title.strip(),
            message=request.message,
        )

        notification = self.repository.create(notification)
        self.db.commit()
        self.db.refresh(notification)
        return notification

    def list_notifications(self, user_id: UUID) -> list[Notification]:
        return self.repository.list_by_user(user_id)

    def mark_as_read(self, *, user_id: UUID, notification_id: UUID) -> Notification:
        notification = self.repository.get_by_id(notification_id)
        if notification is None or notification.user_id != user_id:
            raise ValueError("Notification not found")

        notification.is_read = True
        self.repository.save()
        self.db.commit()
        self.db.refresh(notification)
        return notification

    def delete_notification(self, *, user_id: UUID, notification_id: UUID) -> None:
        notification = self.repository.get_by_id(notification_id)
        if notification is None or notification.user_id != user_id:
            raise ValueError("Notification not found")

        self.repository.delete(notification)
        self.db.commit()
