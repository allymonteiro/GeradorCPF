import random
import re
from colorama import Fore, Style, init

def validar_cpf(cpf):
    cpf = re.sub(r'\D', '', cpf)
    if len(cpf) != 11:
        return False
    if cpf == cpf[0] * 11:
        return False
    
    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)
    resto = soma % 11
    digito_verificador_1 = 0 if resto < 2 else 11 - resto
    
    if digito_verificador_1 != int(cpf[9]):
        return False
    
    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)
    resto = soma % 11
    digito_verificador_2 = 0 if resto < 2 else 11 - resto
    
    if digito_verificador_2 != int(cpf[10]):
        return False
        
    return True

def gerar_cpf():
    cpf_base = [random.randint(0, 9) for _ in range(9)]
    soma = sum(cpf_base[i] * (10 - i) for i in range(9))
    resto = soma % 11
    d10 = 0 if resto < 2 else 11 - resto
    cpf_base.append(d10)
    soma = sum(cpf_base[i] * (11 - i) for i in range(10))
    resto = soma % 11
    d11 = 0 if resto < 2 else 11 - resto
    cpf_base.append(d11)
    cpf_str = "".join(map(str, cpf_base))
    return f"{cpf_str[:3]}.{cpf_str[3:6]}.{cpf_str[6:9]}-{cpf_str[9:]}"


def main():
    init(autoreset=True)
    
    while True:
        print(Style.BRIGHT + Fore.CYAN + "\n--- GERADOR E VALIDADOR DE CPF ---")
        print("[1] Validar um CPF existente")
        print("[2] Gerar um CPF válido")
        print("[3] Sair")
        
        escolha = input("O que você deseja fazer? ")
        
        if escolha == '1':
            cpf_usuario = input("Digite o CPF (com ou sem formatação): ")
            if validar_cpf(cpf_usuario):
                print(Style.BRIGHT + Fore.GREEN + f"\n✅ O CPF '{cpf_usuario}' é VÁLIDO.")
            else:
                print(Style.BRIGHT + Fore.RED + f"\n❌ O CPF '{cpf_usuario}' é INVÁLIDO.")
        elif escolha == '2':
            cpf_gerado = gerar_cpf()
            print(Style.BRIGHT + Fore.GREEN + f"\n✅ CPF Válido Gerado: {Fore.WHITE}{cpf_gerado}")
        elif escolha == '3':
            break
        else:
            print(Fore.RED + "Opção inválida.")
            
    print("Obrigado por usar o gerador de CPF!")

if __name__ == "__main__":
    main()
    input("\nPressione Enter para sair.")