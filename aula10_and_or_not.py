entrada = input("[E]entrar  [S]sair: ")

if(entrada == "S" or entrada == "s"):
    print("você saiu")

if(entrada == "E" or entrada == "e"):

    senha_digitada = int(input("senha: "))
    senha_real = int(12345678)

if(senha_digitada == senha_real):
    print("você entrou")

if(senha_digitada != senha_real):
    print("senha incorreta")

