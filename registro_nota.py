notas = []
while True:
    try:
        entrada = (input("Digite a nota do aluno 'fim' para terminar): "))
        if entrada.lower()== "fim":
            break
        nota = float(entrada)
        if 0 <= nota <= 10:
            notas.append(nota)
        else:
            print("Entrada invalida. Por favor, digite um número ou 'fim' para encerrar.")
    except ValueError:
            print("Entrada invalida. Por favor, digite um numero ou 'fim'.")
    if notas:
        media = sum(notas) / len(notas)

        print(f"A media da turma: {media:.2f}")
        print(f"Total de notas validas: {len(notas)}")
    else:
        print("Nenhuma nota valida foi registrada.")
