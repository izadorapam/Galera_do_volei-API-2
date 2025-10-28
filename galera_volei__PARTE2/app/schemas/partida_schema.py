from pydantic import BaseModel
from typing import Optional

class PartidaCreate(BaseModel):
    local: str
    data: str  # YYYY-MM-DD
    categoria: str
    tipo: str

class PartidaResponse(BaseModel):
    id: int
    local: str
    data: str
    categoria: str
    tipo: str
    situacao: str
