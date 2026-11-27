print("Olá! Por favor digite seu nome e idade:\n")


print("Nome: ")
nome = input()

print("\n")

print("Idade: ")
idade = int(input())
print("\n\n")

if(nome and idade and type(nome)==str and type(idade)==int):
    print(f"Seu nome é: ", nome)
    print("\n")

    print(f"Seu nome invertido é: {nome[::-1]}")
    print("\n")


    print(f"Seu nome contém espaços?")
    if (" " in nome):
        print("Sim.")
        print("\n")

    else:
        print("Não.")
        print("\n")

    print(f"Seu nome possui {len(nome)} Caractéres")
    print("\n")

    print(f"A primeira letra do seu nome é: {nome[0]}")
    print("\n")

    print(f"A última é: {nome[-1]}")
    print("\n")



elif(type(nome)!=str or type(idade)!=int):
    print("ERRO!, tente novamente com apenas NUMEROS para idade e LETRAS para nome.")
