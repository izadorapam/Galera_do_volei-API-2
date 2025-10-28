from pydantic import BaseModel

class AdesaoRequest(BaseModel):
    jogador_id: int
