from pydantic import BaseModel


class Reparto(BaseModel):
    id: int
    nome: str
    posti_letto: int
    numero_medici: int
    numero_altro_personale: int
    id_specializzazione_reparto: int