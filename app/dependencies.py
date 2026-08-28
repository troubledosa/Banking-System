from collections.abc import Generator

from app.database import Sessionlocal
from fastapi import Depends
from sqlalchemy.orm import Session

from app.repositories.account_repository import AccountRepository
from app.repositories.transaction_repository import TransactionRepository
from app.services.account_service import AccountService
from app.services.transfer_service import TransferService

def get_session() -> Generator:
    session = Sessionlocal()

    try:
        yield session
    finally:
        session.close()

def get_account_service(session: Session = Depends(get_session)):
    account_repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    return AccountService(
        account_repository,
        transaction_repository,
        session
    )

def get_transfer_service(session: Session = Depends(get_session)):
    account_repository = AccountRepository(session)
    transaction_repository = TransactionRepository(session)

    return TransferService(
        account_repository,
        transaction_repository,
        session
    )