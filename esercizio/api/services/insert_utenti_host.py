from models.utenti import Utenti_insert
from db_utilities import Connection
from datetime import datetime
import config

def inserimento_utente(item: Utenti_insert):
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
        sql2 = f"""insert into audit (operazione, who_created, id_utente) values
                ('UTENTE_REGISTRATO', 'SISTEMA', {id_creato})"""
        c.query_executor(sql2)
        return id_creato
    else:
        if res[0][5] is True:
            return "utente_presente"
        elif res[0][5] is False:
            sql = f'''update utenti set attivo = True, updated_at = '{datetime.now()}', deleted_at = Null where cf = '{item.cf}' '''
            try:
                c.query_executor(sql)
                sql2 = f"""insert into audit (operazione, who_created, id_utente) values
                ('UTENTE_MODIFICATO', 'SISTEMA', {res[0][0]})"""
                c.query_executor(sql2)
                return "utente_riattivato"
            except:
                return "errore"
        else :
            return "errore"

