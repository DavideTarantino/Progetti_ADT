from pydantic import BaseModel,Field
from typing import Optional


class QComposta(BaseModel):
    nome: Optional[str] = Field(default=None)
    cognome: Optional[str] = Field(default=None)
    nome_reparto: Optional[str] = Field(default=None)
    specializzazione: Optional[str] = Field(default=None)