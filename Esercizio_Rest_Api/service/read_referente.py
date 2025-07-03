from models.referente import Referente
from db_utilities import Connection
import config
import psycopg2

def lettura_referente(id):
    c = Connection()
    conn = c.get_conn()
    query = f'''
    select * from ospedale.referente where id='{id}'
    '''
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    return results
