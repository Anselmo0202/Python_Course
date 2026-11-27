import random

for _ in range(10):
     
    nine = ""
    for i in range(9):
        nine += str(random.randint(0, 9))


    regress = 10

    print(nine)

    result1 = 0
    for num in nine:
        result1 += int(num) * regress
        regress -= 1

    num1 = (result1 * 10) % 11
    num1 = num1 if num1 <= 9 else 0


    ######################################

    ten = nine + str(num1)
    regress2 = 11

    result2 = 0
    for num in ten:
        result2 += int(num) * regress2
        regress2 -= 1
    num2 = (result2 * 10) % 11
    num2 = num2 if num2 <= 9 else 0

    novo_cpf = f"{nine}{num1}{num2}"

    print(novo_cpf)


        
