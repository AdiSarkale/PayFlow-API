import secrets
import string

class WalletNumberGenerator:
    PREFIX = 'PAY'
    @staticmethod
    async def generate() -> str:
        random_part = "".join(
            secrets.choice(string.digits)
            for _ in range(10)
            )
        return f'PAY{random_part}'


