from models.referente import Referente
from db_utilities import Connection
import config
import psycopg2

def inserimento_referente(item: Referente):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = '''INSERT INTO ospedale.referente (mat_medico, mat_referente) VALUES (%s, %s) RETURNING id'''
    dat = (item.mat_medico,item.mat_referente)
    id_creato = c.insert_executor(sql, dat)
    return id_creato
