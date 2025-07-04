from pydantic import BaseModel,Field
from typing import Optional


class Reparto(BaseModel):
    id: Optional[int] = Field(default=None)
    nome: Optional[str] = Field(default=None)
    posti_letto: Optional[int] = Field(default=None)
    numero_medici: Optional[int] = Field(default=None)
    numero_altro_personale: Optional[int] = Field(default=None)
    id_specializzazione_reparto: Optional[int] = Field(default=None)