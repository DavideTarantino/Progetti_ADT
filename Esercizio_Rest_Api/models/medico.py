from pydantic import BaseModel,Field
from typing import Optional, Literal

class Medico(BaseModel):
    id : Optional[int] = Field(default=None)
    nome : Optional[str] = Field(default=None)
    cognome : Optional[str] = Field(default=None)
    matricola : Optional[str] = Field(default=None)
    ruolo: Optional[Literal["MEDICO", "SPECIALIZZANDO", "PRIMARIO"]] = Field(default=None)
    id_specializzazione : Optional[int] = Field(default=None)