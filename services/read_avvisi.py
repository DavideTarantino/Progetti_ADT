from db_utilities import Connection
import config
from models.avvisi import avvisi


def lettura_avvisi(data):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
        select ts, messaggio from avvisi where ts::date >= '{data}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        valori_dict = {
                "ts": results[0][0],
                "messaggio": results[0][1]
            }
        return avvisi(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"