import json
import os

ARQUIVO = "projeto-1/tarefas.json"

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)

def listar_tarefas(tarefas):
    if not tarefas:
        print("Primeiro adicione tarefas.")
    else:
        for i, tarefa in enumerate(tarefas, 1):
            print(f"{i}. {tarefa}")

def adicionar_tarefas(tarefas):
    tarefa = input("Adicione uma tarefa: ")
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)
    print("Tarefa adicionada com sucesso!")

def remover_tarefas(tarefas):
    listar_tarefas()
    try:
        num = int(input("Qual tarefa gostaria de remover?"))
        if 1 <= num <= len(tarefas):
            tarefas.pop(num-1)
            salvar_tarefas(tarefas)
            print("Tarefa removída com sucesso.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido")

def main():
    tarefas = carregar_tarefas()
    while True:
        print("\n1. Listar\n2. Adicionar\n3. Remover\n4. Sair.")
        escolha = input("O que deseja fazer?")
        if escolha == "1":
            listar_tarefas(tarefas)
        elif escolha == "2":
            adicionar_tarefas(tarefas)
        elif escolha == "3":
            remover_tarefas(tarefas)
        elif escolha == "4":
            print("Encerrando...")
            break
        else:
            print("Opção inválida")

if __name__ == "__main__":
    main()