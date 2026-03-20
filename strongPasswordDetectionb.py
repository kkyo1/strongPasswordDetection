import re

def senha_forte(senha: str) -> bool:
    if len(senha) < 8:
        return False
    
    if not re.search(r'[A-Z]', senha):
        return False
    
    if not re.search(r'[a-z]', senha):
        return False
    
    if not re.search(r'\d', senha):
        return False
    
    return True

def main():
    print("Bem vindo ao nosso site!")
    print("Sua senha deve conter:")
    print("- Pelo menos 8 caracteres")
    print("- Letra maiúscula")
    print("- Letra minúscula")
    print("- Pelo menos 1 dígito")
    
    while True:
        senha = input("Digite a senha: ")
        
        if senha_forte(senha):
            print("Cadastro concluído!")
            break
        else:
            print("Senha fraca. Tente novamente.\n")


main()