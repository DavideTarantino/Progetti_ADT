from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime

class Prenotazioni(BaseModel):
    cod_prenotazione: Optional[str] = None
    cod_sala: Optional[str] = None
    cf_utente: Optional[str] = None
    giorno: Optional[datetime] = None
    ora_inizio: Optional[str] = None
    ora_fine: Optional[str] = None
    partecipanti_previsti: Optional[int] = None
    created_at: Optional[datetime] = None


class PrenotazioniU(BaseModel):
    cod_prenotazione: Optional[str] = None
    cod_sala: Optional[str] = None
    cf_utente: Optional[str] = None
    giorno: Optional[datetime] = None
    ora_inizio: Optional[str] = None
    ora_fine: Optional[str] = None
    partecipanti_previsti: Optional[int] = None
    created_at: Optional[datetime] = None

