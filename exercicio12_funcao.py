def mostrar(num):
    num1 = num
    def conta(num1):
        return num * 2, num1 * 3, num1 * 4
    return conta
exibir = mostrar(3)

print(exibir(3))
   

