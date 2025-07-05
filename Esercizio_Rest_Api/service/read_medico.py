from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse



def lettura_medico(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from ospedale.medico where id='{id}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        medico_dict = {
                "id": results[0][0],
                "nome": results[0][1],
                "cognome": results[0][2],
                "matricola": results[0][3],
                "ruolo" : results[0][4],
                "id_specializzazione": results[0][5]
            }
        return Medico(**medico_dict)
    except Exception as e:
        print(e)
        return "errore"