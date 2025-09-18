from models.sale import Sale
from db_utilities import Connection
import config

def inserimento_sala(item: Sale):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.nome, item.capienza, item.manutenzione, item.disponibilita_giorni, item.disponibilita_orari)
    sql = '''INSERT INTO public.utenti (nome, capienza, manutenzione, disponibilita_giorni, disponibilita_orari)
    VALUES (%s, %s, %s, %s, %s)
    RETURNING id
    '''
    try:
        sala = c.insert_executor(sql, dat)
        return sala
    except Exception as e:
        print(e)