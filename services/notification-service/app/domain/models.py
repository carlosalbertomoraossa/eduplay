"""
Entidades del dominio Notifications.
Spec: /specs/domains/notifications/spec.md
"""
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from uuid import UUID


class NotificationChannel(str, Enum):
    PUSH = "push"
    EMAIL = "email"
    IN_APP = "in_app"


class NotificationStatus(str, Enum):
    QUEUED = "queued"
    SENT = "sent"
    FAILED = "failed"


@dataclass
class NotificationTemplate:
    id: UUID
    code: str              # "streak.reminder", "weekly.report"
    channel: NotificationChannel
    subject_template: str | None  # Solo para email
    body_template: str     # Jinja2
    is_active: bool = True


@dataclass
class NotificationLog:
    id: UUID
    recipient_id: UUID
    template_code: str
    channel: NotificationChannel
    payload: dict
    sent_at: datetime
    status: NotificationStatus = NotificationStatus.QUEUED


@dataclass
class NotificationPreference:
    account_id: UUID
    push_enabled: bool = True
    email_enabled: bool = True
    streak_reminder_hour: int = 18  # 18:00 COT por defecto
    weekly_report_enabled: bool = True

    # Spec: no molestar en horario escolar 7am–1pm
    SCHOOL_HOURS_START = 7
    SCHOOL_HOURS_END = 13

    def can_send_push_now(self, current_hour: int) -> bool:
        """Respeta horario escolar y preferencia del padre."""
        if not self.push_enabled:
            return False
        if self.SCHOOL_HOURS_START <= current_hour < self.SCHOOL_HOURS_END:
            return False
        return True
