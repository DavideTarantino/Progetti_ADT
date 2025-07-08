from pydantic import BaseModel
from typing import Optional, Literal

class Infermiere(BaseModel):
    id : Optional[int] = None
    matricola : Optional[str] = None
    nome : Optional[str] = None
    cognome : Optional[str] = None
    tipo_spec : Optional[Literal["INFERMIERE", "COORDINATORE INFERMIERI"]] = None
    id_reparto : Optional[int] = None
    id_specializzazione : Optional[int] = None