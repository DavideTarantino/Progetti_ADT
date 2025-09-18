from models.sale import Sale
from db_utilities import Connection
import config


def lettura_sale(cod_sala):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    Select * from sale where cod_sala = '{cod_sala}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        sale_dict = {
            'cod_sala': results[0][0],
            'nome': results[0][1],
            'capienza': results[0][2],
            'cf': results[0][3],
            'manutenzione': results[0][4],
            'disponibilita_giorni': results[0][5],
            'disponibilita_orari': results[0][6]   
        }

        return Sale(**sale_dict)
    except Exception as e:
        print(e)
        return "errore"