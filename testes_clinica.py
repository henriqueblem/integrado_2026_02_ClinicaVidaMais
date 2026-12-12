"""
Testes automatizados do Sistema Clínica Vida+.

IMPORTANTE:
1. Salve este arquivo na mesma pasta de main.py.
2. Em main.py, substitua a chamada final "menu()" por:
       if __name__ == "__main__":
           menu()
3. Execute pelo terminal:
       python testes_clinica.py

Os testes utilizam somente dados fictícios.
"""

import contextlib
import io
from itertools import product

import main


def verificar(condicao, descricao):
    """Registra o resultado de um caso de teste."""
    if condicao:
        print(f"[APROVADO] {descricao}")
        return True
    print(f"[FALHOU]   {descricao}")
    return False


def executar_testes():
    aprovados = 0
    falhas = 0

    def teste(condicao, descricao):
        nonlocal aprovados, falhas
        if verificar(condicao, descricao):
            aprovados += 1
        else:
            falhas += 1

    print("\n==========================================")
    print(" TESTES DO SISTEMA CLÍNICA VIDA+")
    print("==========================================")

    # Preparação: limpa a lista para que os testes comecem do zero.
    main.pacientes.clear()

    print("\n--- 1. TESTES DE CADASTRO ---")

    main.cadastrar_paciente("Ana Souza", 21, "(67) 99999-1111")
    main.cadastrar_paciente("Bruno Lima", 45, "(67) 99999-2222")
    main.cadastrar_paciente("Carla Mendes", 60, "(67) 99999-3333")

    teste(len(main.pacientes) == 3,
          "Cadastrar três pacientes e armazenar os três registros.")

    teste(main.pacientes[0]["nome"] == "Ana Souza"
          and main.pacientes[0]["idade"] == 21
          and main.pacientes[0]["telefone"] == "(67) 99999-1111",
          "Guardar corretamente nome, idade e telefone.")

    resultado_idade_invalida = main.cadastrar_paciente(
        "Paciente Inválido", 0, "(67) 90000-0000"
    )
    teste(resultado_idade_invalida == "Idade inválida"
          and len(main.pacientes) == 3,
          "Recusar cadastro com idade igual a zero.")

    print("\n--- 2. TESTES DE ESTATÍSTICAS ---")

    media = main.calcular_idade_média()
    teste(abs(media - 42) < 0.0001,
          "Calcular corretamente a idade média (42 anos).")

    mais_velho, mais_novo = main.encontrar_pacientes_mais_velho_e_novo()
    teste(mais_velho["nome"] == "Carla Mendes"
          and mais_velho["idade"] == 60,
          "Identificar corretamente o paciente mais velho.")

    teste(mais_novo["nome"] == "Ana Souza"
          and mais_novo["idade"] == 21,
          "Identificar corretamente o paciente mais novo.")

    main.pacientes.clear()
    teste(main.calcular_idade_média() == 0,
          "Retornar média zero quando não há pacientes.")

    print("\n--- 3. TESTES DE BUSCA ---")

    main.cadastrar_paciente("Ana Souza", 21, "(67) 99999-1111")
    main.cadastrar_paciente("Bruno Lima", 45, "(67) 99999-2222")

    encontrado = main.encontrar_paciente_por_nome("ana souza")
    teste(encontrado is not None and encontrado["nome"] == "Ana Souza",
          "Encontrar paciente ignorando maiúsculas e minúsculas.")

    nao_encontrado = main.encontrar_paciente_por_nome("Paciente Inexistente")
    teste(nao_encontrado is None,
          "Informar corretamente quando o paciente não existe.")

    print("\n--- 4. TESTES DE LISTAGEM ---")

    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        main.listar_pacientes()

    texto_listagem = saida.getvalue()
    teste("Ana Souza" in texto_listagem and "Bruno Lima" in texto_listagem,
          "Exibir os pacientes cadastrados na listagem.")

    print("\n--- 5. TESTES DAS REGRAS LÓGICAS ---")

    combinacoes = list(product([True, False], repeat=4))
    total_consulta = 0
    total_emergencia = 0

    for A, B, C, D in combinacoes:
        consulta_normal = (A and B and C) or (B and C and D)
        emergencia = C and (B or D)

        if consulta_normal:
            total_consulta += 1
        if emergencia:
            total_emergencia += 1

    teste(len(combinacoes) == 16,
          "Gerar as 16 combinações das quatro variáveis lógicas.")

    teste(total_consulta == 3,
          "Consulta normal: identificar 3 combinações favoráveis.")

    teste(total_emergencia == 6,
          "Emergência: identificar 6 combinações favoráveis.")

    # Caso prático do enunciado: A=F, B=V, C=V, D=F.
    A, B, C, D = False, True, True, False
    consulta_pratica = (A and B and C) or (B and C and D)
    emergencia_pratica = C and (B or D)

    teste(consulta_pratica is False,
          "Caso prático: negar atendimento em consulta normal.")

    teste(emergencia_pratica is True,
          "Caso prático: permitir atendimento de emergência.")

    print("\n==========================================")
    print(" RESUMO DOS TESTES")
    print("==========================================")
    print(f"Testes aprovados: {aprovados}")
    print(f"Testes com falha: {falhas}")
    print(f"Total executado:  {aprovados + falhas}")

    if falhas == 0:
        print("\nRESULTADO FINAL: TODOS OS TESTES FORAM APROVADOS!")
    else:
        print("\nRESULTADO FINAL: EXISTEM TESTES QUE PRECISAM DE CORREÇÃO.")

    # Restaura a lista para não deixar os dados fictícios no sistema.
    main.pacientes.clear()


if __name__ == "__main__":
    executar_testes()
