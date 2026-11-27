print("Olá! Seja bem vindo!\n")

hora = float(input("Qual seria a hora atual? "))

if(hora <= 12.00 and hora >= 0):
    print("\tBom dia!")

elif(hora >= 12.00 and hora <=17.00):
    print("\tBoa tarde!")

else:
    print("\tBoa noite!")


num = int(input("escolha um número: "))

if(num % 2 == 0):

    print("este numero é par.")
else:
    print("este numero é impar.")


nome = input("Agora digite seu nome: ")
tam_nome = len(nome)

if(tam_nome <= 4 and tam_nome >= 2):
    print("Seu nome é curto.")

elif(tam_nome >= 5 and tam_nome <= 6):
    print("Seu nome é médio.")

elif(tam_nome > 6):
    print("Seu nome é longo.")

else:
    print("Seu nome é estranho...")





