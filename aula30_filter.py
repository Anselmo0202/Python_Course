def print_iter(i):
    for item in i:
        print(item["nome"])
    print("")


original_band_list = [
{"nome": "Sacramentum", "tipo": "Black Metal"},
{"nome": "Metallica", "tipo": "Thrash Metal"},
{"nome": "Sodom", "tipo": "Thrash Metal"},
{"nome": "Dissection", "tipo": "Black Metal"},
{"nome": "Sepultura", "tipo": "Thrash Metal"},
{"nome": "Obituary", "tipo": "Death Metal"},
]

only_death = [
    i for i in original_band_list
    if i["tipo"] == "Death Metal"
]

only_black = [
    i for i in original_band_list
    if i["tipo"] == "Black Metal"
]

only_thrash = [
    i for i in original_band_list
    if i["tipo"] == "Thrash Metal"
]

resp = input("Qual estilo de metal? ")
if resp in ["death", "death metal"]:
    print_iter(only_death)

elif resp in ["black", "black metal"]:
    print_iter(only_black)

elif resp in ["thrash", "thrash metal"]:
    print_iter(only_thrash)