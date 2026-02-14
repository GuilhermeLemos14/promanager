"""
Este pacote fornece funcionalidades básicas para gerenciamento
e manuseamento de tarefas e listas de tarefas de forma simples e compreensível.

Classes:
    - Task: Classe que define uma tarefa básica.
    - TaskList: Classe que define uma lista de tarefas básica.
"""

from __future__ import absolute_import

from . import task, tasklist
from .task import Task
from .tasklist import TaskList


__all__ = [
    'task',
    'tasklist',

    'Task',
    'TaskList'
]
