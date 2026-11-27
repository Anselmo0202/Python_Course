lista = ["Vaz", "Daniel", "Igor", "intruso", "Novato"]
narigao = lista[0]
kurttucuruvi = lista[1]
anao = lista[2]

del lista[3]
lista.append("Atrasado")
vacilao = lista.pop()
lista.insert(0, lista[3])

print(lista)
print("narigao: ", narigao)
print("cobain: ", kurttucuruvi)
print("anão: ", anao)
print("último a chegar: ", vacilao)
