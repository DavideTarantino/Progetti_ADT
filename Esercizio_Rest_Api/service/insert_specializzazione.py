from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse

def inserimento_specializzazione(item: Specializzazione, columns):
    try:
        c = Connection()
        conn = c.get_conn()
        dat = (item.abbreviazione,item.nome_completo)
        sql = '''INSERT INTO ospedale.specializzazione (abbreviazione, nome_completo) VALUES (%s, %s) RETURNING id'''
        cursor = conn.cursor()
        cursor.execute(sql,dat)
        new_id = cursor.fetchone()[0]
        conn.commit()
        cursor.close()
        return new_id
    except Exception as e:
        return None