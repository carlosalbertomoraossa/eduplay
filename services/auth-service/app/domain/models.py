"""
Entidades del dominio Auth.
Spec: /specs/domains/auth/spec.md
"""
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from uuid import UUID


class SubscriptionTier(str, Enum):
    FREE = "free"
    FAMILY = "family"
    FAMILY_PLUS = "family_plus"
    INSTITUTIONAL = "institutional"


@dataclass
class Account:
    id: UUID
    email: str
    password_hash: str
    is_verified: bool
    consent_given_at: datetime
    subscription_tier: SubscriptionTier = SubscriptionTier.FREE
    created_at: datetime = field(default_factory=datetime.utcnow)

    MAX_CHILDREN_FREE = 2
    MAX_CHILDREN_FAMILY = 2
    MAX_CHILDREN_FAMILY_PLUS = 4

    def max_children_allowed(self) -> int:
        if self.subscription_tier == SubscriptionTier.FAMILY_PLUS:
            return self.MAX_CHILDREN_FAMILY_PLUS
        return self.MAX_CHILDREN_FREE


@dataclass
class ChildProfile:
    id: UUID
    account_id: UUID
    display_name: str
    grade: int  # 1–5 (primaria colombiana)
    avatar_id: str
    pin_hash: str
    created_at: datetime = field(default_factory=datetime.utcnow)
