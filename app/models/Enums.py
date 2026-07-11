from enum import Enum

class UserRole(str, Enum):
    ADMIN = 'ADMIN'
    CUSTOMER = 'CUSTOMER'
    SUPPORT = "SUPPORT"
    AUDITOR = 'AUDITOR'
