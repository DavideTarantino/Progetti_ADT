from pydantic import BaseModel

class Specializzazione(BaseModel):
    id : int
    abbreviazione : str
    nome_completo : str
