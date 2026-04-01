"""
main.py — Interface principal do Gerenciador de Tarefas CLI
Projeto Final — Python Básico: Fundamentos e Programação Procedural
DestinoDev — https://destinodev.com
"""
from storage import carregar, salvar
from tarefas import (
    adicionar, concluir, remover,
    buscar, filtrar, exportar_csv, estatisticas,
    PRIORIDADES
)
from utils import exibir_lista, exibir_estatisticas, solicitar_int


def menu():
    """Exibe o menu principal e retorna a opção escolhida."""
    print("\n🐍 GERENCIADOR DE TAREFAS CLI")
    print("─" * 35)
    print("  1. Adicionar tarefa")
    print("  2. Listar todas")
    print("  3. Listar pendentes")
    print("  4. Listar concluídas")
    print("  5. Concluir tarefa")
    print("  6. Remover tarefa")
    print("  7. Buscar tarefa")
    print("  8. Exportar para CSV")
    print("  9. Ver estatísticas")
    print("  0. Sair")
    return input("\n  Opção: ").strip()


def acao_adicionar(dados):
    """Fluxo para adicionar uma nova tarefa."""
    print("\n─── Nova Tarefa ───")
    titulo = input("  Título: ").strip()
    if not titulo:
        print("  ⚠ O título não pode ser vazio!")
        return

    descricao = input("  Descrição (opcional): ")
    print(f"  Prioridades: {' / '.join(PRIORIDADES)}")
    prioridade = input(f"  Prioridade [NORMAL]: ").strip() or "NORMAL"

    tarefa = adicionar(dados, titulo, descricao, prioridade)
    salvar(dados)
    print(f"  ✓ Tarefa #{tarefa['id']} adicionada com sucesso!")


def acao_concluir(dados):
    """Fluxo para concluir uma tarefa."""
    pendentes = filtrar(dados, "pendentes")
    if not pendentes:
        print("  Não há tarefas pendentes.")
        return

    exibir_lista(pendentes, "PENDENTES")

    try:
        tarefa_id = solicitar_int("  ID da tarefa a concluir: ", minimo=1)
        ok, resultado = concluir(dados, tarefa_id)
        if ok:
            salvar(dados)
            print(f"  ✓ Tarefa #{tarefa_id} marcada como concluída!")
        else:
            print(f"  ✗ {resultado}")
    except KeyboardInterrupt:
        print("\n  Operação cancelada.")


def acao_remover(dados):
    """Fluxo para remover uma tarefa."""
    todas = filtrar(dados, "todas")
    if not todas:
        print("  Não há tarefas cadastradas.")
        return

    exibir_lista(todas, "TODAS AS TAREFAS")

    try:
        tarefa_id = solicitar_int("  ID da tarefa a remover: ", minimo=1)
        confirmacao = input(f"  Confirmar remoção da tarefa #{tarefa_id}? (s/n): ")

        if confirmacao.lower() in ("s", "sim"):
            ok, resultado = remover(dados, tarefa_id)
            if ok:
                salvar(dados)
                print(f"  ✓ Tarefa #{tarefa_id} removida.")
            else:
                print(f"  ✗ {resultado}")
        else:
            print("  Operação cancelada.")
    except KeyboardInterrupt:
        print("\n  Operação cancelada.")


def acao_buscar(dados):
    """Fluxo para buscar tarefas por palavra-chave."""
    termo = input("  Buscar por: ").strip()
    if not termo:
        print("  ⚠ Digite um termo para buscar.")
        return

    resultados = buscar(dados, termo)
    if resultados:
        exibir_lista(resultados, f"RESULTADOS PARA '{termo}'")
    else:
        print(f"  Nenhuma tarefa encontrada com '{termo}'.")


def main():
    """Função principal — loop do menu."""
    dados = carregar()

    qtd = len(dados["tarefas"])
    print(f"\n✓ {qtd} tarefa(s) carregada(s).")

    while True:
        try:
            opcao = menu()

            if opcao == "0":
                print("\n  👋 Até logo!")
                break

            elif opcao == "1":
                acao_adicionar(dados)

            elif opcao == "2":
                exibir_lista(filtrar(dados, "todas"), "TODAS AS TAREFAS")

            elif opcao == "3":
                exibir_lista(filtrar(dados, "pendentes"), "TAREFAS PENDENTES")

            elif opcao == "4":
                exibir_lista(filtrar(dados, "concluidas"), "TAREFAS CONCLUÍDAS")

            elif opcao == "5":
                acao_concluir(dados)

            elif opcao == "6":
                acao_remover(dados)

            elif opcao == "7":
                acao_buscar(dados)

            elif opcao == "8":
                arquivo = input("  Nome do arquivo [export.csv]: ").strip() or "export.csv"
                n = exportar_csv(dados, arquivo)
                print(f"  ✓ {n} tarefa(s) exportada(s) para '{arquivo}'")

            elif opcao == "9":
                stats = estatisticas(dados)
                exibir_estatisticas(stats)

            else:
                print("  ⚠ Opção inválida! Digite um número de 0 a 9.")

        except ValueError as e:
            print(f"  ⚠ Erro de validação: {e}")
        except KeyboardInterrupt:
            print("\n\n  👋 Encerrando... Até logo!")
            break
        except Exception as e:
            print(f"  ✗ Erro inesperado: {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
