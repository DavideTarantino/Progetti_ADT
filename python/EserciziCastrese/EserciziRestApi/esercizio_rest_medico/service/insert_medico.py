from db_utilities import DbUtils
from models.medico import Medico
import config
 
def insert_medico_service(m: Medico, columns):
    db = DbUtils(config.HOST, config.PORT, config.DATABASE, config.USERNAME, config.PASSWORD)
    sql = """
        INSERT INTO ospedale.medico (nome, cognome, matricola, ruolo, id_specializzazione)
        VALUES (%s, %s, %s, %s::ospedale.medico_ruolo_enum, %s)
        RETURNING id
    """
    params = (m.nome, m.cognome, m.matricola, m.ruolo, m.id_specializzazione)
    new_id = db.execute_query_insert(sql, params)
    return new_id
