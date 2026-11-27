def mult(num1, num2):
    return num1 * num2
    print(calculo)

def detect(result):
    if result % 2 == 0:
        print("Este número é par!")
    else:
        print("Este número é ímpar!")


num1 = int(input("Digite um numero: "))
num2 = int(input("Digite seu multiplicador: "))
result = mult(num1, num2)
print("Resultado: ", result)
detect(result)