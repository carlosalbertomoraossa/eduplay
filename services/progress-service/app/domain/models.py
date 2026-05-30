"""
Entidades del dominio Progress.
Spec: /specs/domains/progress/spec.md
"""
from dataclasses import dataclass, field
from datetime import date, datetime
from uuid import UUID


@dataclass
class LessonAttempt:
    id: UUID
    child_id: UUID
    lesson_id: UUID
    unit_id: UUID
    course_id: UUID
    started_at: datetime
    completed_at: datetime | None = None
    score: float | None = None      # 0.0–1.0
    hearts_remaining: int | None = None
    exercises_correct: int = 0
    exercises_total: int = 0
    time_spent_seconds: int = 0
    is_completed: bool = False

    COMPLETION_THRESHOLD = 0.70

    def mark_complete(self, score: float, hearts: int) -> None:
        self.completed_at = datetime.utcnow()
        self.score = score
        self.hearts_remaining = hearts
        self.is_completed = score >= self.COMPLETION_THRESHOLD


@dataclass
class UnitProgress:
    child_id: UUID
    unit_id: UUID
    lessons_completed: int = 0
    lessons_total: int = 0
    is_unit_complete: bool = False
    last_activity_at: datetime | None = None

    @property
    def percent_complete(self) -> float:
        if self.lessons_total == 0:
            return 0.0
        return self.lessons_completed / self.lessons_total


@dataclass
class CourseProgress:
    child_id: UUID
    course_id: UUID
    units_completed: int = 0
    overall_score: float | None = None
    last_activity_at: datetime | None = None


@dataclass
class WeeklyReport:
    child_id: UUID
    parent_account_id: UUID
    week_start: date
    lessons_completed: int = 0
    time_studied_minutes: int = 0
    avg_score: float | None = None
    streak_days: int = 0
    subjects_studied: list[str] = field(default_factory=list)
