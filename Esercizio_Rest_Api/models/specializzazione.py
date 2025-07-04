from pydantic import BaseModel,Field
from typing import Optional


class Specializzazione(BaseModel):
    id: Optional[int] = Field(default= None)
    abbreviazione: Optional[str] = Field(default=None)
    nome_completo: Optional[str] = Field(default= None)