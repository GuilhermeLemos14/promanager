"""
Módulo de classe ``TaskElement``.

Este módulo fornece funcionalidades fundamentais para gerenciamento
de tarefas e listas de tarefas utilizando uma classe abstrata especializada
denominada ``TaskElement``.

Classes:
    - TaskElement: Classe ABC que define uma tarefa ou lista de tarefas.
"""

from __future__ import annotations, absolute_import, unicode_literals

from abc import ABC
from copy import deepcopy
from typing import Optional, Any
from typing_extensions import Self
from promanager.utils import check_type
from promanager.constants import UNCOMPLETED, COMPLETED, NEUTRAL


class TaskElement(ABC):
    """
    Classe base abstrata para as classes Task, TaskList e seus derivados.

    Elemento fundamental para o manuseamento e gerenciamento
    de tarefas de forma simples e eficiente.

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

    __slots__: tuple[str, ...] = (
        '_title',
        '_description',
        '_priority',
        '_status',
        '__dict__')

    def __init__(self,
                 title: str,
                 description: Optional[str] = None,
                 priority: Optional[int] = None,
                 status: Optional[int] = None,
                 **kwargs: dict[str, Any]) -> None:
        self._title = self.title = title or ''
        self._description = self.description = description or ''
        self._priority = self.priority = priority or 0
        self._status = self.status = status or UNCOMPLETED

        self.__dict__ = deepcopy(kwargs)

    # Conclusão
    def mark(self, value: bool, /) -> None:
        """
        Altera o status de conclusão.

        Caso ``value`` seja True, a tarefa concluirá-se,
        o contrário acontece caso o ``value`` seja False.

        Args:
            value (bool): Define se a tarefa será concluída ou não.

        Returns: None

        Examples:
            >>> task = pmg.TaskElement('example')  # Sua classe
            >>> task.completed, task.uncompleted  # Incompleto por padrão
            False, True
            >>> task.mark(False)  # Sem alterações
            >>> task.completed, task.uncompleted
            False, True
            >>> task.mark(True)
            >>> task.completed, task.uncompleted
            True, False
        """
        check_type(value, bool)

        self.status = COMPLETED if value else UNCOMPLETED

    def reverse_mark(self) -> None:
        """
        Inverte o status de conclusão.

        Caso a tarefa esteja concluída, ela será
        marcada como não concluída e vice-versa.

        Se a tarefa estiver com um status diferente de completo
        e incompleto, o status de conclusão permanecerá o mesmo.

        Returns: None

        Examples:
            >>> task = pmg.TaskElement('example')  # Sua classe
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
        if self.status in {COMPLETED, UNCOMPLETED}:
            # self.uncompleted é o mesmo que not self.completed :3
            return self.mark(self.uncompleted)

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
            >>> task = pmg.TaskElement('example')  # Sua classe
            >>> task.get_status()
            'uncompleted'
            >>> task.status = COMPLETED
            >>> task.get_status()
            'completed'
        """
        return {
            UNCOMPLETED: 'uncompleted',
            COMPLETED: 'completed',
            NEUTRAL: 'neutral'
        }.get(self.status, 'custom')

    # Cópia
    def copy(self) -> Self:
        """
        Retorna uma cópia da instância.

        Returns:
            Self: Cópia dessa instância.

        Examples:
            >>> task = pmg.TaskElement('example')  # Sua classe
            >>> task2 = task  # Sem o uso de copy
            >>> taskcopy = task.copy()
            >>> task.attr = 'example attr'  # Novo atributo
            >>> task2.attr = 'example attr 2'
            >>> taskcopy.attr = 'example attr copy'
            >>> task.attr, task2.attr, taskcopy.attr
            'example attr 2', 'example attr 2', 'example attr copy'
        """
        task: Self = self.__class__(title='')

        task.title = self.title
        task.description = self.description
        task.priority = self.priority
        task.__dict__ = deepcopy(self.__dict__)

        return task

    # Edição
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
            >>> task = pmg.TaskElement('example')  # Sua classe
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
        if title is not None:
            check_type(title, str)
            self._title = self.title = title

        if description is not None:
            check_type(description, str)
            self._description = self.description = description

        if priority is not None:
            check_type(priority, int)
            self._priority = self.priority = priority

        if status is not None:
            check_type(status, int)
            self._status = self.status = status

    # Propriedades
    # completed
    @property
    def completed(self) -> bool:
        """ Se a tarefa está concluída. (bool) """
        return self.status == COMPLETED

    @completed.setter
    def completed(self, value: bool, /) -> None:
        self.mark(value)

    # custom
    @property
    def custom(self) -> bool:
        """ Se o status da tarefa é personalizado. (bool) """
        return self.status not in {UNCOMPLETED, COMPLETED, NEUTRAL}

    # description
    @property
    def description(self) -> str:
        """ Descrição da tarefa. (str) """
        if not hasattr(self, '_description'):
            self._description = ''
        return self._description

    @description.setter
    def description(self, value: str, /) -> None:
        check_type(value, str)

        self._description = value.strip() or ''

    @description.deleter
    def description(self) -> None:
        self._description = ''

    # neutral
    @property
    def neutral(self) -> bool:
        """ Se a tarefa está em progresso. (int) """
        return self.status == NEUTRAL

    @neutral.setter
    def neutral(self, value: bool, /) -> None:
        self.status = NEUTRAL if value else self.status

    # priority
    @property
    def priority(self) -> int:
        """ Grau/Nível de prioridade. (int) """
        if not hasattr(self, '_priority'):
            self._priority = 0
        return self._priority

    @priority.setter
    def priority(self, value: int, /) -> None:
        check_type(value, int)

        self._priority = value or 0

    @priority.deleter
    def priority(self) -> None:
        self._priority = 0

    # status
    @property
    def status(self) -> int:
        """ Status da tarefa. (int) """
        if not hasattr(self, '_status'):
            self._status = 0
        return self._status

    @status.setter
    def status(self, value: int, /) -> None:
        check_type(value, int)

        if value < 0:
            raise ValueError(f'Valor menor que zero: {value}')

        self._status = value

    # title
    @property
    def title(self) -> str:
        """ Título da tarefa. (str) """
        if not hasattr(self, '_title'):
            self._title = ''
        return self._title

    @title.setter
    def title(self, value: str, /) -> None:
        check_type(value, str)

        self._title = value.strip() or ''

    # uncompleted
    @property
    def uncompleted(self) -> bool:
        """ Se a tarefa não está concluída. (bool) """
        return self.status == UNCOMPLETED

    @uncompleted.setter
    def uncompleted(self, value: bool, /) -> None:
        self.mark(not value)

    # dunder methods
    # Atributos
    def __delattr__(self, name: str, /) -> None:
        if name in self.__slots__:
            raise AttributeError(
                ('Não é possível deletar '
                 f'atributos em __slots__: {name}'))
        super().__delattr__(name)

    def __getattribute__(self, name: str, /) -> Any:
        # Anti-erros
        return super().__getattribute__(name)

    def __setattr__(self, name: str, value: Any, /) -> None:
        prop = getattr(self.__class__, name, None)

        if name in self.__slots__:
            return super().__setattr__(name, value)
        elif isinstance(prop, property) and prop.fset is not None:
            return prop.fset(self, value)
        self.__dict__[name] = value

    # Conversão
    def __bool__(self) -> bool:
        return self.completed

    def __str__(self) -> str:
        return (f'{self.__class__.__name__}'
                f'{(self._title,
                    self._description
                    if self._description
                    else '<No Description Provided>',
                    self.priority,
                    self.get_status(),
                    self.__dict__)}')

    # Representação
    def __repr__(self) -> str:
        representation: str = (f'{self.__class__.__name__}'
                               f'(title={self._title!r}, '
                               f'description={self._description!r}, '
                               f'priority={self._priority!r}, '
                               f'status={self.status!r}')
        for key, value in self.__dict__.items():
            representation += f', {key!r}={value!r}'
        representation += ')'
        return representation


__all__: list[str] = ['TaskElement']
