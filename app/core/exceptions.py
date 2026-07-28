from fastapi import status

class AppException(Exception):
    def __init__(
        self,
        message: str,
        status_code: int,
        error_code: str
        ):

        self.message = message,
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)



class EmailAlreadyExistsException(AppException):

    def __init__(self):

        super().__init__(
            message="Email already exists.",
            status_code=status.HTTP_409_CONFLICT,
            error_code="EMAIL_ALREADY_EXISTS",
        )


class UsernameAlreadyExistsException(AppException):

    def __init__(self):

        super().__init__(
            message="Username already exists.",
            status_code=status.HTTP_409_CONFLICT,
            error_code="USERNAME_ALREADY_EXISTS",
        )


class InvalidCredentialsException(AppException):

    def __init__(self):

        super().__init__(
            message="Invalid email or password.",
            status_code=status.HTTP_401_UNAUTHORIZED,
            error_code="INVALID_CREDENTIALS",
        )


class UserNotFoundException(AppException):

    def __init__(self):

        super().__init__(
            message="User not found.",
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="USER_NOT_FOUND",
        )


class UserInactiveException(AppException):

    def __init__(self):

        super().__init__(
            message="User is inactive",
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="INACTIVE_USER",
        )

class InvalidTokenException(AppException):

    def __init__(self):

        super().__init__(
            message="User Token Invalid",
            status_code=status.HTTP_424_FAILED_DEPENDENCY,
            error_code="INVALID_TOKEN",
        )

class PermissionDeniedException(AppException):

    def __init__(self):
        super().__init__(
        message = 'Permission Denied',
        status_code = 401,
        error_code = 'PERMISSION_DENIED'
          )
class WalletAlreadyExists(AppException):

    def __init__(self):
        super().__init__(
            message = 'Wallet Already Exists',
            status_code = status.HTTP_409_CONFLICT,
            error_code='WALLET_ALREADY_EXISTS'
        )


class WalletFrozenException(AppException):
     def __init__(self):
        super().__init__(
            status_code = 403,
            message = "Wallet is frozen",
            error_code='WALLET_FROZEN'
        )

class WalletClosedException(AppException):

    def __init__(self):
            super().__init__(
            status_code = 409,
            message = "Wallet is closed",
            error_code = 'WALLET_CLOSED'
            )


class InsufficientBalanceException(AppException):

    def __init__(self):
        super().__init__(
            status_code = 406,
            message = "Insufficient wallet balance",
            error_code = 'INSUFFICIENT_BALANCE'
            )

class NoWalletExistsException(AppException):

    def __init__(self):
        super().__init__(
            status_code = 404,
            message = "No Wallet Exists For User",
            error_code = 'NO_WALLET_EXISTS'
            )


class SelfTransferException(AppException):

    def __init__(self):
        super().__init__(
            status_code = 406,
            message = "Cannot Transfer to self",
            error_code = 'SELF_TRANSFER_ERROR'
            )


class CurrencyMissmatchException(AppException):

    def __init__(self):
        super().__init__(
            status_code = 403,
            message = "Currency is different of both wallets",
            error_code = 'DIFFERENT_CURRENCY'
            )

class NoSuchTransaction(AppException):

    def __init__(self):
        super().__init__(
            status_code = 404,
            message = "No Transaction Found with that reference number",
            error_code = 'NO_SUCH_REFERENCE'
            )

class NoTransactionsFoundException(AppException):

    def __init__(self):
        super().__init__(
            status_code = 404,
            message = "No Transaction Found",
            error_code = 'NO_TRANSACTIONS'
            )

class  IdempotencyConflictException(AppException):
    def __init__(self):
        super().__init__(
            status_code = 422,
            message='Idempotency Conflict',
            error_code = 'IDEMPOTENCY_CONFLICT'
            )


class  IdempotencyKeyException(AppException):
    def __init__(self):
        super().__init__(
            status_code = 422,
            message='Idempotency Key Conflict',
            error_code = 'IDEMPOTENCY_KEY_CONFLICT'
            )


class  RequestAlreadyProcessingException(AppException):
    def __init__(self):
        super().__init__(
            status_code = 422,
            message='Requesst is already processing',
            error_code = 'REQUEST_ALREADY_PROCESSING'
            )


class PreviousRequestFailedException(AppException):
        def __init__(self):
            super().__init__(
                status_code = 405,
                message='Previous Request was failed',
                error_code = 'PREVIOUS_REQUEST_FAILED'
                )

class UnAuthorizedAccessException(AppException):
        def __init__(self):
            super().__init__(
                status_code = 401,
                message='Unauthorized Access',
                error_code = 'UNAUTHORIZED_ACCESS'
                )
