from db_utilities import Connection
import config
from models.prodotti_generale import Prodotti_All


def lettura_prodotti():
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    select p.codice_articolo,p.nome,p.prezzo_cent,g.quantita from prodotti p
    join giacenze g on g.prodotto_id = p.id
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        valori_dict = {
                "codice_articolo": results[0][0],
                "nome": results[0][1],
                "prezzo_cent": results[0][2],
                "quantita" : results[0][3]
            }
        return Prodotti_All(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"