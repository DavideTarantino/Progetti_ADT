from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2

def inserimento_reparto(item: Reparto, columns):
    try:
        c = Connection()
        conn = c.get_conn()
        dat = (item.nome,item.posti_letto,item.numero_medici,item.numero_altro_personale,item.id_specializzazione_reparto)
        sql = '''INSERT INTO ospedale.reparto (nome, posti_letto, numero_medici, numero_altro_personale, id_specializzazione_reparto ) VALUES (%s, %s, %s, %s, %s)'''
        cursor = conn.cursor()
        cursor.execute(sql,dat)
        conn.commit()
        cursor.close()
        return True
    except Exception as e:
        return False