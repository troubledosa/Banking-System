from sqlalchemy.orm import Session

from app.models.account_database import AccountModel
from app.models.user_database import UserModel

class AccountRepository:

    def __init__(self, session: Session):
        self.session = session

    def find_by_id(self, account_id: int):
        return (
            self.session.query(AccountModel)
            .filter_by(id = account_id)
            .first()
        )
    def find_by_user_id(self, user_id: int):
        return (
            self.session.query(AccountModel)
            .filter_by(user_id = user_id)
            .first()
        )
    def find_all_by_user_id(self, user_id: int):
        return (
            self.session.query(AccountModel)
            .filter_by(user_id = user_id)
            .all()
        )
    def create_account(self, user_id: int, balance: float):
        account = AccountModel(user_id=user_id, balance=balance)

        self.session.add(account)
        self.session.commit()

        return account

    def delete_account(self, account_id: int):
        account = self.find_by_id(account_id)

        if account is None:
            return None
        self.session.delete(account)
        self.session.commit()

        return account

    def update_balance(self, account_id: int, new_balance: float):
        account = self.find_by_id(account_id)
        if account is None:
            return None

        account.balance = new_balance

        return account