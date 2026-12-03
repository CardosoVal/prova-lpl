import json

ARQUIVO = "locação.json"


def carregar_locação():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Aviso: o arquivo de locação está vazio ou danificado.")
        return []


def salvar_locação(locação):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(locação, arquivo, indent=4, ensure_ascii=False)


def cadastrar():
    tarefas = carregar_locação()
    nome = input("Categoria do veiculo:").strip()

    if not nome:
        print("O nome não pode ficar vazio.")
        return

    novo_id = max([tarefa["id"] for tarefa in tarefas], default=0) + 1
    tarefas.append({"id": novo_id, "nome": nome})
    salvar_tarefas(tarefas)
    print("Tarefa cadastrada com sucesso!")


def listar():
    tarefas = carregar_tarefas()

    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for tarefa in tarefas:
        print(f'{tarefa["id"]} - {tarefa["nome"]}')


def menu():
    while True:
        print("\n===== SISTEMA DE LOCAÇÕES DA LOCADORA =====")
        print("1 - Cadastrar locação")
        print("2 - Listar locações")
        print("3 - Consultar estatísticas")
        print("4 - Sair")

        try:
            opcao = int(input("Escolha uma opção: "))

            if opcao == 1:
                cadastrar()
            elif opcao == 2:
                listar()
            elif opcao == 3:
                consultar()
            elif opcao == 4:
                print("Programa encerrado.")
            
            else:
                print("Opção inválida. Escolha de 0 a 5.")

        except ValueError:
            print("Digite apenas números no menu.")


menu()
