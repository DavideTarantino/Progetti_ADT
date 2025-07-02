from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2

def lettura_specializzazioni(abbreviazione):
    c = Connection()
    conn = c.connessione()
    query = f'''
    select * from ospedale.specializzazione where abbreviazione='{abbreviazione}'
    '''
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

'''
select e insert delle altre tabelle mancanti
'''