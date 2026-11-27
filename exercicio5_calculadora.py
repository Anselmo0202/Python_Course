while True:
    numero1 = input("Digite um número: ")
    numero2 = input("Digite outro número: ")
    operador = input("Digite o operador (+-*/): ")

    numeros_valid = None
    num1_float = 0
    num2_float = 0

    try:
        num1_float = float(numero1)
        num2_float = float(numero2)
        numeros_valid = True

    except:
        numeros_valid = None


        if numeros_valid is None:
            print("Um ou ambos os números digitados são inválidos.")
            continue

        operadores_permitidos = "+-*/"

        if operador not in operadores_permitidos:
            print("Operador inválido.")

        if len(operador) > 1:
            print("Digite apenas um operador.")


    print("realizando sua conta, confira o resultado abaixo:\n")
    if operador == "+":
            print(num1_float + num2_float)

    elif operador == "-":
            print(num1_float - num2_float)

    elif operador == "*":
            print(num1_float * num2_float)
        
    elif operador == "/":
            print(num1_float / num2_float)


    sair = input("Deseja sair? [s]sim: ")
    sair = sair.lower().startswith("s" or "S")
    if sair is True:
        break