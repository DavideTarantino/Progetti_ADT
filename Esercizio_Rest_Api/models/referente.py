from pydantic import BaseModel,Field
from typing import Optional

class Referente(BaseModel):
    id: Optional[int] = Field(default= None)
    mat_medico: Optional[str] = Field(default= None)
    mat_referente: Optional[str] = Field(default= None)