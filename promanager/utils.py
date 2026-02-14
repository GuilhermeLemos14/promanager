"""
Utilidades fundamentais do pacote

Você encontra... preguiça
"""

from __future__ import annotations, unicode_literals

from typing import Union, Callable
from typing_extensions import Literal


try:
    # pylint: disable=W0611
    from base.taskelement import TaskElement  # type: ignore
except (RecursionError, ImportError):
    pass


TaskFilter = Callable[['TaskElement'], bool]

TaskStatusNames = Literal['completed', 'uncompleted']
TaskListStatusNames = Literal[TaskStatusNames, 'neutral']

TaskStatus = Literal[0, 1]
TaskListStatus = Literal[TaskStatus, 2]


def check_type(value: object,
               class_or_tuple: Union[type, tuple[type, ...]],
               *, unexpected: bool = False) -> None:
    """ Check type of class_or_tuple """
    if not isinstance(value, class_or_tuple):
        raise TypeError(
            'Tipo inválido'
            f'{' inesperado' if unexpected else ''}: '
            f'{value.__class__}'
        )


__all__: list[str] = [
    'TaskFilter',

    'TaskStatusNames',
    'TaskListStatusNames',

    'TaskStatus',
    'TaskListStatus',

    'check_type'
]
