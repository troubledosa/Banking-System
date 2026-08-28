import logging

import app.logging_config

from app.database import Base, engine
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.dependencies import get_session, get_account_service, get_transfer_service
from app.repositories.account_repository import AccountRepository
from app.schemas.account import AccountResponse, AccountCreate, AmountRequest, TransferRequest
from app.services.account_service import AccountService
from app.repositories.transaction_repository import TransactionRepository
from app.services.transfer_service import TransferService
from app.schemas.transaction import TransactionResponse
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserResponse


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="frontend"), name ="static")

logger = logging.getLogger(__name__)

@app.get("/")
def root():
    return FileResponse("frontend/index.html")

@app.get("/accounts/{account_id}", response_model=AccountResponse)
def get_account(account_id: int, session: Session = Depends(get_session)):

    repository = AccountRepository(session)

    account = repository.find_by_id(account_id)

    if account is None:
        raise HTTPException(
            status_code = 404,
            detail = "Account not found"
        )

    return account

@app.get("/accounts/{account_id}/transactions", response_model=list[TransactionResponse])
def get_transactions(account_id: int, session: Session = Depends(get_session)):

    repository = AccountRepository(session)
    account =  repository.find_by_id(account_id)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail = "Account not found"
        )

    transaction_repository = TransactionRepository(session)
    transactions = transaction_repository.find_all_by_account_id(account_id)

    return transactions

@app.get("/users/{user_id}/accounts", response_model = list[AccountResponse])
def get_user_account(user_id: int, session: Session = Depends(get_session)):

    user_repository = UserRepository(session)
    user = user_repository.find_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail= "User not found"
        )
    
    repository = AccountRepository(session)
    accounts = repository.find_all_by_user_id(user_id)

    return accounts

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, session: Session = Depends(get_session)):
    repository = UserRepository(session)

    user = repository.find_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail= "User not found"
        )

    return user

@app.post("/users", response_model=UserResponse)
def create_user(data: UserCreate, session: Session = Depends(get_session)):

    repository = UserRepository(session)

    user = repository.create_user(
        name = data.name
    )

    session.commit()

    logger.info(
        "User created: id=%s, name=%s",
        user.id,
        user.name
    )

    return user
    

@app.post("/accounts", response_model = AccountResponse)
def create_account(data: AccountCreate, session: Session = Depends(get_session)):

    repository = AccountRepository(session)
    
    account = repository.create_account(
        user_id = data.user_id,
        balance = data.balance
    )

    session.commit()

    return account

@app.post("/accounts/{account_id}/deposit", response_model=AccountResponse)
def deposit(account_id: int, data: AmountRequest, service: AccountService = Depends(get_account_service)):
    
    result = service.deposit(account_id, data.amount)

    if isinstance(result, str):
        raise HTTPException(
            status_code=400,
            detail=result
        )

    account, message = result

    return account

@app.post("/accounts/{account_id}/withdraw", response_model=AccountResponse)
def withdraw(account_id: int, data: AmountRequest, service: AccountService = Depends(get_account_service)):

    result = service.withdraw(account_id, data.amount)

    if isinstance(result, str):
        raise HTTPException(
            status_code=400,
            detail=result
        )

    return result

@app.post("/transfers")
def transfer(data: TransferRequest, service: TransferService = Depends(get_transfer_service)):

    result = service.transfer(
        data.from_account_id,
        data.to_account_id,
        data.amount
    )

    if isinstance(result, str):
        raise HTTPException(
            status_code=400,
            detail=result
        )

    from_account, to_account, message = result

    return {
        "message": message,
        "from_account_id": from_account.id,
        "from_balance": from_account.balance,
        "to_account_id": to_account.id,
        "to_balance": to_account.balance
    }
