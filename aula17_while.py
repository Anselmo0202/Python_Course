#ctrl c = interrompe o terminal

num = 0

while num < 10:
    num = int(input("Digite um numero: "))
    print(f"Seu número é {num}")

    if (num > 10):
        print("Passou de dez.")
        break