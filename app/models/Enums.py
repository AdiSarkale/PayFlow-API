from enum import Enum

class UserRole(str, Enum):
    ADMIN = 'ADMIN'
    CUSTOMER = 'CUSTOMER'
    SUPPORT = "SUPPORT"
    AUDITOR = 'AUDITOR'

class Currency(str, Enum):
    INR = 'INR'

class WalletStatus(str,Enum):
    ACTIVE = 'ACTIVE'
    FROZEN = 'FROZEN'
    CLOSED = 'CLOSED'

class TransactionTypes(str,Enum):
    TRANSFER = 'TRANSFER'
    DEPOSIT = 'DEPOSIT'
    WITHDRAW = 'WITHDRAW'
    REFUND = 'REFUND'
    REVERSAL = 'REVERSAL'
    FEE = 'FEE'

class TransactionStatus(str,Enum):
    PENDING = 'PENDING'
    PROCESSING = 'PROCESSING'
    SUCCESS = 'SUCCESS'
    FAILED = 'FAILED'
    REVERSED = 'REVERSED'


class IdempotencyStatus(str,Enum):
    PROCESSING = 'PROCESSING'
    SUCCESS = 'SUCCESS'
    FAILED = 'FAILED'


