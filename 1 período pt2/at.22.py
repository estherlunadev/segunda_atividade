valor = input("Digite um valor: ")

try:
    num = int(valor)
    if num > 10:
        print("Alto")
    else:
        print("Baixo")
except:
    print("Entrada inválida")