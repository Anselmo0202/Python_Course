# copy, sorted, produtos.sortMore actions

# Exercícios
# Aumente os preços dos produtos a seguir em 10% (ok)
# Gere novos_produtos por deep copy (cópia profunda)
import copy

produtos = [
    {'nome': 'Produto 5', 'preco': 10.00},
    {'nome': 'Produto 1', 'preco': 22.32},
    {'nome': 'Produto 3', 'preco': 10.11},
    {'nome': 'Produto 2', 'preco': 105.87},
    {'nome': 'Produto 4', 'preco': 69.90},
]


novos_produtos = [
    {**p, "preco": round(p["preco"] * 1.1, 2)}
    for p in copy.deepcopy(produtos)
]

produtos_ord_by_name = sorted(
    produtos, key = lambda p: p["nome"]
)

produtos_ord_by_price = sorted(
    produtos, key = lambda p: p["preco"]
)

print("ORIGINAL:")
print(*produtos, sep= "\n")
print()
print("AUMENTO DE PREÇO:")
print(*novos_produtos, sep= "\n")
print()
print("POR NOME:")
print(*produtos_ord_by_name, sep= "\n")
print()
print("POR PRECO:")
print(*produtos_ord_by_price, sep= "\n")



# Ordene os produtos por nome decrescente (do maior para menor)
# Gere produtos_ordenados_por_nome por deep copy (cópia profunda)More actions

# Ordene os produtos por preco crescente (do menor para maior)
# Gere produtos_ordenados_por_preco por deep copy (cópia profunda)