# binario.py
# pedr numero binario y mostrar en decimal

def esBinario(strbinario):
	"""Devuelve True si la cadena solo contiene 0 y 1"""
	if not isinstance(strbinario, str) or strbinario == "":
		return False
	for caracter in strbinario:
		if caracter not in "01":
			return False
	return True

def main():
	print("Conversor de binario a decimal")
	print("Juan Brenes")
	numero = input("Introduce un numero binario: ").strip()
	if esBinario(numero):
		print(f"El numero {numero} en decimal es {int(numero, 2)}")
	else:
		print(f"Error: '{numero}' no es un numero binario.")

if __name__ == "__main__":
	main()
