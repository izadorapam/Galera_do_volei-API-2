from pydantic import BaseModel, EmailStr
from typing import Optional

class ConviteCreate(BaseModel):
    email: EmailStr
    responsavel_id: int

class AceitarConvite(BaseModel):
    nome: str
    sexo: str
