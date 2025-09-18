from models.utenti import Utenti
from db_utilities import Connection
import config
import psycopg2

def inserimento_utente(item: Utenti):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.nome, item.cognome,item.cf,item.email,item.attivo)
    sql = f'''select * from public.utenti where cf = '{item.cf}' '''
    res = c.fetch_query(sql)
    if res == []:
        sql = f'''INSERT INTO public.utenti (nome, cognome, cf, email, attivo)
        VALUES ('{item.nome}','{item.cognome}','{item.cf}','{item.email}',{item.attivo})
        RETURNING id
        '''
        id_creato = c.insert_executor(sql, dat)
        return id_creato
    else:
        sql = f'''select attivo from utenti where cf = '{item.cf}' '''
        res = c.fetch_query(sql)
        if res[0][0] is True:
            return "utente_presente"
        if res[0][0] is False:
            sql = f'''update utenti set attivo = True, deleted_at = Null where cf = '{item.cf}' '''
            try:
                c.query_executor(sql)
                return "utente_riattivato"
            except:
                return "errore"
        else :
            return "errore"

