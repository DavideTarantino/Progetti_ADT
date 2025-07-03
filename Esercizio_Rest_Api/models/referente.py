from pydantic import BaseModel


class Referente(BaseModel):
    id: int
    mat_medico: str
    mat_referente: str