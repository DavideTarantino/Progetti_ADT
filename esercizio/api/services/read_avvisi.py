from api.db_utilities import Connection
import api.config as config
from api.models.avvisi import Avvisi
from datetime import datetime



def lettura_avvisi(codice_macchinetta,data,messaggio):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    if codice_macchinetta is not None:
        p1 = f'''and a.id_macchinetta = {codice_macchinetta}'''
    else:
        p1 = '--'
    if data is not None and messaggio is not None:
        query = f'''select * from avvisi a
        where a.ts = '{data}' and a.messaggio = '{messaggio}' {p1} '''
    if data is None and messaggio is not None:
        query = f'''select * from avvisi a
        where a.messaggio = '{messaggio}' {p1} '''
    if data is not None and messaggio is None:
        query = f'''select * from avvisi a
        where a.ts >= '{data}' {p1} '''

    if data is None and messaggio is None:
        query = f'select * from avvisi'
        
    if codice_macchinetta is not None and data is None and messaggio is None:
        query = f'''select * from avvisi a
        where a.id_macchinetta = {codice_macchinetta}'''
    print(query)
    
    try:
        results = c.fetch_query(query)
        if results == []:
            return "errore"
        avvisi = []
        for x in results:
            valori_dict = {
                    "codice_macchinetta": x[1],
                    "ts": x[4],
                    "messaggio": x[3]
                }
            avvisi.append(Avvisi(**valori_dict))
        return avvisi
    except Exception as e:
        print(e)
        return "errore",e