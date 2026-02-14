"""
Módulo de classe Task

Este módulo fornece funcionalidades básicas para gerenciamento
de tarefas, com uma classe especializada chamada ``Task``.

Classes:
    - Task: Classe que define uma tarefa básica.
"""

from __future__ import annotations, absolute_import, unicode_literals

from typing import Tuple, Any, Optional, Iterator
from typing_extensions import Self, override
from promanager.base.taskelement import TaskElement
from promanager.constants import UNCOMPLETED


slots: Any = set(TaskElement.__slots__)
slots.discard('__dict__')
slots = tuple(slots)  # pylint: disable=W0244


class Task(TaskElement):
    """
    Tarefa básica.

    Elemento básico com funcionalidades simples e eficientes.
    Classe derivada de ``TaskElement``.

    Attributes:
        title (str): O título da tarefa
        description (str): A descrição da tarefa.
        priority (int): Grau/Nível de prioridade.
        status (int): Status de conclusão.
        completed (bool): Se a tarefa está concluída.
        uncompleted (bool): Se a tarefa não está concluída.
        neutral (bool): Se a tarefa está em progresso.
        custom (bool): Se o status da tarefa é personalizado.
    """

    __slots__: tuple[str, ...] = slots

    @override
    def __init__(self,
                 title: str,
                 description: Optional[str] = None,
                 priority: Optional[int] = None,
                 status: Optional[int] = None,
                 **kwargs: dict[str, Any]) -> None:
        super().__init__(title or '',
                         description or '',
                         priority or 0,
                         status or UNCOMPLETED,
                         **kwargs)

        self._title: str = super().title
        self._description: str = super().description
        self._priority: int = super().priority
        self._status: int = super().status
        self.__dict__ = super().__dict__  # pylint: disable=E1101

    # Alterando docstrings
    # Conclusão
    @override
    def mark(self, value: bool, /) -> None:
        """
        Altera o status de conclusão.

        Caso ``value`` seja True, a tarefa concluirá-se,
        o contrário acontece caso o ``value`` seja False.

        Args:
            value (bool): Define se a tarefa será concluída ou não.

        Returns: None

        Examples:
            >>> task = pmg.Task('example')
            >>> task.completed, task.uncompleted  # Incompleto por padrão
            False, True
            >>> task.mark(False)  # Sem alterações
            >>> task.completed, task.uncompleted
            False, True
            >>> task.mark(True)
            >>> task.completed, task.uncompleted
            True, False
        """
        return super().mark(value)

    @override
    def reverse_mark(self) -> None:
        """
        Inverte o status de conclusão.

        Caso a tarefa esteja concluída, ela será
        marcada como não concluída e vice-versa.

        Se a tarefa estiver com um status diferente de completo
        e incompleto, o status de conclusão permanecerá o mesmo.

        Returns: None

        Examples:
            >>> task = pmg.Task('example')
            >>> task.completed, task.uncompleted  # Incompleto por padrão
            False, True
            >>> task.reverse_mark()
            >>> task.completed, task.uncompleted
            True, False
            >>> task.reverse_mark()  # Retornando para o orginal
            >>> task.completed, task.uncompleted
            False, True
            >>> task.status = CUSTOM  # Definindo com status personalizado
            >>> task.reverse_mark()
            >>> task.status == CUSTOM  # Permanência do status
            True
        """
        return super().reverse_mark()

    @override
    def get_status(self) -> str:
        """
        Retorna o nome do status de conclusão.

        'uncompleted' indica que a tarefa não está concluída;
        'completed' indica que a tarefa está concluída;
        'neutral' indica que a tarefa está neutra ou em progresso;
        'custom' indica que o status da tarefa é personalizado.

        Returns:
            str: Nome do status.

        Examples:
            >>> task = pmg.Task('example')
            >>> task.get_status()
            'uncompleted'
            >>> task.status = COMPLETED
            >>> task.get_status()
            'completed'
        """
        return super().get_status()

    # Cópia
    @override
    def copy(self) -> Self:
        """
        Retorna uma cópia da instância.

        Returns:
            Self: Cópia dessa instância.

        Examples:
            >>> task = pmg.Task('example')
            >>> task2 = task  # Sem o uso de copy
            >>> taskcopy = task.copy()
            >>> task.attr = 'example attr'  # Novo atributo
            >>> task2.attr = 'example attr 2'
            >>> taskcopy.attr = 'example attr copy'
            >>> task.attr, task2.attr, taskcopy.attr
            'example attr 2', 'example attr 2', 'example attr copy'
        """
        return super().copy()

    # Edição
    @override
    def edit(self,
             title: Optional[str] = None,
             description: Optional[str] = None,
             priority: Optional[int] = None,
             status: Optional[int] = None) -> None:
        """
        Edita os atributos da tarefa.

        Caso algum valor não seja informado, a edição não será feita.

        Args:
            title (str, optional): Novo título. Padrão é None.
            description (str, optional): Nova descrição. Padrão é None.
            priority (int, optional): Nova prioridade. Padrão é None.
            status (int, optional): Novo status. Padrão é None.

        Returns: None

        Examples:
            >>> task = pmg.Task('example')
            >>> task.edit(title='new title', priority=-3)
            >>> task.title
            'new title'
            >>> task.priority
            -3
            >>> task.completed  # Falso por padrão
            False
            >>> task.edit(title=None,
                          description='something',
                          status=pmg.COMPLETED)
            >>> task.title  # Sem alterações
            'new title'
            >>> task.description
            'something'
            >>> task.completed
            True
        """
        return super().edit(title, description,
                            priority, status)

    # dunder methods
    def __iter__(self) -> Iterator[Tuple[str, Any]]:
        iterator = []
        iterator.extend([(attr, getattr(self, attr))
                         for attr in self.__slots__])
        iterator.extend([(key, value)
                         for key, value in self.__dict__.items()])
        return iter(iterator)

    def __call__(self,
                 title: Optional[str] = None,
                 descripton: Optional[str] = None,
                 priority: Optional[int] = None,
                 status: Optional[int] = None) -> None:
        """
        Edita os atributos da tarefa.

        Caso algum valor não seja informado, a edição não será feita.

        Args:
            title (str, optional): Novo título. Padrão é None.
            description (str, optional): Nova descrição. Padrão é None.
            priority (int, optional): Nova prioridade. Padrão é None.
            status (int, optional): Novo status. Padrão é None.

        Returns: None

        Examples:
            >>> task = pmg.Task('example')
            >>> task.edit(title='new title', priority=-3)
            >>> task.title
            'new title'
            >>> task.priority
            -3
            >>> task.completed  # Falso por padrão
            False
            >>> task.edit(title=None,
                          description='something',
                          status=pmg.COMPLETED)
            >>> task.title  # Sem alterações
            'new title'
            >>> task.description
            'something'
            >>> task.completed
            True
        """
        return super().edit(title, descripton,
                            priority, status)


__all__: list[str] = ['Task']
