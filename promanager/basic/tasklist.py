"""
Módulo de classe TaskList

Este módulo fornece funcionalidades básicas para
gerenciamento, organização e manuseamento de listas
de tarefas, com uma classe especializada chamada ``TaskList``.

Classes:
    - TaskList: Classe que define uma lista de tarefas básica.
"""

from __future__ import annotations, absolute_import, unicode_literals

from typing import Iterator, Optional, List, Tuple, Any, Union
from random import shuffle
from copy import deepcopy
from typing_extensions import Self, Literal, override
from promanager.basic.task import Task
from promanager.utils import TaskFilter, check_type
from promanager.base.taskelement import TaskElement
from promanager.constants import COMPLETED, UNCOMPLETED, NEUTRAL


slots: Any = set(TaskElement.__slots__)
slots.discard('__dict__')
slots.add('_tasks')
slots = tuple(slots)  # pylint: disable=W0244


class TaskList(TaskElement):
    """
    Lista de tarefas básica.

    Elemento básico com funcionalidades simples e eficientes
    de manuseamento e gerenciamento de tarefas.
    Classe derivada de ``TaskElement``.

    Attributes:
        title (str): O título da lista de tarefas.
        description (str): A descrição da lista de tarefas.
        priority (int): Nível de prioridade da lista.
        status (int): Status geral das tarefas.
        length (int): Número total de tarefas na lista.
        tasks (List[TaskElement]): Lista de tarefas.
        completed (bool): Indica se a lista está concluída.
        uncompleted (bool): Indica se a lista está pendente.
        neutral (bool): Indica se a lista está em progresso.
        custom (bool): Indica se o status da lista é personalizado.
    """

    __slots__: tuple[str, ...] = slots

    @override
    def __init__(self,
                 *tasks: TaskElement,
                 title: Optional[str] = None,
                 description: Optional[str] = None,
                 priority: Optional[int] = None,
                 **kwargs: dict[str, Any]) -> None:
        super().__init__(
            title or '',
            description or '',
            priority or 0,
            UNCOMPLETED,
            **kwargs)

        self._title: str = super().title
        self._description: str = super().description
        self._priority: int = super().priority

        self._tasks: List[TaskElement] = []
        self.tasks.extend(tasks)
        self._status: int = super().status  # important

        self.__dict__ = super().__dict__  # pylint: disable=E1101

    # Docstrings alteradas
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
            >>> tasklist = pmg.TaskList(title='example')
            >>> tasklist.completed, tasklist.uncompleted
            False, True
            >>> tasklist.mark(False)  # Sem alterações
            >>> tasklist.completed, tasklist.uncompleted
            False, True
            >>> tasklist.mark(True)
            >>> tasklist.completed, tasklist.uncompleted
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
            >>> tasklist = pmg.TaskList(title='example')
            >>> tasklist.completed, tasklist.uncompleted
            False, True
            >>> tasklist.reverse_mark()
            >>> tasklist.completed, tasklist.uncompleted
            True, False
            >>> tasklist.reverse_mark()  # Retornando para o orginal
            >>> tasklist.completed, tasklist.uncompleted
            False, True
            >>> tasklist.status = CUSTOM  # Definindo com status personalizado
            >>> tasklist.reverse_mark()
            >>> tasklist.status == CUSTOM  # Permanência do status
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
            >>> tasklist = pmg.TaskList(title='example')
            >>> tasklist.get_status()
            'uncompleted'
            >>> tasklist.status = COMPLETED
            >>> tasklist.get_status()
            'completed'
        """
        return super().get_status()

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
            >>> tasklist = pmg.TaskList(title='example')
            >>> tasklist.edit(title='new title', priority=-3)
            >>> tasklist.title
            'new title'
            >>> tasklist.priority
            -3
            >>> tasklist.completed  # Falso por padrão
            False
            >>> tasklist.edit(title=None,
                          description='something',
                          status=pmg.COMPLETED)
            >>> tasklist.title  # Sem alterações
            'new title'
            >>> tasklist.description
            'something'
            >>> tasklist.completed
            True
        """
        return super().edit(title, description,
                            priority, status)

    # Cópia
    @override
    def copy(self) -> Self:
        """
        Retorna uma cópia da instância.

        Returns:
            Self: Cópia dessa instância.

        Examples:
            >>> tasklist = pmg.TaskList(title='example')
            >>> tasklist2 = tasklist  # Sem o uso de copy
            >>> tasklistcopy = tasklist.copy()
            >>> tasklist.attr = 'example attr'  # Novo atributo
            >>> tasklist2.attr = 'example attr 2'
            >>> tasklistcopy.attr = 'example attr copy'
            >>> tasklist.attr, tasklist2.attr, tasklistcopy.attr
            'example attr 2', 'example attr 2', 'example attr copy'
        """
        tasklist: Self = super().copy()
        tasklist.tasks = deepcopy(self.tasks)
        return tasklist

    # Definição
    def set_all_attr(self, name: str, value: Any) -> None:
        """
        Define um atributo em todas as tarefas da lista com certo valor.

        Define um atributo de nome ``name`` com o valor ``value``
        em todas as tarefas dentro da lista sem alterar os atributos da lista.

        Returns: None

        Args:
            name (str): Nome do atributo que será definido.
            value (Any): Valor a ser atribuído ao atributo.

        Examples:
            >>> # Definição simples para não precisar redefinir
            >>> task = pmg.Task('uncompleted task',
                                status=UNCOMPLETED)
            >>> tasklist = pmg.TaskList(task.copy(), task.copy(),
                                    task.copy(), title='example')
            >>> tasklist.set_all_attr()
        """
        for task in self:
            setattr(task, name, value)

    # Organização
    # Reorganizar por chave
    def sort(self, key: Union[
        Literal['title',
                'description',
                'status',
                'priority'], str], *,
             reverse: bool = False) -> None:
        """
        Reordena a lista de tarefas.

        Utiliza o parâmetro ``key`` com o intuito de reorganizar
        a listagem de tarefas baseado no atributo nomeado
        pelo argumento passado em ``key`` nas tarefas.

        Qualquer outro tipo de reordem fora das opções
        em ``key``, será utilizado sem problemas
        (mesmo com o risco de retornar uma exceção).

        Args:
            key (str): Atributo/chave usada para a reordem. As opções incluem:
                'title': Título da tarefa/lista;
                'description': Descrição da tarefa/lista;
                'status': Status da tarefa/lista;
                'priority': Prioridade da tarefa/lista.
            reverse (bool, optional): Se a ordem inverterá-se.
                Padrão é False.

        Raises:
            ValueError: Se o atributo ``key`` não se encontra
                em todas as tarefas.
            TypeError: Se o tipo de ``key`` é inválido ou
                há uma invalidação inesperada.

        Returns: None
        """
        check_type(key, str)

        tp = ''
        if key not in {'title', 'description', 'priority', 'status'}:
            bfrtp = ''
            for task in self:
                if not hasattr(task, key):
                    raise ValueError(
                        'Atributo não encontrado:'
                        f'{key.lower()}')

                tp = getattr(task, key)

                if tp != bfrtp != '':
                    raise TypeError(
                        'Tipo inválido inesperado:'
                        f'{type(tp)}')

                bfrtp = tp

            del bfrtp
            tp = tp.__class__.__name__

        def fltr(obj: object, name: str) -> Any:
            ''' ... '''
            if hasattr(obj, name):
                return getattr(obj, name)

        self._tasks = sorted(self,
                             key=lambda task:
                             fltr(task, key.lower()),
                             reverse=reverse)

    # Reorganizar aleatoriametne
    def randomize(self, n: int = 1, /) -> None:
        """
        Embaralha a lista de tarefas.

        Reorganiza aleatoriamente a lista de tarefas
        e as listas dentro da mesma ``n`` vezes.

        Args:
            n (int): Número de vezes que a reordem será realizada.

        Returns: None
        """
        for _ in range(n):
            for task in self:
                if isinstance(task, TaskList):
                    task.randomize(n)

            old_tasks = self.tasks.copy()
            while self._tasks == old_tasks:
                shuffle(self.tasks)

    # Pesquisa
    def search(self,
               attr: Union[Literal['title', 'description',
                                   'status', 'priority',
                                   'length'], str],
               value: Any) -> int:
        """
        Procura uma tarefa que tenha um atributo com tal valor.

        Retorna o índice de uma tarefa/lista que tenha o atributo
        definido em ``attr`` com tal valor definido por ``value``.

        Caso a tarefa não seja encontrada, retornará ``-1``.

        Opções de pesquisa (``attr``):
            ``'title'``: Título da tarefa/lista;
            ``'description'``: Descrição da tarefa/lista;
            ``'status'``: Status da tarefa/lista;
            ``'priority'``: Prioridade da tarefa/lista;
            ``'length'``: Quantidade de tarefas/listas em uma lista.

        Qualquer outro tipo de pesquisa fora das opções
        especificadas, será utilizado sem problemas
        (mesmo com o risco de não encontrar).

        Args:
            attr (str): Atributo a ser pesquisado na lista.
            value (Any): Valor procurado do atributo.

        Returns:
            int: Índice da tarefa/lista achada, ou -1 se não encontrada.

        Examples:
            >>> task = pmg.Task('example', priority=4)  # Índice 0
            >>> task2 = pmg.Task('example 2', status=COMPLETED)  # Índice 1
            >>> task3 = pmg.Task('example 3', 'example description',
                                 priority=7)  # Índice 2
            >>> task2.new_attr = ...  # Sim, isso funciona
            >>> tasklist = pmg.TaskList(task, task2, task3, title='example tl')
            >>> (tasklist.search('title', 'example'),
                 tasklist.search('description',
                                 'another description'),  # Não encontrado
                 tasklist.search('description', 'example description'))
            0, -1, 2
            >>> (tasklist.search('priority', 4),
                 tasklist.search('priority', 7),
                 tasklist.search('status', COMPLETED),
                 tasklist.search('new_attr', ...))  # Ellipsis também é válido
            0, 2, 1, 1
        """
        check_type(attr, str)
        for index, task in enumerate(self):
            match attr.lower():
                case 'title' \
                    if isinstance(value, str) and \
                        task.title.lower() == value.lower():
                    return index

                case 'description' \
                    if isinstance(value, str) and \
                        task.description.lower() == value.lower():
                    return index

                case 'status' if task.status == value:
                    return index

                case 'priority' if task.priority == value:
                    return index

                case 'length' \
                    if isinstance(task, TaskList) and \
                        task.length == value:
                    return index

                case _ if hasattr(task, attr) and getattr(task, attr) == value:
                    return index

        return -1

    # Retorno
    def filter(self,
               status: Tuple[bool, bool, bool, bool] =
               (True, True, True, True),
               classtype: Tuple[bool, bool] = (True, True),
               funcfilter:
               Optional[TaskFilter] = None) -> Self:
        """
        Retorna uma filtragem das tarefas.

        Este método filtra as tarefas de acordo com algumas
        definições simples de parâmetro: Duas tuplas com valores
        booleanos, sendo uma filtragem de status (``status``), e a outra,
        de classe ou tipo (``classtype``).

        Você também pode adicionar um filtro auxiliar
        para uma filtragem mais específica.

        Ponto importante: Provavelmente, essa
        funcionalidade pode causar lentidão.

        Args:
            status (Tuple[bool, bool, bool, bool], optional):
                Filtragem de Status:
                    1. UNCOMPLETED
                    2. COMPLETED
                    3. NEUTRAL
                    4. CUSTOM
            classtype (Tuple[bool, bool], optional):
                Filtragem de Tipo:
                    1. Task
                    2. TaskList
            funcfilter (TaskFilter, optional):
                Filtro adicional auxiliar.
                Padrão é None.

        Returns:
            Self: Cópia dessa instância com a filtragem aplicada.
        """
        tl: Self = self.copy()

        uncompleted, \
            completed, \
            neutral, \
            custom = status
        tasks, \
            tasklists = classtype

        tl.tasks = [
            task
            for task in self
            if ((isinstance(task, Task) and tasks) or
                (isinstance(task, TaskList) and tasklists)) and
            ((task.completed and completed) or
             (task.uncompleted and uncompleted) or
             (task.neutral and neutral) or
             (task.custom and custom))
        ]

        del completed, uncompleted, neutral, tasks, tasklists

        if funcfilter is not None:
            tl.tasks = list(filter(funcfilter, tl.tasks))

        return tl

    # Substituição
    def replace(self, first: int, second: int, /) -> None:
        """
        Substitui um elemento da lista por outro.

        O índice especificado em ``first`` é substituído pelo elemento
        do índice especificado em ``second``, como uma troca de valores,
        ambos os índices teriam os valores trocados.

        Ponto importante: Essa funcionalidade não funcionaria como
        ``tasklist[first] = second``.

        Em resumo, o primeiro índice (``first``) terá o seu valor substituído
        pelo item do segundo índice (``second``), e vice-versa.

        Args:
            first (int): Primeiro índice que sofrerá a troca.
            second (int): Segundo índice que sofrerá a troca.

        Raises:
            TypeError: Se algum dos argumentos não for um número inteiro.

        Returns: None
        """
        check_type(first, int)
        check_type(second, int)

        task1: TaskElement = self[first].copy()
        task2: TaskElement = self[second].copy()
        self[first] = task2
        self[second] = task1

    # Propriedades
    # length
    @property
    def length(self) -> int:
        """ Quantidade de tarefas/listas dentro da lista. (int) """
        if not hasattr(self, '_tasks'):
            self._tasks = []
        return len(self._tasks)

    # status
    @override
    @property
    def status(self) -> int:
        if not bool(self.tasks):
            return COMPLETED
        value: int = -1

        for task in self:
            check_type(task, TaskElement, unexpected=True)
            if task.status not in {COMPLETED, UNCOMPLETED, NEUTRAL}:
                return task.status

            if value != -1 and \
                    (task.status != value or task.status == NEUTRAL):
                return NEUTRAL
            value = task.status
        return value

    @status.setter
    def status(self, value: int, /) -> None:
        check_type(value, int)

        if value < 0:
            raise ValueError(f'Valor menor que zero: {value}')

        for task in self:
            task.status = value
        self._status = value

    # tasks
    @property
    def tasks(self) -> List[TaskElement]:
        """ Tarefas dentro da lista. (List[TaskElement]) """
        if not hasattr(self, '_tasks'):
            self._tasks = []
        return self._tasks

    @tasks.setter
    def tasks(self, value: List[TaskElement]) -> None:
        if not all(isinstance(task, TaskElement) for task in value):
            raise TypeError('Algum elemento tem tipo inválido')
        self._tasks = value

    @tasks.deleter
    def tasks(self) -> None:
        self._tasks = []

    # dunder methods
    # Comportamentos de acesso e definição de elementos
    def __getitem__(self, index: int, /) -> TaskElement:
        return self.tasks[index]

    def __setitem__(self, index: int, value: TaskElement, /) -> None:
        check_type(value, TaskElement)

        self.tasks[index] = value

    def __delitem__(self, index: int, /) -> None:
        del self.tasks[index]

    # Operadores
    def __ilshift__(self, shifts: int, /) -> Self:
        for _ in range(shifts):
            self._tasks.insert(0, self._tasks.pop())

        return self

    def __irshift__(self, shifts: int, /) -> Self:
        for _ in range(shifts):
            self._tasks.append(self._tasks.pop(0))

        return self

    # Conversão
    def __complex__(self) -> complex:
        return complex(self.length)

    def __float__(self) -> float:
        return float(self.length)

    def __int__(self) -> int:
        return int(self.length)

    def __iter__(self) -> Iterator[TaskElement]:
        return iter(self.tasks)

    @override
    def __str__(self) -> str:
        return (f'{self.__class__.__name__}'
                f'{(self._title,
                    self._description
                    if self._description
                    else '<No Description Provided>',
                    self.priority,
                    self.get_status(),
                    self.length,
                    self.__dict__)}')

    # Outros
    def __call__(self, *tasks: TaskElement) -> None:
        self.tasks.extend(tasks)

    def __contains__(self, value: TaskElement, /) -> bool:
        return value in self._tasks

    def __len__(self) -> int:
        return self.length

    @override
    def __repr__(self) -> str:
        return (f'{self.__class__.__name__}'
                f'(title={self._title!r}, '
                f'description={self._description!r}, '
                f'priority={self.priority!r}, '
                f'status={self.status!r}, '
                f'length={self.length!r}, '
                f'tasks={self._tasks!r})')


__all__: list[str] = ['TaskList']
