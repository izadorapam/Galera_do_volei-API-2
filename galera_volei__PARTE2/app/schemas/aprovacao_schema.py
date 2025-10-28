from pydantic import BaseModel

class AprovarAdesao(BaseModel):
    status: str  # 'Aprovado' ou 'Rejeitado'
