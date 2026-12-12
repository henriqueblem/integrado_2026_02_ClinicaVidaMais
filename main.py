# Lista para armazenar os pacientes
pacientes = []

# Função para cadastrar paciente
def cadastrar_paciente(nome, idade, telefone):
    try:
        if idade <= 0:
            return "Idade inválida"
        
        paciente = {'nome': nome, 'idade': idade, 'telefone': telefone}
        pacientes.append(paciente)
        print('\nPaciente cadastrado com sucesso.')
    except Exception as e:
        print(f"Erro ao cadastrar paciente: {e}")

# Função para calcular idade média

'''Nesta função a idéia foi encontrar as "idades" na lista e soma-las, depois
dividir pela quantidade de dados encontrados, obtendo assim a idade média dos pacientes'''

def calcular_idade_média():
    total_pacientes = len(pacientes)
    
    if not total_pacientes:
        return 0
    
    idades = [paciente['idade'] for paciente in pacientes]
    soma_idade = sum(idades)
    idade_média = soma_idade / total_pacientes
    
    return idade_média


# Função para encontrar paciente mais novo e mais velho
def encontrar_pacientes_mais_velho_e_novo():
    paciente_mais_velho = pacientes[0]
    paciente_mais_novo = pacientes[0]
    
    for paciente in pacientes:
        if paciente['idade'] > paciente_mais_velho['idade']:
            paciente_mais_velho = paciente
        elif paciente['idade'] < paciente_mais_novo['idade']:
            paciente_mais_novo = paciente
    
    return paciente_mais_velho, paciente_mais_novo

# Função para pesquisar paciente pelo nome
def encontrar_paciente_por_nome(nome):
    for paciente in pacientes:
        if paciente['nome'].lower() == nome.lower():
            return paciente
    return None

# Função para listar todos os pacientes
def listar_pacientes():
    print()
    for i, paciente in enumerate(pacientes):
        print(f"Paciente {i+1}:")
        print(f"Nome: {paciente['nome']}")
        print(f"Idade: {paciente['idade']}")
        print(f"Telefone: {paciente['telefone']}\n")

# Função principal
def menu():

    print("\n=== Sistema Clínica Vida+ ===")
    print("-----------------------------------")


    while True:
        print("\nMenu:")
        print("1. Cadastrar paciente")
        print("2. Calcular idade média")
        print("3. Encontrar paciente mais novo e mais velho")
        print("4. Pesquisar paciente pelo nome")
        print("5. Listar todos os pacientes")
        print("6. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            nome = input("Nome do paciente: ")
            idade = int(input("Idade do paciente: "))
            telefone = input("Telefone do paciente: ")
            
            cadastrar_paciente(nome, idade, telefone)
        
        elif opcao == "2":
            idade_média = calcular_idade_média()
            print(f"\nIdade média: {idade_média}")
        
        elif opcao == "3":
            paciente_mais_velho, paciente_mais_novo = encontrar_pacientes_mais_velho_e_novo()
            print(f"\nPaciente mais velho: {paciente_mais_velho['nome']}, Idade: {paciente_mais_velho['idade']}")
            print(f"Paciente mais novo: {paciente_mais_novo['nome']}, Idade: {paciente_mais_novo['idade']}")
        
        elif opcao == "4":
            nome = input("Nome do paciente para pesquisar: ")
            paciente_encontrado = encontrar_paciente_por_nome(nome)
            if paciente_encontrado:
                print(f"Paciente encontrado: {paciente_encontrado['nome']}, Idade: {paciente_encontrado['idade']}, Telefone: {paciente_encontrado['telefone']}")
            else:
                print("Paciente não encontrado")
        
        elif opcao == "5":
            listar_pacientes()
        
        elif opcao == "6":
            break
        
        else:
            print("Opção inválida. Tente novamente.")

# Execução do programa
menu()