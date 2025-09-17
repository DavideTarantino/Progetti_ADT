from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime

class Sale(BaseModel):
    cod_sala: Optional[int] = None
    nome: Optional[str] = None
    capienza: Optional[int] = None
    manutenzione: Optional[bool] = None
    disponibilita_giorni: Optional[Literal["Lunedi", "Martedi", "Mercoledi", "Giovedi", "Venerdi"]] = None
    disponibilita_orari: Optional[Literal[""]] = None