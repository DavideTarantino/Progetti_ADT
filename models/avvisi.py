from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime


class avvisi(BaseModel):
    ts: Optional[datetime] = None
    messaggio: Optional[str] = None