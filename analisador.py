pares = 0
impares = 0

while True:
    entrada = input("Digite um número inteiro ou 'fim' para encerrar: ")
    if entrada.lower() == "fim":
     break

    try:
        numero = int(entrada)
        if numero % 2 == 0:
           print(f"{numero} é par.")
           pares += 1
        else:
           print(f"O número {numero} é ímpar.")
           impares += 1
    except ValueError:
        print("Erro encontrado. Por favor, digite apenas números inteiros.")
        continue
    
    print(f"""
    Resultado Final:
    Quantidade de números pares: {pares}
    Quantidade de números ímpares: {impares}
    """)

  

   

   