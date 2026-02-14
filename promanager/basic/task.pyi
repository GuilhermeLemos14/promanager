# pylint: disable=W0231, C0114, C0115
from __future__ import annotations, absolute_import

from typing import Tuple, Any, Optional, Iterator
from typing_extensions import override
from promanager.base.taskelement import TaskElement


class Task(TaskElement):
    @override
    def __init__(self,
                 title: str,
                 description: Optional[str] = ...,
                 priority: Optional[int] = ...,
                 status: Optional[int] = ...,
                 **kwargs: dict[str, Any]) -> None: ...

    # dunder methods
    def __iter__(self) -> Iterator[Tuple[str, Any]]: ...

    def __call__(self,
                 title: Optional[str] = ...,
                 descripton: Optional[str] = ...,
                 priority: Optional[int] = ...,
                 status: Optional[int] = ...) -> None: ...


__all__: list[str]
