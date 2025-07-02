from pydantic import BaseModel

class Medico(BaseModel):
    id : int
    nome : str
    cognome : str
    matricola : str
    ruolo : str
    id_specializzazione : int