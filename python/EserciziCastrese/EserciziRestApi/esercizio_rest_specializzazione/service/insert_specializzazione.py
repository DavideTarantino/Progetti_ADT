from db_utilities import DbUtils
from models.specializzazione import Specializzazione
import config
 
def insert_specializzazione_service(s: Specializzazione, columns):
    db = DbUtils(config.HOST, config.PORT, config.DATABASE, config.USERNAME, config.PASSWORD)
    sql = """
        INSERT INTO ospedale.specializzazione (abbreviazione, nome_completo)
        VALUES (%s, %s)
        RETURNING id
    """
    params = (s.abbreviazione, s.nome_completo)
    new_id = db.execute_query_insert(sql, params)
    return new_id
