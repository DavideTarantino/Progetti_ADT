from pydantic import BaseModel, Field
from typing import Optional, Literal

class Giacenze(BaseModel):
    prodotto_id: Optional[str] = None
    quantita: Optional[int] = None