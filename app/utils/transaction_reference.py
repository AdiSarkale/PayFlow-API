from datetime import datetime
from uuid import uuid4


class TransactionReferenceGenerator:

    @staticmethod
    def generate() -> str:
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        unique = uuid4().hex[:8].upper()

        return f"TXN{timestamp}{unique}"
