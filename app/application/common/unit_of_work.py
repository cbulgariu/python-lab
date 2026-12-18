from abc import ABC, abstractmethod
from types import TracebackType
from typing import Self

class UnitOfWork(ABC):

    @abstractmethod
    def __enter__(self) -> Self:        
        ...

    @abstractmethod
    def __exit__(self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException| None,
        traceback: TracebackType | None
    ) ->bool | None:
        ...

    @abstractmethod
    def commit(self) -> None:
        ...

    @abstractmethod
    def rollback(self) -> None:
        ...
               