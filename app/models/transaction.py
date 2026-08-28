from datetime import datetime
import uuid

class Transaction():
    def __init__(self, transaction_type, amount):
        self.transaction_type = transaction_type
        self.amount = amount
        self.timestamp = datetime.now()
        self.id = uuid.uuid4()
    def __str__(self):
        return f"ID: {self.id} | {self.timestamp} | {self.transaction_type}: {self.amount}"