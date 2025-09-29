def verificar_senha(senha):
    # a. Verifica se tem pelo menos 8 caracteres
    if len(senha) < 8:
        return "Senha muito curta. Ela deve ter pelo menos 8 caracteres."

    # b. Verifica se contém pelo menos um número
    tem_numero = False
    for caractere in senha:
        if caractere.isdigit():
            tem_numero = True
            break
    
    if not tem_numero:
        return "A senha deve conter pelo menos um número."
    
    return "Senha segura! Atende aos critérios básicos."

senha_usuario = input("Digite uma senha para verificação: ")
resultado = verificar_senha(senha_usuario)
print(resultado)