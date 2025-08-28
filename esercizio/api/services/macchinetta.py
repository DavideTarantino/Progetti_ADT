from api.db_utilities import Connection
import api.config as config
from api.models.macchinetta import Macchinetta,MacchinettaIndirizzo


def lettura_macchinette():
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
select id,indirizzo from macchinette
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        prodotti = []
        for x in results:
            valori_dict = {
                    "id": x[0],
                    "indirizzo": x[1]
                }
            prodotti.append(Macchinetta(**valori_dict))
        return prodotti
    except Exception as e:
        print(e)
        return "errore"
    

def lettura_macchinette_per_indirizzo(indirizzo):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
        select id,indirizzo,coordinate from macchinette
        where lower(indirizzo) = lower('{indirizzo}')
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        valori_dict = {
                "id": results[0][0],
                "indirizzo": results[0][1],
                "coordinate": results[0][2]
            }
        return MacchinettaIndirizzo(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"