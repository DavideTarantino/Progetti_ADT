from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2


def lettura_medico(id):
    c = Connection()
    conn = c.get_conn()
    query = f'''
    select * from ospedale.medico where id='{id}'
    '''
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        if results == []:
            return "non esiste"
        results = results[0]
        medico_dict = {
                "id": results[0],
                "nome": results[1],
                "cognome": results[2],
                "matricola": results[3],
                "ruolo" : results[4],
                "id_specializzazione": results[5]
            }
        cursor.close()
        return Medico(**medico_dict)
    except Exception as e:
        print(e)
        return "errore"