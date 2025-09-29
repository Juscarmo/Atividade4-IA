def dividir(x, y):
    if y == 0:
        return "Erro! Divisão por zero não é permitida."
    return x / y

print("Selecione a operação:")
print("1. Somar")
print("2. Subtrair")
print("3. Multiplicar")
print("4. Dividir")

escolha = input("Digite sua escolha (1/2/3/4): ")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if escolha == '1':
    print(f"Resultado: {somar(num1, num2)}")
elif escolha == '2':
    print(f"Resultado: {subtrair(num1, num2)}")
elif escolha == '3':
    print(f"Resultado: {multiplicar(num1, num2)}")
elif escolha == '4':
    print(f"Resultado: {dividir(num1, num2)}")
else:
    print("Escolha inválida!")