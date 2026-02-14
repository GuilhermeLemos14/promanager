from __future__ import annotations

from typing import Optional, Any
from typing_extensions import Self


class TaskElement:
    __slots__: tuple[str, ...]

    def __init__(self,
                 title: str,
                 description: Optional[str] = ...,
                 priority: Optional[int] = ...,
                 status: Optional[int] = ...,
                 **kwargs: dict[str, Any]) -> None: ...

    # Conclusão
    def mark(self, value: bool, /) -> None: ...
    def reverse_mark(self) -> None: ...
    def get_status(self) -> str: ...

    # Cópia
    def copy(self) -> Self: ...

    # Edição
    def edit(self,
             title: Optional[str] = ...,
             description: Optional[str] = ...,
             priority: Optional[int] = ...,
             status: Optional[int] = ...) -> None: ...

    # Propriedades
    # completed
    @property
    def completed(self) -> bool: ...

    @completed.setter
    def completed(self, value: bool, /) -> None: ...

    # custom
    @property
    def custom(self) -> bool: ...

    # description
    @property
    def description(self) -> str: ...

    @description.setter
    def description(self, value: str, /) -> None: ...

    @description.deleter
    def description(self) -> None: ...

    # neutral
    @property
    def neutral(self) -> bool: ...

    @neutral.setter
    def neutral(self, value: bool, /) -> None: ...

    # priority
    @property
    def priority(self) -> int: ...

    @priority.setter
    def priority(self, value: int, /) -> None: ...

    @priority.deleter
    def priority(self) -> None: ...

    # status
    @property
    def status(self) -> int: ...

    @status.setter
    def status(self, value: int, /) -> None: ...

    # title
    @property
    def title(self) -> str: ...

    @title.setter
    def title(self, value: str, /) -> None: ...

    # uncompleted
    @property
    def uncompleted(self) -> bool: ...

    @uncompleted.setter
    def uncompleted(self, value: bool, /) -> None: ...

    # dunder methods
    # Atributos
    def __delattr__(self, name: str, /) -> None: ...
    def __getattribute__(self, name: str, /) -> Any: ...
    def __setattr__(self, name: str, value: Any, /) -> None: ...

    # Conversão
    def __bool__(self) -> bool: ...
    def __str__(self) -> str: ...

    # Representação
    def __repr__(self) -> str: ...


__all__: list[str]
