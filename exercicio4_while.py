nome = "Felipe Anselmo"
indice = 0
tam_nome = len(nome)
novo_nome = ""

print(nome)
print(tam_nome)

while(indice < len(nome)):
    letra = (nome[indice])
    novo_nome += f"_{letra}"
    indice += 1

novo_nome += "_"
print(novo_nome)