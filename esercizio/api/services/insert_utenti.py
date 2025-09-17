from models.utenti import Utenti
from db_utilities import Connection
import config
import psycopg2

def inserimento_utente(item: Utenti):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.nome, item.cognome,item.cf,item.email,item.attivo)
    sql = '''INSERT INTO public.utenti (nome, cognome, cf, email, attivo)
    VALUES (%s, %s, %s, %s, %s)
    RETURNING id
    '''
    id_creato = c.insert_executor(sql, dat)
    return id_creato


