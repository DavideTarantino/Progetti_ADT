from models.medico import Medico
from db_utilities import Connection
import config

def delete_medico(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f'''
            delete from ospedale.medico where id = {id}
        '''
    try:
        c.query_executor(sql)
        return id
    except Exception as e:
        print (e)
        return "errore"