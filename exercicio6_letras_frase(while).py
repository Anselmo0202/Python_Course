frase = "Meu nome é Igor Sales, adoro góticas, guitarra e muito rock n' roll."

i = 0
qtd_apareceu_mais_vezes = 0
letra_apareceu_mais_vezes = ""

while(i < len(frase)):
    letra_atual = frase[i]

    if (letra_atual == " ") or ("," is True) or ("." is True):
        i += 1
        continue

    qtd_vezes_apareceu_atual = frase.count(letra_atual)


    if qtd_apareceu_mais_vezes < qtd_vezes_apareceu_atual:
        qtd_apareceu_mais_vezes = qtd_vezes_apareceu_atual
        letra_apareceu_mais_vezes = letra_atual

    print(letra_atual, "----->", qtd_vezes_apareceu_atual)
    
    i += 1

print("A letra que apareceu mais vezes foi " \
f"'{letra_apareceu_mais_vezes}' que apareceu {qtd_apareceu_mais_vezes}X")