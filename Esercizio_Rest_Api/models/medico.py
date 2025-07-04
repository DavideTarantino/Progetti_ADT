from pydantic import BaseModel, Field
from typing import Optional, Literal

class Medico(BaseModel):
    id: Optional[int] = None
    nome: Optional[str] = None
    cognome: Optional[str] = None
    matricola: Optional[str] = None
    ruolo: Optional[Literal["MEDICO", "SPECIALIZZANDO", "PRIMARIO"]] = None
    id_specializzazione: Optional[int] = None
