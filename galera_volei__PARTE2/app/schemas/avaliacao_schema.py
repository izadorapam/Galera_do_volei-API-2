from pydantic import BaseModel
from typing import Optional

class AvaliacaoPartida(BaseModel):
    jogador_id: int
    nota: int
    comentario: Optional[str] = None

class AvaliacaoJogador(BaseModel):
    organizador_id: int
    jogador_id: int
    nota: int
