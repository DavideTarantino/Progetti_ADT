from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2

def lettura_specializzazioni(abbreviazione):
    conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
    query = f'''
    select * from ospedale.specializzazione where abbreviazione='{abbreviazione}'
    '''
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results