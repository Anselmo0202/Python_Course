import os

perguntas = [
    {
        "Pergunta": "Quanto é 2 + 2?",
        "opções": ["1", "4", "3", "5"],
        "resposta": "4",
    },

    {
        "Pergunta": "Quanto é 5 x 5?",
        "opções": ["25", "55", "105", "10"],
        "resposta": "25",
    },
    
    {
        "Pergunta": "Quanto é 10 : 2?",
        "opções": ["2", "1", "5", "0"],
        "resposta": "5",
    }

]

qtd_acertos = 0
for pergunta in perguntas:
    print("\nPergunta: ", pergunta["Pergunta"], "\n")

    for i, opcao in enumerate(pergunta["opções"]):
        print(f"{i})", opcao)

    print()
    escolha = input("Escolha uma opção: ")
    if escolha == pergunta["resposta"]:
        qtd_acertos += 1
        os.system("cls")
        print("\nCorreta! 😎")
    else:
        os.system("cls")
        print("\nIncorreta...🤢")

    print()
    print(f"Parabéns! Você acertou {qtd_acertos} de {len(perguntas)}!")