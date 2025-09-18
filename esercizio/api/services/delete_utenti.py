from db_utilities import Connection
import config
from datetime import datetime

def cancellazione_utente(cf):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f"""update utenti
    set attivo = False, 
    updated_at = '{datetime.now()}', 
    deleted_at = '{datetime.now()}'
    where cf = '{cf}'"""
    try:
        esec = c.query_executor2(sql)
        return esec
    except Exception as e:
        print(e)