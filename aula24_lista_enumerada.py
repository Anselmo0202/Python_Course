lista = ["pombo", "gaviao", "pinguin", "lagosta", "pato"]

# lista_enumerada = enumerate(lista)

for indice, nome in enumerate(lista, start=1):
    print(indice,"-", nome)