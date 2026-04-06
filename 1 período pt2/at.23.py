n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

restos = [n1 % 3, n2 % 3, n3 % 3]
restos.sort(reverse=True)

print("Restos em ordem decrescente:", restos)