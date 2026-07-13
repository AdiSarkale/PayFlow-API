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
