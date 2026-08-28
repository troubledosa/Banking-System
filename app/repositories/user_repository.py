from app.models.user_database import UserModel


class UserRepository():
    def __init__(self, session):
        self.session = session
    def find_by_id(self, user_id: int):
        return(
            self.session.query(UserModel)
            .filter_by(id = user_id)
            .first()
        )

    def create_user(self, name: str):
        user = UserModel(name = name)

        self.session.add(user)

        return user