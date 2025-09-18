from db_utilities import Connection
import config
from datetime import datetime
from read_utenti import lettura_utenti_id
from models.utenti import Utenti

def aggiornamento_utente(item: Utenti, id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    get = lettura_utenti_id(id)
    head = "update utenti"
    where = f"where id = {id}"
    costruzione = []
    if item.nome is not None and item.nome != get.nome:
        costruzione.append(f"set nome = '{item.nome}'")
    if item.cognome is not None and item.cognome != get.cognome:
        costruzione.append(f"set cognome = '{item.cognome}'")
    if item.cf is not None and item.cf != get.cf:
        costruzione.append(f"set cf = '{item.cf}'")
    if item.attivo is not None and item.attivo != get.attivo:
        costruzione.append(f"set attivo = '{item.attivo}'")
    if item.updated_at is not None and item.updated_at != get.updated_at:
        costruzione.append(f"set updated_at = '{datetime.now()}'")
    stringa = ", ".join(costruzione)
    head = f"{head} {stringa} {where}"
    ogg = (item.nome, item.cognome, item.cf, item.attivo, item.updated_at)
    try:
        c.query_executor(head, ogg)
        return id
    except Exception as e:
        print(e)