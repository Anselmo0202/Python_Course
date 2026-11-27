import os
lista = []

while True:
    
    ###################################################### main

    print("O que deseja fazer na sua lista de compras?")
    awnser = input("(adicionar)\n" "(mostrar)\n" "(apagar)\n")

    ############################################################ add

    if awnser == ("adicionar"):
        os.system("cls")
        item = input("Item: ")
        lista.append(item)
        os.system("cls")
        print("Item adicionado a lista com êxito!\n")
        print("Você digitou algo errado!")

    ############################################################ show

    elif awnser == ("mostrar"):
        os.system("cls")
        if len(lista) == 0:
            print("Nada para listar...\n")
        
        for i, item in enumerate(lista, start=0):
            print(i, item, "\n")

    ############################################################# delete

    elif awnser == ("apagar"):
        os.system("cls")
        str_indice = input("Escolha o indice para apagar: ")

        try:
            indice = int(str_indice)
            del lista[indice]
            os.system("cls")
            print("Item apagado da lista com êxito!\n")

        except ValueError:
            os.system("cls")
            print("Não foi possível apagar este índice pois ele não é um número!\n")

        except IndexError:
            os.system("cls")
            print("Não foi possível apagar este índice pois ele ainda não existe!\n")

        except Exception:
            os.system("cls")
            print("Não foi possível apagar este índice!\n")

    else:
        os.system("cls")
        print("Você digitou algo errado!\n")


