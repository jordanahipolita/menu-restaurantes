import os

# Lista para armazenar os restaurantes
restaurantes = []

def exibir_nome_do_app():
    print("""
   
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
      """)

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('Finalizando o app')

def opcao_invalida():
    print('Opção inválida, tente novamente:  \n')
    input('Digite uma tecla para voltar ao menu principal:')

def cadastrar_restaurante():
    nome = input("Digite o nome do restaurante: ")
    restaurantes.append({"nome": nome, "ativo": False})
    print(f"Restaurante '{nome}' cadastrado com sucesso!\n")

def listar_restaurantes():
    if len(restaurantes) == 0:
        print("Nenhum restaurante cadastrado.\n")
    else:
        print("Restaurantes cadastrados:")
        for i, r in enumerate(restaurantes, start=1):
            status = "Ativo" if r["ativo"] else "Inativo"
            print(f"{i}. {r['nome']} - {status}")
        print()

def ativar_restaurante():
    listar_restaurantes()
    try:
        indice = int(input("Digite o número do restaurante para ativar: "))
        restaurantes[indice - 1]["ativo"] = True
        print(f"Restaurante '{restaurantes[indice - 1]['nome']}' ativado!\n")
    except (ValueError, IndexError):
        print("Número inválido.\n")

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        if opcao_escolhida == 1: 
            cadastrar_restaurante()
        elif opcao_escolhida == 2: 
            listar_restaurantes()
        elif opcao_escolhida == 3: 
            ativar_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
            exit()
        else: 
            opcao_invalida()
    except ValueError:
        print("Por favor, digite um número válido.\n")

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        exibir_nome_do_app()
        exibir_opcoes()
        escolher_opcao()
        input("Pressione Enter para continuar...")

if __name__ == '__main__':
    main()
