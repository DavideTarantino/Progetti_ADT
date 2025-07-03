from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse

def inserimento_specializzazione(item: Specializzazione):
        c = Connection(config.host, config.port, config.database, config.username, config.password)
        sql = '''
        INSERT INTO ospedale.specializzazione (abbreviazione, nome_completo)
        VALUES (%s, %s) 
        RETURNING id
        '''
        dat = (item.abbreviazione,item.nome_completo)
        id_creato = c.insert_executor(sql, dat)
        return id_creato