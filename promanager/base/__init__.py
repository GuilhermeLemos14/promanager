"""
Este pacote é a base de tudo, contendo
funcionalidades fundamentais do Promanager.

Classes:
    - TaskElement: Classe que define um elemento de tarefa ou lista de tarefas.
"""

from __future__ import absolute_import

from . import taskelement
from .taskelement import TaskElement


__all__: list[str] = [
    'taskelement',

    'TaskElement'
]
