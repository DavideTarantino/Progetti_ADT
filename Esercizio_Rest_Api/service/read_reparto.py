from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2

def lettura_reparto(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from ospedale.reparto where id='{id}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        reparto_dict = {
            "id": results[0][0],
            "nome": results[0][1],
            "posti_letto": results[0][2],
            "numero_medici": results[0][3],
            "numero_altro_personale": results[0][4],
            "id_specializzazione_reparto": results[0][5]
            }
        return Reparto(**reparto_dict)
    except Exception as e:
        print(e)
        return "errore"
