from models.sale import Sale
from db_utilities import Connection
import config

def inserimento_sala(item: Sale):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.nome, item.capienza, item.manutenzione, item.disponibilita_giorni, item.disponibilita_orari)
    sql = f'''INSERT INTO public.sale (nome, capienza, manutenzione, disponibilita_giorni, disponibilita_ore)
    VALUES ('{item.nome}', {item.capienza}, {item.manutenzione}, '{item.disponibilita_giorni}', '{item.disponibilita_orari}')
    returning cod_sala
    '''
    try:
        sala = c.insert_executor(sql, dat)
        if sala is None:
            raise Exception
        return sala
    except Exception as e:
        raise e