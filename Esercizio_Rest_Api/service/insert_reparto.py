from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2

def inserimento_reparto(item: Reparto):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.nome,item.posti_letto,item.numero_medici,item.numero_altro_personale,item.id_specializzazione_reparto)
    sql = '''
    INSERT INTO ospedale.reparto (nome, posti_letto, numero_medici, numero_altro_personale, id_specializzazione_reparto )
    VALUES (%s, %s, %s, %s, %s)
    RETURNING id
    '''
    id_creato = c.insert_executor(sql, dat)
    return id_creato