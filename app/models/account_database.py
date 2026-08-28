from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
if TYPE_CHECKING:
    from app.models.user_database import UserModel
    from app.models.transaction_database import TransactionModel

class AccountModel(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    balance: Mapped[float] = mapped_column(Float)

    user:Mapped["UserModel"] = relationship(
        back_populates="accounts"
    )

    transactions: Mapped[list["TransactionModel"]] = relationship(
        back_populates="account"
    )