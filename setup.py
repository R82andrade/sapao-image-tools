"""Compatibilidade: a configuração principal vive no pyproject.toml.

Este arquivo existe para ferramentas antigas que ainda chamam
``python setup.py ...``; ele apenas delega para o setuptools,
que lê os metadados do pyproject.toml.
"""

from setuptools import setup

setup()
