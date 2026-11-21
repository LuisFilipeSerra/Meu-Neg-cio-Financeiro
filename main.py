
# MEU NEGÓCIO FINANCEIRO
# Sistema de controle financeiro para pequenos empreendedores

from datetime import date

contas_recorrentes = []

while True:
    print("\n================================")
    print("      MEU NEGÓCIO FINANCEIRO")
    print("================================")
    print("1 - Consultar saldo financeiro")
    print("2 - Cadastrar conta recorrente")
    print("3 - Visualizar contas cadastradas")
    print("4 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        try:
            total_receitas = float(input("Digite o total de receitas: R$ "))
            total_despesas = float(input("Digite o total de despesas: R$ "))

            if total_receitas < 0 or total_despesas < 0:
                print("Erro: receitas e despesas não podem ser negativas.")
                continue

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

    elif opcao == "2":
        nome_conta = input("Nome da conta (ex: Energia): ").strip()

        try:
            valor_conta = float(input("Valor da conta: R$ "))
            dia_vencimento = int(input("Dia do vencimento (1 a 28): "))

            if not nome_conta or valor_conta < 0 or not 1 <= dia_vencimento <= 28:
                print("Erro: dados da conta inválidos.")
                continue

            conta = {
                "nome": nome_conta,
                "valor": valor_conta,
                "vencimento": dia_vencimento
            }

            contas_recorrentes.append(conta)
            print("\nConta recorrente cadastrada com sucesso!")

        except ValueError:
            print("Erro: digite um valor e um dia válidos.")

    elif opcao == "3":
        if not contas_recorrentes:
            print("\nNenhuma conta recorrente cadastrada.")

        else:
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

    elif opcao == "4":
        print("\nObrigado por utilizar o Meu Negócio Financeiro!")
        break

    else:
        print("\nOpção inválida! Escolha entre 1 e 4.")
