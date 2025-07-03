from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse


def lettura_specializzazioni(id):
    c = Connection()
    conn = c.get_conn()
    query = f'''
    select * from ospedale.specializzazione where id='{id}'
    '''
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        if results == []:
            return "non esiste"
        results = results[0]
        specializzazione_dict = {
            "id": results[0],
            "abbreviazione": results[1],
            "nome_completo": results[2]
    }
        cursor.close()
        return Specializzazione(**specializzazione_dict)
    except Exception as e:
        print(e)
        return "errore"
