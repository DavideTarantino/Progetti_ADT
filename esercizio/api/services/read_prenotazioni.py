from models.prenotazioni import Prenotazioni
from db_utilities import Connection
import config


def lettura_prenotazioni(codice_prenotazioni):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    Select * from prenotazioni where cod_prenotazione = '{codice_prenotazioni}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "errore"
        valori_dict = {
                "cod_prenotazione": results[0][0],
                "cod_sala": results[0][1],
                "cf_utente": results[0][2],
                "giorno": results[0][3],
                "ora_inizio" : results[0][4],
                "ora_fine": results[0][5],
                "partecipanti_previsti": results[0][6],
                "created_at": results[0][7]
            }
        return Prenotazioni(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"