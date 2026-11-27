
# MEU NEGÓCIO FINANCEIRO
# Sistema de controle financeiro para pequenos empreendedores

from datetime import date
from math import isfinite
contas_recorrentes = []
def validar_conta(nome, valor, vencimento):
    return (
        bool(nome.strip())
        and isfinite(valor)
        and valor >= 0
        and 1 <= vencimento <= 28
    )

def consultar_saldo():
    try:
        total_receitas = float(input("Digite o total de receitas: R$ "))
        total_despesas = float(input("Digite o total de despesas: R$ "))

         if (
            not isfinite(total_receitas)
            or not isfinite(total_despesas)
            or total_receitas < 0
            or total_despesas < 0
        ):
            print("Erro: informe valores financeiros válidos e não negativos.")
            return

        saldo = total_receitas - total_despesas

        print("\n===== RESUMO FINANCEIRO =====")
        print(f"Total de receitas: R$ {total_receitas:.2f}")
        print(f"Total de despesas: R$ {total_despesas:.2f}")
        print(f"Saldo atual: R$ {saldo:.2f}")

        if saldo > 0:
            print("Situação financeira: saldo positivo")
        elif saldo < 0:
            print("Situação financeira: saldo negativo")
        else:
            print("Situação financeira: saldo zerado")

    except ValueError:
        print("Erro: digite apenas valores numéricos.")


def cadastrar_conta():
    nome_conta = input("Nome da conta: ").strip()

    try:
        valor_conta = float(input("Valor da conta: R$ "))
        dia_vencimento = int(input("Dia do vencimento (1 a 28): "))

        if not validar_conta(nome_conta, valor_conta, dia_vencimento):
            print("Erro: dados da conta inválidos.")
            return

        conta = {
            "nome": nome_conta,
            "valor": valor_conta,
            "vencimento": dia_vencimento
        }

        contas_recorrentes.append(conta)
        print("\nConta recorrente cadastrada com sucesso!")

    except ValueError:
        print("Erro: digite um valor e um dia válidos.")


def calcular_total_recorrente(contas, indice=0):
    if indice >= len(contas):
        return 0

    return contas[indice]["valor"] + calcular_total_recorrente(contas, indice + 1)



def visualizar_contas():
    if not contas_recorrentes:
        print("\nNenhuma conta recorrente cadastrada.")
        return

    hoje = date.today()

    print("\n===== CONTAS RECORRENTES =====")

    for conta in contas_recorrentes:
        print(f"\nConta: {conta['nome']}")
        print(f"Valor: R$ {conta['valor']:.2f}")
        print(f"Vencimento: todo dia {conta['vencimento']}")

        if hoje.day == conta["vencimento"]:
            print("Atenção: essa conta vence hoje!")
        elif hoje.day > conta["vencimento"]:
            print("O vencimento deste mês já passou.")
        else:
            print("Essa conta ainda vai vencer neste mês.")

    total = calcular_total_recorrente(contas_recorrentes)
    print(f"\nTotal mensal de despesas recorrentes: R$ {total:.2f}")


def selecionar_conta():
    if not contas_recorrentes:
        print("\nNenhuma conta cadastrada.")
        return None

    for i, conta in enumerate(contas_recorrentes, start=1):
        print(f"{i} - {conta['nome']}")

    try:
        numero = int(input("Escolha uma conta: "))

        if not 1 <= numero <= len(contas_recorrentes):
            print("Erro: conta inexistente.")
            return None

        return numero - 1

    except ValueError:
        print("Erro: digite um número válido.")
        return None


def editar_conta():
    print("\n===== EDITAR CONTA =====")

    indice = selecionar_conta()

    if indice is None:
        return

    try:
        novo_nome = input("Novo nome da conta: ").strip()
        novo_valor = float(input("Novo valor: R$ "))
        novo_vencimento = int(input("Novo vencimento (1 a 28): "))

        if not validar_conta(novo_nome, novo_valor, novo_vencimento):
            print("Erro: dados inválidos.")
            return

        contas_recorrentes[indice]["nome"] = novo_nome
        contas_recorrentes[indice]["valor"] = novo_valor
        contas_recorrentes[indice]["vencimento"] = novo_vencimento

        print("\nConta atualizada com sucesso!")

    except ValueError:
        print("Erro: digite valores válidos.")


def excluir_conta():
    print("\n===== EXCLUIR CONTA =====")

    indice = selecionar_conta()

    if indice is None:
        return

    confirmacao = input("Confirma a exclusão? (s/n): ").lower().strip()

    if confirmacao == "s":
        conta_excluida = contas_recorrentes.pop(indice)
        print(f"Conta {conta_excluida['nome']} excluída com sucesso!")
    else:
        print("Exclusão cancelada.")


def menu():
    while True:
        print("\n================================")
        print("      MEU NEGÓCIO FINANCEIRO")
        print("================================")
        print("1 - Consultar saldo financeiro")
        print("2 - Cadastrar conta recorrente")
        print("3 - Visualizar contas cadastradas")
        print("4 - Editar conta recorrente")
        print("5 - Excluir conta recorrente")
        print("6 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            consultar_saldo()

        elif opcao == "2":
            cadastrar_conta()

        elif opcao == "3":
            visualizar_contas()

        elif opcao == "4":
            editar_conta()

        elif opcao == "5":
            excluir_conta()

        elif opcao == "6":
            print("\nObrigado por utilizar o Meu Negócio Financeiro!")
            break

        else:
            print("\nOpção inválida! Escolha entre 1 e 6.")


if __name__ == "__main__":
    menu()
