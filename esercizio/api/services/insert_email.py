from models.email import EmailU
from db_utilities import Connection
import config
import psycopg2
 
def inserimento_email(item: EmailU):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.codice_template,item.descrizione,item.messaggio)
    sql = f'''INSERT INTO public.email (codice_template, descrizione, messaggio)
    VALUES ('{item.codice_template}','{item.descrizione}','{item.messaggio}')
    RETURNING email'''
    try:
        status = c.insert_executor(sql, dat)
        return status
    except Exception as e:
        print(e)
        return "errore query"