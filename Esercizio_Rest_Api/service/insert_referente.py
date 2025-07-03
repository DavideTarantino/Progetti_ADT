from models.referente import Referente
from db_utilities import Connection
import config
import psycopg2

def inserimento_referente(item: Referente, columns):
    c = Connection()
    conn = c.get_conn()
    dat = (item.mat_medico,item.mat_referente)
    sql = '''INSERT INTO ospedale.referente (mat_medico, mat_referente) VALUES (%s, %s)'''
    try:
        cursor = conn.cursor()
        cursor.execute(sql,dat)
        conn.commit()
        cursor.close()
        return {
            'message': f'operazione completata con successo aggiunti {item.mat_medico}, {item.mat_referente}'
            }
    except Exception as e:
        print(e)
        return "Errore"