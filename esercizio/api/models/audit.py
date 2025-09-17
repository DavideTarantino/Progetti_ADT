from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime

class Audit(BaseModel):
    id_audit: Optional[int] = None
    operazione: Optional[Literal['UTENTE_REGISTRATO', 'UTENTE_MODIFICATO', 'UTENTE_RIMOSSO',
						'PRENOTAZIONE_EFFETTUATA', 'PRENOTAZIONE_CANCELLATA',
						'CHECKOUT_EFFETTUATO', 'EMAIL_INVIATA']] = None
    who_created: Optional[Literal["'SISTEMA', 'UTENTE', 'BATCH'"]] = None
    codice_prenotazione: Optional[str] = None
    id_utente: Optional[int] = None
    created_at: Optional[datetime] = None
    
    