from pydantic import BaseModel
from typing import Optional, Literal

class Presenze(BaseModel):
    id: Optional[int] = None
    matricola_infermiere: Optional[str] = None
    matricola_medico: Optional[str] = None
    orario: Optional[int] = None
    verso: Optional[Literal["ENTRATA", "USCITA"]] = None