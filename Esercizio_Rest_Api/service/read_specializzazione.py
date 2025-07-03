from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse


def lettura_specializzazioni(abbreviazione):
    c = Connection()
    conn = c.get_conn()
    query = f'''
    select * from ospedale.specializzazione where abbreviazione='{abbreviazione}'
    '''
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    return results
