from models.referente import Referente
from db_utilities import Connection
import config
import psycopg2

def lettura_referente(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from ospedale.referente where id='{id}'
    '''
    try:
        results = c.query_executor(query)
        if results is None:
            return "non esiste"
        referente_dict = {
            "id": results[0],
            "mat_medico": results[1],
            "mat_referente": results[2]
            }
        return Referente(**referente_dict)
    except Exception as e:
        print(e)
        return "errore"
