# Gerenciador de Tarefas CLI — Python Básico

Projeto final do curso **Python Básico: Fundamentos e Programação Procedural** da plataforma [DestinoDev](https://destinodev.com).

## 📋 Sobre o Projeto

Um gerenciador de tarefas de linha de comando (CLI) completo, desenvolvido em Python puro. Este projeto consolida todos os conceitos fundamentais do curso:

- Variáveis e tipos de dados
- Estruturas condicionais e laços de repetição
- Funções e modularização
- Dicionários e listas
- Manipulação de arquivos (JSON e CSV)
- Tratamento de erros e exceções
- Módulos da biblioteca padrão (datetime, json, csv, pathlib)

## ✨ Funcionalidades

- ✅ Adicionar tarefas com título, descrição e prioridade (BAIXA/NORMAL/ALTA/URGENTE)
- ✅ Listar tarefas com filtros (todas, pendentes, concluídas)
- ✅ Concluir tarefas pelo ID
- ✅ Remover tarefas
- ✅ Buscar tarefas por palavra-chave
- ✅ Exportar tarefas para CSV
- ✅ Persistência automática em JSON
- ✅ Estatísticas da lista de tarefas

## 🛠️ Tecnologias utilizadas

- **Python 3.8+** — linguagem principal
- **json** — persistência de dados
- **csv** — exportação de dados
- **pathlib** — manipulação de caminhos de arquivo
- **datetime** — registro de timestamps

## 📁 Estrutura do Projeto

```
gerenciador_tarefas/
├── main.py          # Programa principal / interface CLI
├── tarefas.py       # Lógica de negócio (adicionar, concluir, buscar, exportar)
├── storage.py       # Camada de persistência (JSON)
├── utils.py         # Funções utilitárias (validação, formatação)
├── tarefas.json     # Banco de dados local (gerado na execução)
├── .gitignore
└── README.md
```

## 🚀 Como executar

### Pré-requisitos

- Python 3.8 ou superior instalado

Verificar versão:
```bash
python3 --version
```

### Instalação e execução

```bash
# Clonar ou baixar o projeto
git clone <url-do-repositorio>
cd python-basico-fundamentos-e-programacao-procedural

# Executar o programa principal
python3 main.py
```

Não são necessárias dependências externas — apenas a biblioteca padrão do Python.

## 🖥️ Como usar

Ao executar o programa, o menu interativo será exibido:

```
🐍 GERENCIADOR DE TAREFAS
1. Adicionar  2. Listar  3. Pendentes
4. Concluídas 5. Concluir  6. Buscar
7. Exportar CSV  0. Sair
Opção:
```

### Exemplos de uso

**Adicionar uma tarefa:**
```
Opção: 1
Título: Estudar Python
Descrição: Completar o curso de Python Básico
Prioridade [NORMAL]: ALTA
✓ Tarefa #1 adicionada!
```

**Listar todas as tarefas:**
```
Opção: 2
=======================================================
  ○ #  1 🟠 Estudar Python
  ○ #  2 🟡 Fazer exercícios
=======================================================  Total: 2
```

**Concluir uma tarefa:**
```
Opção: 5
[exibe pendentes]
ID a concluir: 1
✓ Tarefa #1 concluída!
```

## 📂 Formato do arquivo JSON

As tarefas são salvas automaticamente em `tarefas.json`:

```json
{
  "tarefas": [
    {
      "id": 1,
      "titulo": "Estudar Python",
      "descricao": "Completar o curso de Python Básico",
      "prioridade": "ALTA",
      "concluida": false,
      "criada_em": "2026-03-23 14:30:00",
      "concluida_em": null
    }
  ],
  "proximo_id": 2
}
```

## 📚 Conceitos aplicados

| Conceito | Onde é usado |
|----------|-------------|
| Variáveis e tipos | IDs, textos, booleanos para status |
| Listas | Armazenar coleção de tarefas |
| Dicionários | Representar cada tarefa como objeto |
| Funções | Modularização por responsabilidade |
| if/elif/else | Menu de opções e validações |
| while/for | Loop principal do menu e iteração sobre tarefas |
| try/except | Tratamento de entradas inválidas |
| json | Persistência de dados |
| csv | Exportação de relatórios |
| pathlib | Acesso ao sistema de arquivos |
| datetime | Registro de datas/horas |

## 🎓 Próximos passos

Após dominar este projeto, explore:

1. **Python Intermediário** — Orientação a objetos, herança, decorators
2. **FastAPI** — Construir uma API REST para este gerenciador
3. **SQLite** — Substituir JSON por banco de dados relacional
4. **Rich** — Adicionar cores e tabelas bonitas no terminal

## 📝 Licença

Projeto educacional criado para o curso Python Básico da plataforma DestinoDev.

---

Desenvolvido com ❤️ para a trilha Python da [DestinoDev](https://destinodev.com)
