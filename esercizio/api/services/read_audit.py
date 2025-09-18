from models.audit import Audit
from db_utilities import Connection
import config


def lettura_audit(id_audit):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    query = f'''
    Select * from sale where cod_sala = '{id_audit}'
    '''
    try:
        results = c.fetch_query(query)
        if results is None:
            return "non esiste"
        valori_dict = {
                "id_audit": results[0][0],
                "operazione": results[0][1],
                "who_created": results[0][2],
                "codice_prenotazione": results[0][3],
                "id_utente" : results[0][4],
                "created_at": results[0][5]
            }
        return Audit(**valori_dict)
    except Exception as e:
        print(e)
        return "errore"