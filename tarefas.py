"""
tarefas.py — Lógica de negócio do gerenciador de tarefas
Gerenciador de Tarefas CLI — Python Básico
"""
import csv
from datetime import datetime

# Prioridades válidas em ordem decrescente de urgência
PRIORIDADES = ["URGENTE", "ALTA", "NORMAL", "BAIXA"]
PRIORIDADE_PADRAO = "NORMAL"


def adicionar(dados, titulo, descricao="", prioridade=PRIORIDADE_PADRAO):
    """
    Adiciona uma nova tarefa à lista.

    Args:
        dados (dict): Dados carregados do storage.
        titulo (str): Título da tarefa (obrigatório).
        descricao (str): Descrição opcional.
        prioridade (str): BAIXA, NORMAL, ALTA ou URGENTE.

    Returns:
        dict: Tarefa criada.

    Raises:
        ValueError: Se a prioridade for inválida ou o título estiver vazio.
    """
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("O título da tarefa não pode ser vazio.")

    prioridade = prioridade.upper().strip()
    if prioridade not in PRIORIDADES:
        raise ValueError(
            f"Prioridade '{prioridade}' inválida. "
            f"Use: {', '.join(PRIORIDADES)}"
        )

    tarefa = {
        "id": dados["proximo_id"],
        "titulo": titulo,
        "descricao": descricao.strip(),
        "prioridade": prioridade,
        "concluida": False,
        "criada_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "concluida_em": None
    }

    dados["tarefas"].append(tarefa)
    dados["proximo_id"] += 1

    return tarefa


def concluir(dados, tarefa_id):
    """
    Marca uma tarefa como concluída.

    Args:
        dados (dict): Dados carregados do storage.
        tarefa_id (int): ID da tarefa a concluir.

    Returns:
        tuple: (sucesso: bool, resultado: dict ou str)
    """
    for tarefa in dados["tarefas"]:
        if tarefa["id"] == tarefa_id:
            if tarefa["concluida"]:
                return False, "Tarefa já está concluída."
            tarefa["concluida"] = True
            tarefa["concluida_em"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return True, tarefa

    return False, f"Tarefa #{tarefa_id} não encontrada."


def remover(dados, tarefa_id):
    """
    Remove uma tarefa pelo ID.

    Args:
        dados (dict): Dados carregados do storage.
        tarefa_id (int): ID da tarefa a remover.

    Returns:
        tuple: (sucesso: bool, resultado: dict ou str)
    """
    for i, tarefa in enumerate(dados["tarefas"]):
        if tarefa["id"] == tarefa_id:
            removida = dados["tarefas"].pop(i)
            return True, removida

    return False, f"Tarefa #{tarefa_id} não encontrada."


def buscar(dados, termo):
    """
    Busca tarefas por palavra-chave no título ou descrição.

    Args:
        dados (dict): Dados carregados do storage.
        termo (str): Palavra-chave a buscar.

    Returns:
        list: Lista de tarefas que contêm o termo.
    """
    termo = termo.lower().strip()
    if not termo:
        return dados["tarefas"].copy()

    return [
        t for t in dados["tarefas"]
        if termo in t["titulo"].lower() or termo in t["descricao"].lower()
    ]


def filtrar(dados, status="todas"):
    """
    Filtra tarefas por status.

    Args:
        dados (dict): Dados carregados do storage.
        status (str): 'todas', 'pendentes' ou 'concluidas'.

    Returns:
        list: Lista de tarefas filtradas e ordenadas por prioridade.
    """
    tarefas = dados["tarefas"]

    if status == "pendentes":
        tarefas = [t for t in tarefas if not t["concluida"]]
    elif status == "concluidas":
        tarefas = [t for t in tarefas if t["concluida"]]

    # Ordenar: pendentes primeiro, depois por prioridade
    ordem = {p: i for i, p in enumerate(PRIORIDADES)}  # URGENTE=0, ..., BAIXA=3

    return sorted(
        tarefas,
        key=lambda t: (t["concluida"], ordem.get(t["prioridade"], 4), t["id"])
    )


def exportar_csv(dados, arquivo="export.csv"):
    """
    Exporta todas as tarefas para um arquivo CSV.

    Args:
        dados (dict): Dados carregados do storage.
        arquivo (str): Caminho do arquivo de saída.

    Returns:
        int: Número de tarefas exportadas.
    """
    campos = ["id", "titulo", "descricao", "prioridade", "concluida", "criada_em", "concluida_em"]

    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(dados["tarefas"])

    return len(dados["tarefas"])


def estatisticas(dados):
    """
    Calcula estatísticas da lista de tarefas.

    Args:
        dados (dict): Dados carregados do storage.

    Returns:
        dict: Dicionário com métricas calculadas.
    """
    tarefas = dados["tarefas"]

    if not tarefas:
        return None

    total = len(tarefas)
    concluidas = sum(1 for t in tarefas if t["concluida"])
    pendentes = total - concluidas

    por_prioridade = {}
    for t in tarefas:
        p = t["prioridade"]
        por_prioridade[p] = por_prioridade.get(p, 0) + 1

    return {
        "total": total,
        "concluidas": concluidas,
        "pendentes": pendentes,
        "progresso": concluidas / total * 100,
        "por_prioridade": por_prioridade
    }
