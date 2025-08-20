from db_utilities import Connection
import config
from models.prodotti_per_id import Prodotto_per_id


def lettura_prodotti_id(codice_articolo):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select p.codice_articolo,p.nome,p.prezzo_cent,g.quantita,p.attivo from prodotti p
    join giacenze g on g.prodotto_id = p.id
    where p.codice_articolo = '{codice_articolo}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        valori_dict = {
                "codice_articolo": results[0][0],
                "nome": results[0][1],
                "prezzo_cent": results[0][2],
                "quantita" : results[0][3],
                "attivo": results[0][4]
            }
        return Prodotto_per_id(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"