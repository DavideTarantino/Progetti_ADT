from db_utilities import Connection
import config

def cancellazione_prenotazione(cod_prenotazione):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f"delete from prenotazioni where cod_prenotazione = '{cod_prenotazione}'"
    try:
        esec = c.query_executor2(sql)
        return esec
    except Exception as e:
        print(e)
    