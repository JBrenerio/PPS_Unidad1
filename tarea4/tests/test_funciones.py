# test_funciones.py Tarea 4. Practica Evaluacion UD1
# Autor: Juan Brenes
# Test con unittest de esBinario, estaEnRango y estaEnLista

import unittest

from src.binario import esBinario
from src.lista import estaEnRango, estaEnLista

class TestEsBinario(unittest.TestCase):

	def test_binarios_validos(self):
		self.assertTrue(esBinario("1001"))
		self.assertTrue(esBinario("0"))
		self.assertTrue(esBinario("1"))

	def test_texto_no_binario(self):
		self.assertFalse(esBinario("Hola"))
		self.assertFalse(esBinario("102"))

	def test_cadena_vacia(self):
		self.assertFalse(esBinario(""))

	def test_espacios_y_simbolos(self):
		self.assertFalse(esBinario(" 101"))
		self.assertFalse(esBinario("10 1"))
		self.assertFalse(esBinario("-101"))
		self.assertFalse(esBinario("0b101"))

	def test_tipos_incorrectos(self):
		self.assertFalse(esBinario(101))
		self.assertFalse(esBinario(None))
		self.assertFalse(esBinario(["1", "0"]))

class TestEstaEnRango(unittest.TestCase):

	def test_dentro_del_rango(self):
		self.assertTrue(estaEnRango(10, 1, 20))

	def test_limites_incluidos(self):
		self.assertTrue(estaEnRango(1, 1, 20))
		self.assertTrue(estaEnRango(20, 1, 20))

	def test_fuera_del_rango(self):
		self.assertFalse(estaEnRango(0, 1, 20))
		self.assertFalse(estaEnRango(21, 1, 20))
		self.assertFalse(estaEnRango(-5, 1, 20))

	def test_minimo_mayor_que_maximo(self):
		self.assertFalse(estaEnRango(10, 20, 1))

	def test_tipos_incorrectos(self):
		with self.assertRaises(TypeError):
			estaEnRango("5", 1, 20)
		with self.assertRaises(TypeError):
			estaEnRango(None, 1,20)


class TestsEstaEnLista(unittest.TestCase):

	def setUp(self):
		self.lista = [6, 14, 11, 3, 2, 1, 15, 19]

	def test_valor_en_la_lista(self):
		self.assertTrue(estaEnLista(6, self.lista))
		self.assertTrue(estaEnLista(19, self.lista))

	def test_valor_fuera_de_la_lista(self):
		self.assertFalse(estaEnLista(5, self.lista))

	def test_texto_en_lugar_de_numero(self):
		self.assertFalse(estaEnLista("6", self.lista))

	def test_lista_vacia(self):
		self.assertFalse(estaEnLista(6, []))

	def test_lista_no_valida(self):
		with self.assertRaises(TypeError):
			estaEnLista(6, None)

if __name__ == "__main__":
		unittest.main()
