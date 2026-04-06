a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
soma = a + b
print("Soma:", soma)

if a > b:
    print("Maior:", a)
elif b > a:
    print("Maior:", b)
else:
    print("São iguais")