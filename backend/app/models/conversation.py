from sqlalchemy import (
    String,
    ForeignKey,
    ForeignKeyConstraint,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Conversation(Base):
    __tablename__ = "conversations"

    __table_args__ = (
        UniqueConstraint(
            "business_id",
            "id",
            name="uq_conversation_business_id_id"
        ),
        ForeignKeyConstraint(
            ["business_id", "customer_id"],
            ["customers.business_id", "customers.id"],
            name="fk_conversation_business_customer"
        ),
        ForeignKeyConstraint(
            ["business_id", "assigned_user_id"],
            ["users.business_id", "users.id"],
            name="fk_conversation_business_user"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    business_id: Mapped[int] = mapped_column(
        ForeignKey("businesses.id"),
        nullable=False,
        index=True
    )

    customer_id: Mapped[int] = mapped_column(
        nullable=False,
        index=True
    )

    assigned_user_id: Mapped[int | None] = mapped_column(
        nullable=True
    )

    channel: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="ai_active",
        server_default="'ai_active'",
        nullable=False
    )
