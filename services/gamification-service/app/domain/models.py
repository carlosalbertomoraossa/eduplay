"""
Entidades del dominio Gamification.
Spec: /specs/domains/gamification/spec.md
"""
from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum
from uuid import UUID


class AchievementRarity(str, Enum):
    COMMON = "common"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"


@dataclass
class PlayerProfile:
    child_id: UUID
    xp_total: int = 0
    xp_current_level: int = 0
    level: int = 1
    coins: int = 0
    streak_current: int = 0
    streak_longest: int = 0
    streak_last_activity: date | None = None
    streak_freezes: int = 0  # Máximo 2 según spec

    MAX_STREAK_FREEZES = 2

    def add_xp(self, amount: int) -> bool:
        """Agrega XP y retorna True si subió de nivel."""
        self.xp_total += amount
        self.xp_current_level += amount
        xp_needed = self._xp_for_next_level()
        if self.xp_current_level >= xp_needed:
            self.xp_current_level -= xp_needed
            self.level += 1
            return True
        return False

    def _xp_for_next_level(self) -> int:
        """Fórmula: 50 * n^1.5 — ver spec gamification."""
        import math
        return int(50 * math.pow(self.level, 1.5))

    def add_coins(self, amount: int) -> None:
        self.coins = max(0, self.coins + amount)  # No puede ser negativo

    def can_spend_coins(self, amount: int) -> bool:
        return self.coins >= amount


@dataclass
class Achievement:
    id: UUID
    code: str
    name: str
    description: str
    icon_url: str | None
    xp_reward: int
    coin_reward: int
    rarity: AchievementRarity
    condition: dict  # Condición evaluable en JSON


@dataclass
class AchievementGrant:
    id: UUID
    achievement_id: UUID
    child_id: UUID
    granted_at: datetime


@dataclass
class CoinTransaction:
    id: UUID
    child_id: UUID
    amount: int  # Positivo: ganado, Negativo: gastado
    type: str    # 'lesson_reward', 'achievement', 'purchase'
    reference: str | None
    created_at: datetime = field(default_factory=datetime.utcnow)
