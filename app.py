import os

restaurantes = [{'nome':'Pizza Place', 'categoria':'Italiana', 'ativo': True},
                {'nome':'Sushi World', 'categoria':'Japonesa', 'ativo': False},
                {'nome':'Burger House', 'categoria':'Americana', 'ativo': True}]

def exibir_nome_programa():
    print ('Sabores-Express\n')

def exibir_menu_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Ativar/Desativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    exibir_subtitulo('Obrigado por usar o Sabores-Express. Até logo!')

def voltar_ao_menu():
    input('\nDigite uma tecla para voltar ao menu principal ')
    main()

def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * len(texto)
    print(f'{linha}\n{texto}\n{linha}\n')

def opcao_invalida():
    print('Opção inválida. Tente novamente.\n')
    voltar_ao_menu()

def cadastrar_restaurante():
    exibir_subtitulo('Cadastro de Restaurante')

    nome = input('Digite o nome do restaurante: ')
    categoria = input(f'Digite a categoria do restaurante {nome}: ')

    dados_restaurante = {'nome': nome, 'categoria': categoria, 'ativo': False}

    restaurantes.append(dados_restaurante)

    print(f'\nRestaurante "{nome}" cadastrado com sucesso!\n')
    voltar_ao_menu()

def listar_restaurantes():
    exibir_subtitulo('Lista de Restaurantes')

    print(f'- {"Nome do Restaurante".ljust(20)} - {"Categoria".ljust(20)} - Status\n')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        ativo_restaurante = 'Ativo' if restaurante['ativo'] else 'Inativo'

        print(f"- {nome_restaurante.ljust(20)} - {categoria_restaurante.ljust(20)} - {ativo_restaurante}")
    voltar_ao_menu()

def alterar_status_restaurante():
    exibir_subtitulo('Ativar/Desativar Restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja ativar/desativar: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if restaurante['nome'].lower() == nome_restaurante.lower():
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']

            mensagem = f'O restaurante "{nome_restaurante}" foi ativado com sucesso.' if restaurante["ativo"] else f'O restaurante "{nome_restaurante}" foi desativado com sucesso.'

            print(f'\n{mensagem}\n')
    if not restaurante_encontrado:
        print(f'\nRestaurante "{nome_restaurante}" não encontrado.\n')
            
    voltar_ao_menu()

def escolher_opcao():
    try: #tenta converter a entrada do usuário para inteiro

        opcao_escolhida = (int(input('Escolha uma opção: ')))
        
        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alterar_status_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except: #se não conseguir converter, chama a função de opção inválida
        opcao_invalida()

def main():
    os.system('cls')
    exibir_nome_programa()
    exibir_menu_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()