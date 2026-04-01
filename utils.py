"""
utils.py — Funções utilitárias para formatação e display
Gerenciador de Tarefas CLI — Python Básico
"""

# Ícones para prioridade
ICONS_PRIORIDADE = {
    "URGENTE": "🔴",
    "ALTA":    "🟠",
    "NORMAL":  "🟡",
    "BAIXA":   "🟢"
}

SEPARADOR = "=" * 55


def exibir_tarefa(tarefa):
    """
    Exibe uma tarefa formatada no terminal.

    Args:
        tarefa (dict): Dicionário com dados da tarefa.
    """
    status = "✓" if tarefa["concluida"] else "○"
    icon = ICONS_PRIORIDADE.get(tarefa["prioridade"], "●")
    titulo = tarefa["titulo"]

    print(f"  {status} #{tarefa['id']:3d} {icon} [{tarefa['prioridade']:7s}] {titulo}")

    if tarefa.get("descricao"):
        descricao = tarefa["descricao"]
        if len(descricao) > 60:
            descricao = descricao[:57] + "..."
        print(f"           📝 {descricao}")


def exibir_lista(tarefas, titulo="TAREFAS"):
    """
    Exibe uma lista de tarefas formatada.

    Args:
        tarefas (list): Lista de dicionários de tarefas.
        titulo (str): Título do cabeçalho.
    """
    print(f"\n{SEPARADOR}")
    print(f"  {titulo} — Total: {len(tarefas)}")
    print(SEPARADOR)

    if not tarefas:
        print("  (nenhuma tarefa encontrada)")
    else:
        for tarefa in tarefas:
            exibir_tarefa(tarefa)

    print(SEPARADOR + "\n")


def exibir_estatisticas(stats):
    """
    Exibe estatísticas formatadas.

    Args:
        stats (dict): Resultado de tarefas.estatisticas().
    """
    if not stats:
        print("Sem tarefas para analisar.")
        return

    barra = criar_barra_progresso(stats["progresso"])

    print(f"\n📊 ESTATÍSTICAS")
    print(f"  Total: {stats['total']}  |  "
          f"Concluídas: {stats['concluidas']}  |  "
          f"Pendentes: {stats['pendentes']}")
    print(f"  Progresso: {barra} {stats['progresso']:.1f}%")
    print("  Por prioridade:")
    for prioridade, count in stats["por_prioridade"].items():
        icon = ICONS_PRIORIDADE.get(prioridade, "●")
        print(f"    {icon} {prioridade}: {count}")
    print()


def criar_barra_progresso(percentual, largura=20):
    """
    Cria uma barra de progresso visual em texto.

    Args:
        percentual (float): Valor de 0 a 100.
        largura (int): Largura da barra em caracteres.

    Returns:
        str: Barra visual como string.
    """
    preenchido = int(percentual / 100 * largura)
    vazio = largura - preenchido
    return f"[{'█' * preenchido}{'░' * vazio}]"


def solicitar_int(mensagem, minimo=None, maximo=None):
    """
    Solicita um número inteiro do usuário com validação.

    Args:
        mensagem (str): Prompt exibido ao usuário.
        minimo (int, optional): Valor mínimo aceito.
        maximo (int, optional): Valor máximo aceito.

    Returns:
        int: Número inteiro válido.

    Raises:
        KeyboardInterrupt: Se o usuário cancelar com Ctrl+C.
    """
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"  ⚠ Valor mínimo: {minimo}")
                continue
            if maximo is not None and valor > maximo:
                print(f"  ⚠ Valor máximo: {maximo}")
                continue
            return valor
        except ValueError:
            print("  ⚠ Por favor, insira um número inteiro válido.")
