from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2


def lettura_medico(id):
    c = Connection()
    conn = c.get_conn()
    query = f'''
    select * from ospedale.medico where id='{id}'
    '''
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    return results