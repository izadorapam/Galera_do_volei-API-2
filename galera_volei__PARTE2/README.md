# Galera Vôlei - API

**Autora:** Izadora Pamella  
**Objetivo:** Implementação da API conforme orientação de arquitetura.

---

## Como executar (ambiente técnico)

Recomendado: Python 3.10+ .

```bash
# criar e ativar virtualenv (Linux/macOS)
python -m venv .venv
source .venv/bin/activate

# no Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# instalar dependências
pip install -r requirements.txt

# executar a API em modo de desenvolvimento
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

A documentação automática estará disponível em: `http://127.0.0.1:8000/docs` (Swagger UI) e `http://127.0.0.1:8000/redoc` (ReDoc).
---

## Endpoints principais (resumo)

> Observação: caminhos e verbos mínimos seguem o design original do projeto. 

- `GET  /jogadores` — listar jogadores
- `POST /jogadores` — criar jogador
- `GET  /jogadores/<built-in function id>` — obter jogador por id
- `PUT  /jogadores/<built-in function id>` — atualizar jogador
- `DELETE /jogadores/<built-in function id>` — remover jogador

- `GET  /partidas` — listar partidas
- `POST /partidas` — criar partida
- `GET  /partidas/<built-in function id>` — detalhes da partida

- `GET  /convites` — listar convites
- `POST /convites` — criar convite
- `PUT  /convites/<built-in function id>` — responder convite

- `GET  /ranking` — obter ranking (resumo)

---

**Izadora Pamella S. Oliveira**  

