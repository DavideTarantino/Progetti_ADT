from api.db_utilities import Connection
import api.config as config
from api.models.avvisi import Avvisi


def lettura_avvisi(codice_macchinetta,data,messaggio,codice_articolo):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
        select m.id,a.ts, a.messaggio 
        from avvisi a
        join macchinette m on m.id = a.id_macchinetta
        where ts::date >= '{data}' 
        and messaggio = '{messaggio}' 
        and prodotto_id = (select p.id from prodotti p where p.codice_articolo = '{codice_articolo}' )
        and m.id = {codice_macchinetta}
    '''
    try:
        results = c.fetch_query(query)
        if results == []:
            return "errore"
        avvisi = []
        for x in results:
            valori_dict = {
                    "codice_macchinetta": x[0],
                    "ts": x[1],
                    "messaggio": x[2]
                }
            avvisi.append(Avvisi(**valori_dict))
        return avvisi
    except Exception as e:
        print(e)
        return "errore"