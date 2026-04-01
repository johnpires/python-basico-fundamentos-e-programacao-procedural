"""
storage.py — Camada de persistência de dados (JSON)
Gerenciador de Tarefas CLI — Python Básico
"""
import json
from pathlib import Path

ARQUIVO = Path("tarefas.json")


def carregar():
    """
    Carrega as tarefas do arquivo JSON.

    Returns:
        dict: Dicionário com 'tarefas' (lista) e 'proximo_id' (int).
              Retorna estrutura vazia se o arquivo não existir.
    """
    if ARQUIVO.exists():
        try:
            conteudo = ARQUIVO.read_text(encoding="utf-8")
            return json.loads(conteudo)
        except (json.JSONDecodeError, IOError) as e:
            print(f"⚠ Erro ao carregar '{ARQUIVO}': {e}")
            print("  Iniciando com lista de tarefas vazia.")

    return {"tarefas": [], "proximo_id": 1}


def salvar(dados):
    """
    Salva as tarefas no arquivo JSON.

    Args:
        dados (dict): Dicionário com 'tarefas' e 'proximo_id'.
    """
    try:
        ARQUIVO.write_text(
            json.dumps(dados, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )
    except IOError as e:
        print(f"⚠ Erro ao salvar dados: {e}")
