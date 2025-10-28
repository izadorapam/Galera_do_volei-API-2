from pydantic import BaseModel, Field, constr
from typing import Optional

class JogadorCreate(BaseModel):
    nome: constr(min_length=2)
    idade: int = Field(..., ge=0)
    sexo: constr(min_length=1)
    email: Optional[str] = None

class JogadorResponse(JogadorCreate):
    id: int