from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime


class Avvisi(BaseModel):
    codice_macchinetta: Optional[int] = None
    ts: Optional[datetime] = None
    messaggio: Optional[str] = None