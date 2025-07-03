from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2


def lettura_medico(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from ospedale.medico where id='{id}'
    '''
    try:
        results = c.query_executor(query)
        if results is None:
            return "non esiste"
        medico_dict = {
                "id": results[0],
                "nome": results[1],
                "cognome": results[2],
                "matricola": results[3],
                "ruolo" : results[4],
                "id_specializzazione": results[5]
            }
        return Medico(**medico_dict)
    except Exception as e:
        print(e)
        return "errore"