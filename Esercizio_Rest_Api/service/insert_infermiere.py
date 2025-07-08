from models.infermiere import Infermiere
from db_utilities import Connection
import config
import psycopg2

def inserimento_infermiere(item: Infermiere):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.matricola, item.nome,item.cognome,item.tipo_spec,item.id_reparto, item.id_specializzazione)
    sql = '''INSERT INTO ospedale.infermiere (matricola, nome, cognome, tipo_spec, id_reparto, id_specializzazione)
    VALUES (%s, %s, %s, %s, %s, %s)
    RETURNING id
    '''
    id_creato = c.insert_executor(sql, dat)
    return id_creato