from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse


def lettura_specializzazioni(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from ospedale.specializzazione where id='{id}'
    '''
    try:
        results = c.query_executor(query)
        if results is None:
            return "non esiste"
        specializzazione_dict = {
            "id": results[0],
            "abbreviazione": results[1],
            "nome_completo": results[2]
    }
        return Specializzazione(**specializzazione_dict)
    except Exception as e:
        print(e)
        return "errore"
