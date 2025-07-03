from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2

def inserimento_reparto(item: Reparto, columns):
    c = Connection()
    conn = c.connessione()
    dat = (item.nome,item.posti_letto,item.numero_medici,item.numero_altro_personale,item.id_specializzazione_reparto)
    sql = '''INSERT INTO ospedale.reparto (nome, posti_letto, numero_medici, numero_altro_personale, id_specializzazione_reparto ) VALUES (%s, %s, %s, %s, %s)'''
    cursor = conn.cursor()
    cursor.execute(sql,dat)
    conn.commit()
    cursor.close()
    conn.close()
    return {
        'message': f'operazione completata con successo, aggiunto reparto {item.nome},con posti letto: {item.posti_letto},con nuemro medici: {item.numero_medici},con numero altro personale: {item.numero_altro_personale},con Id specializzazione: {item.id_specializzazione_reparto}'
        }