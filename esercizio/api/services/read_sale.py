from models.sale import Sale
from db_utilities import Connection
import config


def lettura_sale(codice_sala):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select * from sale where cod_sala = '{codice_sala}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        valori_dict = {
                "cod_sala": results[0][0],
                "nome": results[0][1],
                "capienza": results[0][2],
                "manutenzione": results[0][3],
                "disponibilita_giorni" : results[0][4],
                "disponibilita_orari": results[0][5]
            }
        return Sale(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"