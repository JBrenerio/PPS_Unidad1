# lista.py
# Juan Brenes
# Comprueba si un numero del 1 al 20 esta en un lista

def estaEnRango(valor, minimo, maximo):
	"""Devuelve True si valor esta entre minimo y maximo (incluidos)"""
	return minimo <= valor <= maximo

def estaEnLista(valor, lista):
	"""Devuelve True si valor esta dentro de la lista"""
	return valor in lista

def main():
	print("Tarea3 - comprobar un numero en una lista")
	print("Juan Brenes\n")
	lista = [6, 14, 11, 3, 2, 1, 15, 19]
	try:
		numero = int(input("Introduce un numero del 1 al 20: "))
	except ValueError:
		print("Error: no has introducido un numero entero")
		return
	if not estaEnRango(numero, 1, 20):
		print(f"Error: {numero} no esta entre 1 y 20.")
	elif estaEnLista(numero, lista):
		print(f"El numero {numero} esta en la lista {lista}")
	else:
		print(f"El numero {numero} no esta en la lista {lista}")

if __name__ == "__main__":
	main()
