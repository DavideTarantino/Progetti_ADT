from models.audit import Audit
from db_utilities import Connection
import config


def lettura_audit(operazione,created_at):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    
    if operazione is not None:
        q1 = f"""where LOWER(operazione::text) like LOWER('%{operazione}%')"""
    else:
        q1 = ' '
    if created_at is not None:
        q2 = f""" where created_at = '{created_at}'"""
    else:
        q2 = ' '
    query = f'''
    Select * from audit {q1} {q2}
    '''
    try:
        results = c.fetch_query(query)
        if results == []:
            return "non esiste"
        listone = []
        for x in results:            
            valori_dict = {
                    "id_audit": x[0],
                    "operazione": x[1],
                    "who_created": x[2],
                    "cod_prenotazione": x[3],
                    "id_utente" : x[4],
                    "created_at": x[5].strftime("%Y-%m-%d %H:%M:%S")
                }
            listone.append(Audit(**valori_dict))
        return listone
    except Exception as e:
        print(e)
        return "errore"