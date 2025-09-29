
pares = 0
impares = 0

print("Digite números para classificar. Digite '0' para parar.")

while True:
    try:
        numero = int(input("Digite um número: "))
        
        if numero == 0:
            break
        elif numero % 2 == 0:
            pares += 1
        else:
            impares += 1
            
    except ValueError:
        print("Entrada inválida. Por favor, digite apenas números.")
        continue

print(f"\nAnálise concluída:")
print(f"Números pares: {pares}")
print(f"Números ímpares: {impares}")