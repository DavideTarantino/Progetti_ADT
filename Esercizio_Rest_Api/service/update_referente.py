from models.referente import Referente
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse

def modifica_referente(item: Referente,id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql1 = f'''select * from ospedale.referente where id= {id}'''
    ris = c.query_executor(sql1)
    params = (item.mat_medico,item.mat_referente,item.id)
    print(ris)
    if item.mat_medico != ris[1] and item.mat_referente == ris[2]:
        sql = f'''update ospedale.referente set mat_medico = '{item.mat_medico}' where id= {id} RETURNING id
        '''
        c.insert_executor(sql,params)
    elif item.mat_medico == ris[1] and item.mat_referente != ris[2]:
        sql = f'''update ospedale.referente set mat_referente = '{item.mat_referente}' where id= {id} RETURNING id
        '''
        c.insert_executor(sql,params)
    elif item.mat_medico != ris[1] and item.mat_referente != ris[2]:
        sql = f'''update ospedale.referente set mat_medico = '{item.mat_medico}', mat_referente = '{item.mat_referente}' where id= {id} RETURNING id
        '''
        c.insert_executor(sql,params)

