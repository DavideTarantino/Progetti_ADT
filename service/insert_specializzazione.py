from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2

def inserimento_specializzazione(item: Specializzazione, columns):
    conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
    dat = (item.abbreviazione,item.nome_completo)
    sql = '''INSERT INTO ospedale.specializzazione (abbreviazione, nome_completo) VALUES (%s, %s)'''
    cursor = conn.cursor()
    cursor.execute(sql,dat)
    conn.commit()
    cursor.close()
    conn.close()
    return {
        'message': f'operazione completata con successo aggiunti {item.abbreviazione}, {item.nome_completo}'
        }