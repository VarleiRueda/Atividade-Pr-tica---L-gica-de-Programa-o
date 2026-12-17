#### Bem-vindo ao sistema de gerenciamento de contatos

print('Bem vindos a lista de contatos do Varlei Vazquez Rueda')
print('-' * 54)
print('-' * 19, 'MENU PRINCIPAL', '-' * 19)

# Lista de contatos e id_global

lista_contatos = []
id_global = 5027968

def cadastrar_contato(id):
    # Informações do contato
    id = int(input('Id do contato: '))
    nome = input('Por favor entre com o nome do Contato: ')
    atividade = input('Por favor entre com a Atividade do contato: ')
    telefone = int(input('Por favor entre com o telefone do contato: '))

    # Dicionário para o contato
    
    contato = {'id': id,
               'nome': nome,
               'atividade': atividade,
               'telefone': telefone,
              }
         

    # Adiciona o contato à lista de contatos
    
    lista_contatos.append(contato.copy())

def consultar_contatos():
    while True:
        print('-' * 54)
        print('-' * 17, 'CONSULTAR CONTATOS', '-' * 17)
        # Menu de consulta
        print('\n1. Consultar Todos')
        print('2. Consultar por Id')
        print('3. Consultar por Atividade')
        print('4. Retornar ao menu')

        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            # Consulta todos os contatos
            for contato in lista_contatos:
                print(contato)
        elif opcao == '2':
            # Consulta por ID
            id_consulta = int(input('Informe o ID do contato: '))
            #encontrado = False
            for contato in lista_contatos:
                if contato['id'] == id_consulta:
                    print(contato)
                    encontrado = True
                    break
            if not encontrado:
                print('Id não encontrado.')
        elif opcao == '3':
            # Consulta por atividade
            atividade_consulta = input('Informe a atividade: ')
            encontrados = [contato for contato in lista_contatos if contato['atividade'] == atividade_consulta]
            if encontrados:
                for contato in encontrados:
                    print(contato)
            else:
                print('Nenhum contato encontrado para essa atividade.')
        elif opcao == '4':
            # Retorna ao menu principal
            return
        else:
            print('Opção inválida.')

def remover_contato():
    while True:
        print('-' * 54)
        print('-' * 18, 'REMOVER CONTATO', '-' * 19)
        # Remove contato por ID
        id_remocao = int(input('Informe o ID do contato a ser removido: '))
        for i, contato in enumerate(lista_contatos):
            if contato['id'] == id_remocao:
                del lista_contatos[i]
                print('Contato removido com sucesso.')
                return
        print('Id inválido.')

# Código principal (main)

while True:
    # Menu principal
    print('\n1. Cadastrar Contato')
    print('2. Consultar Contato(s)')
    print('3. Remover Contato')
    print('4. Encerrar Programa')
    print('-' * 54)

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        # Cadastrar novo contato
        id_global += 1
        cadastrar_contato(id_global)
    elif opcao == '2':
        # Consultar contatos
        consultar_contatos()
    elif opcao == '3':
        # Remover contato
        remover_contato()
    elif opcao == '4':
        # Encerrar programa
        print('Encerrando programa...')
        break
    else:
        print('Opção inválida.')#### Bem-vindo ao sistema de gerenciamento de contatos

print('Bem vindos a lista de contatos do Varlei Vazquez Rueda')
print('-' * 54)
print('-' * 19, 'MENU PRINCIPAL', '-' * 19)

# Lista de contatos e id_global

lista_contatos = []
id_global = 5027968

def cadastrar_contato(id):
    # Informações do contato
    id = int(input('Id do contato: '))
    nome = input('Por favor entre com o nome do Contato: ')
    atividade = input('Por favor entre com a Atividade do contato: ')
    telefone = int(input('Por favor entre com o telefone do contato: '))

    # Dicionário para o contato
    
    contato = {'id': id,
               'nome': nome,
               'atividade': atividade,
               'telefone': telefone,
              }
         

    # Adiciona o contato à lista de contatos
    
    lista_contatos.append(contato.copy())

def consultar_contatos():
    while True:
        print('-' * 54)
        print('-' * 17, 'CONSULTAR CONTATOS', '-' * 17)
        # Menu de consulta
        print('\n1. Consultar Todos')
        print('2. Consultar por Id')
        print('3. Consultar por Atividade')
        print('4. Retornar ao menu')

        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            # Consulta todos os contatos
            for contato in lista_contatos:
                print(contato)
        elif opcao == '2':
            # Consulta por ID
            id_consulta = int(input('Informe o ID do contato: '))
            #encontrado = False
            for contato in lista_contatos:
                if contato['id'] == id_consulta:
                    if not encontrado:
                        print('Id não encontrado.')
        elif opcao == '3':
            # Consulta por atividade
            atividade_consulta = input('Informe a atividade: ')
            encontrados = [contato for contato in lista_contatos if contato['atividade'] == atividade_consulta]
            if encontrados:
                for contato in encontrados:
                    print(contato)
            else:
                print('Nenhum contato encontrado para essa atividade.')
        elif opcao == '4':
            # Retorna ao menu principal
            return
        else:
            print('Opção inválida.')
def remover_contato():
    while True:
        print('-' * 54)
        print('-' * 18, 'REMOVER CONTATO', '-' * 19)
        # Remove contato por ID
        id_remocao = int(input('Informe o ID do contato a ser removido: '))
        for i, contato in enumerate(lista_contatos):
            if contato['id'] == id_remocao:
                del lista_contatos[i]
                print('Contato removido com sucesso.')
                return
        print('Id inválido.')

# Código principal (main)

while True:
    # Menu principal
    print('\n1. Cadastrar Contato')
    print('2. Consultar Contato(s)')
    print('3. Remover Contato')
    print('4. Encerrar Programa')
    print('-' * 54)

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        # Cadastrar novo contato
        id_global += 1
        cadastrar_contato(id_global)
    elif opcao == '2':
        # Consultar contatos
        consultar_contatos()
    elif opcao == '3':
        # Remover contato
        remover_contato()
    elif opcao == '4':
        # Encerrar programa
        print('Encerrando programa...')
        break
    else:
        print('Opção inválida.')