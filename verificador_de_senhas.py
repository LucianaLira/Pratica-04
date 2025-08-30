while True:
    senha = input("\nDigite uma senha (ou 'sair' para encerrar): ")

    # Verifica se o usuário deseja sair
    if senha.lower() == 'sair':
        print("Encerrando o verificador de senhas.")
        break
    # Verifica os critérios da senha
    if len(senha) < 8:
        print("Senha fraca: deve ter pelo menos 8 caracteres.")
        continue

    # Verifica se há pelo menos um número
    if not any(caractere.isdigit() for caractere in senha):
        print("Senha fraca: deve conter pelo menos um número.")
        continue

    # Verifica se há pelo menos uma letra 
    if not any(caractere.isalpha() for caractere in senha):
        print("Senha fraca: deve conter pelo menos uma letra.")
        continue

    # Verifica se há pelo menos uma letra maiúscula
    if not any(caractere.isupper() for caractere in senha):
        print("Senha fraca: deve conter pelo menos uma letra maiúscula.")
        continue

    # Verifica se há pelo menos um caractere especial
    simbolos = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    if not any(caractere in simbolos for caractere in senha):
        print("Senha fraca: deve conter pelo menos um caractere especial.")
        continue


    print("Senha forte!")
    break
