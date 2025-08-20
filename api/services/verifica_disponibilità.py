from db_utilities import Connection
import config
from models.disponibilita import Disponibilita


def verifica_disponibilita(codice_articolo):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select p.codice_articolo, g.quantita, p.prezzo_cent
    from prodotti p
    inner join giacenze g on p.id = g.prodotto_id
    where codice_articolo = '{codice_articolo}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        results
        valori_dict = {
                "codice_articolo": results[0][0],
                "quantita": results[0][1],
                "prezzo": results[0][2]
                }
        return Disponibilita(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"