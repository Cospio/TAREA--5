def contiene_python(frase):
    return "python" in frase.lower()

frase = input("Ingrese una frase: ")
resultado = contiene_python(frase)
print(resultado)