from datetime import datetime

from pydantic import BaseModel, ConfigDict


class NotificationCreate(BaseModel):
    title: str
    message: str
    notification_type: str = "GENERAL"
    type: str = "info"
    related_entity_type: str | None = None
    related_entity_id: str | None = None
    link: str | None = None
    metadata_json: dict | None = None
    actor_user_id: int | None = None


class NotificationResponse(BaseModel):
    id: int
    uuid: str | None
    user_id: int
    actor_user_id: int | None
    title: str
    message: str
    type: str
    related_entity_type: str | None
    related_entity_id: str | None
    link: str | None
    is_read: bool
    metadata_json: dict | None
    created_at: datetime | None
    notification_type: str

    model_config = ConfigDict(from_attributes=True)


class NotificationCountResponse(BaseModel):
    unread_count: int