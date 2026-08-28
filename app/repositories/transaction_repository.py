from sqlalchemy.orm import Session

from app.models.account_database import AccountModel
from app.models.user_database import UserModel
from app.models.transaction_database import TransactionModel
class TransactionRepository():
    def __init__(self, session: Session):
        self.session = session

    def create_transaction(self, account_id: int, transaction_type: str, amount: float):
        transaction = TransactionModel(account_id = account_id, transaction_type = transaction_type, amount = amount)

        self.session.add(transaction)
        
        return transaction

    def find_all_by_account_id(self, account_id: int):
        return (self.session.query(TransactionModel)
                .filter_by(account_id =account_id)
                .all()
            )