# test_funciones.py - Tarea 5. Practica de Evaluacion UD1
# Autor: Juan Brenes
# Test con pytest de esBinario, estaEnRango y estaEnLista

import pytest

from src.binario import esBinario
from src.lista import estaEnRango, estaEnLista

@pytest.mark.parametrize("cadena", ["1001", "0", "1"])
def test_esbinario_validos(cadena):
	assert esBinario(cadena) is True

@pytest.mark.parametrize("cadena", ["Hola", "102", "", " 101", "10 1", "-101", "0b101"])
def test_esbinario_no_validos(cadena):
	assert esBinario(cadena) is False

@pytest.mark.parametrize("dato", [101, None, ["1", "0"]])
def test_esbinario_tipos_incorrectos(dato):
	assert esBinario(dato) is False

@pytest.mark.parametrize("valor", [10, 1, 20])
def test_rango_dentro(valor):
	assert estaEnRango(valor, 1, 20) is True

@pytest.mark.parametrize("valor", [0, 21, -5])
def test_rango_fuera(valor):
	assert estaEnRango(valor, 1, 20) is False

def test_rango_minimo_mayor_que_maximo():
	assert estaEnRango(10, 20, 1) is False

@pytest.mark.parametrize("dato", ["5", None])
def test_rango_tipos_incorrectos(dato):
	with pytest.raises(TypeError):
		estaEnRango(dato, 1, 20)


@pytest.fixture
def lista():
	return [6, 14, 11, 3, 2, 1, 15, 19]

@pytest.mark.parametrize("valor",[6, 19])
def test_lista_contiene(lista, valor):
	assert estaEnLista(valor, lista) is True

@pytest.mark.parametrize("valor", [5, "6"])
def test_lista_no_contiene(lista, valor):
	assert estaEnLista(valor, lista) is False

def test_lista_vacia():
	assert estaEnLista(6, []) is False

def test_lista_no_valida():
	with pytest.raises(TypeError):
		estaEnLista(6, None)
