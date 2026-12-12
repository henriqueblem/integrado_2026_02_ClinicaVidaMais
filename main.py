from itertools import product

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


# Função para exibir as tabelas-verdade
def mostrar_tabelas_verdade():

    combinacoes = list(product([True, False], repeat=4))

    total_consulta = 0
    total_emergencia = 0

    # Conversão de True/False para V/F
    def vf(valor):
        return "V" if valor else "F"

    print("\n========== TABELA-VERDADE: CONSULTA NORMAL ==========")
    print(" A | B | C | D | A AND B AND C | B AND C AND D | Resultado")
    print("-" * 65)

    for A, B, C, D in combinacoes:

        parte1 = A and B and C
        parte2 = B and C and D

        resultado = parte1 or parte2

        if resultado:
            total_consulta += 1

        print(
            f" {vf(A)} | {vf(B)} | {vf(C)} | {vf(D)}"
            f" |       {vf(parte1)}       |       {vf(parte2)}"
            f"       |     {vf(resultado)}"
        )

    print(f"\nTotal de situações que permitem atendimento: {total_consulta}")


    print("\n========== TABELA-VERDADE: EMERGÊNCIA ==========")
    print(" A | B | C | D | B OR D | Resultado")
    print("-" * 43)

    for A, B, C, D in combinacoes:

        parte1 = B or D
        resultado = C and parte1

        if resultado:
            total_emergencia += 1

        print(
            f" {vf(A)} | {vf(B)} | {vf(C)} | {vf(D)}"
            f" |   {vf(parte1)}   |     {vf(resultado)}"
        )

    print(f"\nTotal de situações que permitem atendimento: {total_emergencia}")

    print("\n========== RESUMO DOS RESULTADOS ==========")
    print(f"Consulta Normal: {total_consulta} situações favoráveis.")
    print(f"Emergência: {total_emergencia} situações favoráveis.")


# Função para resolver a situação prática do trabalho
def avaliar_situacao_pratica():

    A = False  # Sem agendamento
    B = True   # Documentos em dia
    C = True   # Médico disponível
    D = False  # Pagamentos atrasados

    consulta_normal = (A and B and C) or (B and C and D)
    emergencia = C and (B or D)

    print("\n========== SITUAÇÃO PRÁTICA ==========")
    print("Agendamento: F")
    print("Documentos OK: V")
    print("Médico disponível: V")
    print("Pagamentos em dia: F")

    print("\nConsulta Normal:")
    if consulta_normal:
        print("Paciente pode ser atendido.")
    else:
        print("Paciente NÃO pode ser atendido.")

    print("\nEmergência:")
    if emergencia:
        print("Paciente pode ser atendido.")
    else:
        print("Paciente NÃO pode ser atendido.")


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
        print("6. Tabelas-verdade")
        print("7. Executar testes do sistema")
        print("8. Sair")
        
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
            if pacientes:
                paciente_mais_velho, paciente_mais_novo = encontrar_pacientes_mais_velho_e_novo()
                print(f"\nPaciente mais velho: {paciente_mais_velho['nome']}, Idade: {paciente_mais_velho['idade']}")
                print(f"Paciente mais novo: {paciente_mais_novo['nome']}, Idade: {paciente_mais_novo['idade']}")
            else:
                print("Não existem pacientes cadastrados.")
        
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
            mostrar_tabelas_verdade()
            avaliar_situacao_pratica()

        elif opcao == "7":
            from testes_clinica import executar_testes
            executar_testes()

        elif opcao == "8":
            print("Encerrando o sistema...")
            break
        
        else:
            print("Opção inválida. Tente novamente.")


# Execução do programa
if __name__ == "__main__":
    menu()