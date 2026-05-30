"""
Entidades del dominio Learning.
Spec: /specs/domains/learning/spec.md
Currículo alineado con DBA y Estándares Básicos de Competencias MEN Colombia.
"""
from dataclasses import dataclass, field
from enum import Enum
from uuid import UUID


class SubjectCode(str, Enum):
    MATH = "math"
    SPANISH = "spanish"
    SCIENCE = "science"
    SOCIAL = "social"
    LOGIC = "logic"


class LessonType(str, Enum):
    INTRO = "intro"
    STANDARD = "standard"
    BOSS = "boss"
    REVIEW = "review"


class ExerciseType(str, Enum):
    MULTIPLE_CHOICE = "multiple_choice"
    DRAG_DROP = "drag_drop"
    FILL_BLANK = "fill_blank"
    MATCH = "match"
    SORT = "sort"
    DRAW = "draw"


class Difficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


@dataclass
class Subject:
    id: UUID
    code: SubjectCode
    name_es: str
    icon_url: str | None
    character_name: str
    men_reference: str  # Referencia a estándares MEN


@dataclass
class Course:
    id: UUID
    subject_id: UUID
    grade: int  # 1–5, sistema colombiano
    title: str
    description: str
    dba_reference: str  # DBA del MEN por grado
    thumbnail_url: str | None


@dataclass
class Unit:
    id: UUID
    course_id: UUID
    order_num: int
    title: str
    learning_objective: str  # Alineado con DBA del MEN
    dba_code: str | None     # Ej: "DBA-MAT-G2-N2"


@dataclass
class Lesson:
    id: UUID
    unit_id: UUID
    order_num: int
    title: str
    type: LessonType
    estimated_minutes: int
    xp_reward: int
    coin_reward: int
    difficulty: Difficulty

    COMPLETION_THRESHOLD = 0.70  # 70% para completar lección (spec: regla #4)
    MAX_HEARTS = 3


@dataclass
class Exercise:
    id: UUID
    lesson_id: UUID
    order_num: int
    type: ExerciseType
    content: dict  # JSON flexible validado por JSON Schema
    correct_answer: dict
    hint: str | None
    explanation: str | None
    media_refs: list[str] = field(default_factory=list)
