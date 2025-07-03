from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2

def inserimento_medico(item: Medico):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.nome, item.cognome,item.matricola,item.ruolo,item.id_specializzazione)
    sql = '''INSERT INTO ospedale.medico (nome, cognome, matricola, ruolo, id_specializzazione)
    VALUES (%s, %s, %s, %s, %s)
    RETURNING id
    '''
    id_creato = c.insert_executor(sql, dat)
    return id_creato