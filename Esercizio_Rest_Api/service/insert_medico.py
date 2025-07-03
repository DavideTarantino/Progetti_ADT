from models.medico import Medico
from db_utilities import Connection
import config
import psycopg2

def inserimento_medico(item: Medico, columns):
    c = Connection()
    conn = c.get_conn()
    dat = (item.nome, item.cognome,item.matricola,item.ruolo,item.id_specializzazione)
    sql = '''INSERT INTO ospedale.medico (nome, cognome, matricola, ruolo, id_specializzazione) VALUES (%s, %s, %s, %s, %s)'''
    try:
        cursor = conn.cursor()
        cursor.execute(sql,dat)
        conn.commit()
        cursor.close()
        return {
            'message': f'operazione completata con successo aggiunto/a {item.nome} {item.cognome},con matricola: {item.matricola}, con ruolo: {item.ruolo}, con Id specializzazione: {item.id_specializzazione}'
            }
    except Exception as e:
        print(e)
        return "Errore"