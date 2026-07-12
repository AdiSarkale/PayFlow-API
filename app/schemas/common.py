from pydantic import BaseModel, ConfigDict
from typing import Generic, TypeVar
from pydantic.generics import GenericModel

T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):

    success : bool
    message : str
    data: T | None
