"""
Promanager
----------
Pacote com diversas funcionalidades de gerenciamento de tarefas,
desde o básico até o mais avançado.

Submódulos:
    - base: Elementos fundamentais e abstratos.
    - basic: Implementações básicas de tarefas e listas.
    - utils: Utilitários para filtragem e status.
    - constants: Constantes de status.

Classes principais:
    - Task: Define uma tarefa básica.
    - TaskList: Define uma lista de tarefas.
"""

from __future__ import absolute_import

from . import base, basic, utils, constants
from .base.taskelement import TaskElement
from .basic.task import Task
from .basic.tasklist import TaskList
from .utils import (TaskFilter, TaskStatus, TaskListStatus,
                    TaskStatusNames, TaskListStatusNames)
from .constants import UNCOMPLETED, COMPLETED, NEUTRAL


__all__ = [
    'base',
    'basic',

    'utils',
    'constants',

    'TaskElement',
    'Task',
    'TaskList',

    'TaskFilter',

    'TaskStatus',
    'TaskListStatus',

    'TaskStatusNames',
    'TaskListStatusNames',

    'UNCOMPLETED',
    'COMPLETED',
    'NEUTRAL'
]

__version__ = '0.1.0'
