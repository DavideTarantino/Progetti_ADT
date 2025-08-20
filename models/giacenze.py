from pydantic import BaseModel, Field
from typing import Optional, Literal

class Giacenze(BaseModel):
    codice_articolo: Optional[str] = None
    quantita: Optional[int] = None