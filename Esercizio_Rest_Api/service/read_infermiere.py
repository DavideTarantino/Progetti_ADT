from models.infermiere import Infermiere
from db_utilities import Connection
import config
import psycopg2

def lettura_infermiere(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from ospedale.infermiere where id='{id}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        infermiere_dict = {
                "id": results[0][0],
                "matricola": results[0][1],
                "nome": results[0][2],
                "cognome": results[0][3],
                "tipo_spec" : results[0][4],
                "id_reparto": results[0][5],
                "id_specializzazione": results[0][6]
            }
        return Infermiere(**infermiere_dict)
    except Exception as e:
        print(e)
        return "errore"