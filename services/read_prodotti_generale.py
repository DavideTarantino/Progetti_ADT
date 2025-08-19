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
        prodotti = []
        for x in results:
            valori_dict = {
                    "codice_articolo": x[0],
                    "nome": x[1],
                    "prezzo_cent": x[2],
                    "quantita" : x[3]
                }
            prodotti.append(Prodotti_All(**valori_dict))
        return prodotti
    except Exception as e:
        print(e)
        return "errore"