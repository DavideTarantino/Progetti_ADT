from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse

def modifica_specializzazione(item: Specializzazione,id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql1 = f'''select * from ospedale.specializzazione where id= {id}'''
    ris = c.query_executor(sql1)
    params = (item.abbreviazione,item.nome_completo,item.id)
    print(ris)
    if item.abbreviazione != ris[1] and item.nome_completo == ris[2]:
        sql = f'''update ospedale.specializzazione set abbreviazione = '{item.abbreviazione}' where id= {id} RETURNING id
        '''
        c.insert_executor(sql,params)
    elif item.abbreviazione == ris[1] and item.nome_completo != ris[2]:
        sql = f'''update ospedale.specializzazione set nome_completo = '{item.nome_completo}' where id= {id} RETURNING id
        '''
        c.insert_executor(sql,params)
    elif item.abbreviazione != ris[1] and item.nome_completo != ris[2]:
        sql = f'''update ospedale.specializzazione set abbreviazione = '{item.abbreviazione}', nome_completo = '{item.nome_completo}' where id= {id} RETURNING id
        '''
        c.insert_executor(sql,params)

