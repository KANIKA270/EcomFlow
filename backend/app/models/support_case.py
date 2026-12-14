from sqlalchemy import (
    String,
    Text,
    ForeignKey,
    ForeignKeyConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class SupportCase(Base):
    __tablename__ = "support_cases"

    __table_args__ = (
        ForeignKeyConstraint(
            ["business_id", "conversation_id"],
            ["conversations.business_id", "conversations.id"],
            name="fk_support_case_business_conversation"
        ),
        ForeignKeyConstraint(
            ["business_id", "assigned_user_id"],
            ["users.business_id", "users.id"],
            name="fk_support_case_business_user"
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

    conversation_id: Mapped[int] = mapped_column(
        nullable=False,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    assigned_user_id: Mapped[int | None] = mapped_column(
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="received",
        server_default="'received'",
        nullable=False
    )
