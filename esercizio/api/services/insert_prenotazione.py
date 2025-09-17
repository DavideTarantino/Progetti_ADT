from models.prenotazioni import Prenotazioni
from db_utilities import Connection
import config
import psycopg2
from datetime import datetime

def inserimento_prenotazione(item: Prenotazioni,sala,giorno):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    dat = (item.cod_prenotazione, item.cod_sala,item.cf_utente,item.giorno,item.ora_inizio,item.ora_fine,item.partecipanti_previsti,item.created_at)
    tm = datetime.now()

    sql = f'''
        SELECT s.nome
        FROM sale s
        WHERE cod_sala = '{item.cf}'''

        

      



  