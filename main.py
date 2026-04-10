print("Equação do 1º grau: ax + b = 0")

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))

if a == 0:
    print("Isso não é uma equação de 1º grau!")
else:
    x = -b / a
    print("O valor de x é:", x)