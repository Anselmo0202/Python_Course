letras = set()
while True:
    letra = input("Digite um letra: ")
    letras.add(letra.lower())

    if "l" in  letras:
        print("Parabens vc encontrou a letra")
        break

    print(letras)