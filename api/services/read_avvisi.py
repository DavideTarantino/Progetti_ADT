from db_utilities import Connection
import config
from models.avvisi import Avvisi


def lettura_avvisi(data,messaggio,codice_articolo):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
        select ts, messaggio from avvisi where ts::date >= '{data}' and messaggio = '{messaggio}' and prodotto_id = (select p.id from prodotti p where p.codice_articolo = '{codice_articolo}')
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        avvisi = []
        for x in results:
            valori_dict = {
                    "ts": x[0],
                    "messaggio": x[1]
                }
            avvisi.append(Avvisi(**valori_dict))
        return avvisi
    except Exception as e:
        print(e)
        return "errore"