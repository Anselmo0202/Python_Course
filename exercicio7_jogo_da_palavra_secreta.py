secret = "Australopiteco".lower()
acertos = ""
num_guesses = 0

print("Bem vindo(a) ao jogo da palavra secreta! \nDescubra qual é a palavra!\n")

while True:


    i = input("Digite uma letra apenas: ").lower()
    num_guesses += 1
    
    if len(i) > 1:
       print("Digite apenas uma letra!")
       continue

    if i in secret:
        acertos += i

    palavra_formada = ""
    for mask in secret:
        if(mask in acertos):
            palavra_formada += mask
        else:
            palavra_formada += "*"

    import os
    os.system('cls')
    print("Palavra Formada: ", palavra_formada)
    print("Tentativas: ", num_guesses)

    if palavra_formada == secret:
        print("Você descobriu!")
        print("A palavra era: ", palavra_formada)
        acertos = ""
        num_guesses = 0