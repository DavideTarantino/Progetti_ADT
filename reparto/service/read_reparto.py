from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2

def lettura_reparto(id):
    c = Connection()
    conn = c.connessione()
    query = f'''
    select * from ospedale.reparto where id='{id}'
    '''
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results
