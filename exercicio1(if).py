primeirovalor = int(input("digite um valor: "))
segundovalor = int(input("didte outro valor: "))

if primeirovalor == segundovalor:
    print("os valores sao iguais")
elif primeirovalor < segundovalor:
    print(segundovalor, " é maior que ",primeirovalor)
elif primeirovalor > segundovalor:
    print(primeirovalor," é maior que ",segundovalor)
else:
    print("erro, valores incompativeis")
