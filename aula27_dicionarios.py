rus = {
    "Palavra": "Da",
    "Tradução": "Sim",

}

print(rus)
print(rus.get("Palavra"))
print(rus.get("Tradução"))

rus.update({
    "Palavra": "Nie",
    "Tradução": "Não"
})
print(rus)
print(rus.get("Palavra"))
print(rus.get("Tradução"))

