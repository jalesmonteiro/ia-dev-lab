from __future__ import annotations

import pytest

#from src.validador import validar_email
from src.validation import validate_email as validar_email


def test_email_valido_simples():
	assert validar_email("user@example.com") is True


def test_email_valido_com_plus_e_pontos():
	assert validar_email("user.name+tag+sorting@example.co.uk") is True


def test_dominio_invalido():
	assert validar_email("user@-example.com") is False
	assert validar_email("user@example.c") is False


def test_sem_arroba():
	assert validar_email("userexample.com") is False


def test_valor_nulo_e_vazio():
	assert validar_email(None) is False
	assert validar_email("") is False
	assert validar_email("   ") is False


def test_caracteres_invalidos_local():
	assert validar_email("user()@example.com") is False
