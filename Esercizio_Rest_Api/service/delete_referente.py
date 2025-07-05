from models.referente import Referente
from db_utilities import Connection
import config

def delete_referente(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f'''
            delete from ospedale.referente where id = {id}
        '''
    try:
        c.query_executor(sql)
        return id
    except Exception as e:
        print (e)
        return "errore"
