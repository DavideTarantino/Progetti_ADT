from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2

def lettura_reparto(id):
    c = Connection()
    conn = c.get_conn()
    query = f'''
    select * from ospedale.reparto where id='{id}'
    '''
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        if results == []:
            return "non esiste"
        results = results[0]
        reparto_dict = {
            "id": results[0],
            "nome": results[1],
            "posti_letto": results[2],
            "numero_medici": results[3],
            "numero_altro_personale": results[4],
            "id_specializzazione_reparto": results[5]
            }
        cursor.close()
        return Reparto(**reparto_dict)
    except Exception as e:
        print(e)
        return "errore"
