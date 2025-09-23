from db_utilities import Connection
import config

def cancellazione_prenotazione(cod_prenotazione):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f"delete from prenotazioni where cod_prenotazione = '{cod_prenotazione}'"
    try:
        sql2 =f"""select id from utenti where cf = (select cf_utente from prenotazioni where cod_prenotazione = '{cod_prenotazione}')"""
        id_dele = c.fetch_query(sql2)[0][0]
        esec = c.query_executor2(sql)
        sql3 = f"""insert into audit (operazione, who_created, cod_prenotazione, id_utente) values
        ('PRENOTAZIONE_CANCELLATA', 'SISTEMA', '{cod_prenotazione}', {id_dele})"""
        c.query_executor(sql3)
        return esec
    except Exception as e:
        print(e)

def cancellazione_prenotazione_update(cod_prenotazione):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f"update prenotazioni set prenotazione_cancellata = '1' where cod_prenotazione = '{cod_prenotazione}'"
    try:
        sql2 =f"""select id from utenti where cf = (select cf_utente from prenotazioni where cod_prenotazione = '{cod_prenotazione}')"""
        id_dele = c.fetch_query(sql2)[0][0]
        esec = c.query_executor2(sql)
        sql3 = f"""insert into audit (operazione, who_created, cod_prenotazione, id_utente) values
        ('PRENOTAZIONE_CANCELLATA', 'SISTEMA', '{cod_prenotazione}', {id_dele})"""
        c.query_executor(sql3)
        return esec
    except Exception as e:
        print(e)