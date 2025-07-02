from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2
from psycopg2.extras import RealDictCursor


def lettura_medico(id):
    c = Connection()
    conn = c.connessione()
    query = f'''
    select * from ospedale.medico where id='{id}'
    '''
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results