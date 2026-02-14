# pylint: disable=W0231, W0613, C0114, C0115
from __future__ import annotations, absolute_import, unicode_literals

from typing import Dict, Iterator, Optional, List, Tuple, Any, Union
from typing_extensions import Self, Literal, override
from promanager.utils import TaskFilter
from promanager.base.taskelement import TaskElement


class TaskList(TaskElement):
    __slots__: tuple[str, ...]

    @override
    # pylint: disable=
    def __init__(self,
                 *tasks: TaskElement,
                 title: Optional[str] = ...,
                 description: Optional[str] = ...,
                 priority: Optional[int] = ...,
                 **kwargs: Dict[str, Any]) -> None: ...

    @override
    def mark(self, value: bool, /) -> None: ...

    @override
    def reverse_mark(self) -> None: ...

    @override
    def get_status(self) -> str: ...

    # Edição
    @override
    def edit(self,
             title: Optional[str] = None,
             description: Optional[str] = None,
             priority: Optional[int] = None,
             status: Optional[int] = None) -> None: ...

    # Cópia
    @override
    def copy(self) -> Self: ...

    # Definição
    def set_all_attr(self, name: str, value: Any) -> None: ...

    # Organização
    # Reorganizar por chave
    def sort(self,
             key: Union[
                 Literal['title',
                         'description',
                         'priority',
                         'status'], str],
             *, reverse: bool = False) -> None: ...

    # Reorganizar aleatoriametne
    def randomize(self, n: int = 1, /) -> None: ...

    # Pesquisa
    def search(self,
               mode: Union[Literal['title', 'description',
                                   'completed', 'uncompleted',
                                   'neutral', 'status',
                                   'priority', 'length'], str],
               value: Any) -> int: ...

    # Retorno
    def filter(self,
               status: Tuple[bool, bool, bool, bool] =
               (True, True, True, True),
               classtype: Tuple[bool, bool] = (True, True),
               funcfilter:
               Optional[TaskFilter] = None) -> Self: ...

    # Substituição
    def replace(self, index: int,
                other: int, /) -> None: ...

    # Propriedades
    # length
    @property
    def length(self) -> int: ...

    # status
    @override
    @property
    def status(self) -> int: ...

    @status.setter
    def status(self, value: int, /) -> None: ...

    # tasks
    @property
    def tasks(self) -> List[TaskElement]: ...

    @tasks.setter
    def tasks(self, value: List[TaskElement]) -> None: ...

    @tasks.deleter
    def tasks(self) -> None: ...

    # dunder methods
    # Comportamentos de acesso e definição de elementos
    def __getitem__(self, index: int, /) -> TaskElement: ...  # Retorno da Task
    def __setitem__(self, index: int,
                    value: TaskElement, /) -> None: ...  # Configurar Task

    def __delitem__(self, index: int, /) -> None: ...  # Deletar Task

    # Operadores
    def __ilshift__(self, shifts: int, /) -> Self: ...
    def __irshift__(self, shifts: int, /) -> Self: ...

    # Conversão
    def __complex__(self) -> complex: ...
    def __float__(self) -> float: ...
    def __int__(self) -> int: ...
    def __iter__(self) -> Iterator[TaskElement]: ...

    @override
    def __str__(self) -> str: ...

    # Outros
    def __call__(self, *tasks: TaskElement) -> None: ...
    def __contains__(self, value: TaskElement, /) -> bool: ...
    def __len__(self) -> int: ...

    @override
    def __repr__(self) -> str: ...


__all__: list[str]
