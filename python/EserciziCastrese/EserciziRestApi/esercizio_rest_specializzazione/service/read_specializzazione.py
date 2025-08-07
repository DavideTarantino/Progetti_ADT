from db_utilities import DbUtils
from models.specializzazione import Specializzazione
import config

def read_specializzazione_by_id(id) : 
    db = DbUtils(config.HOST, config.PORT, config.DATABASE, config.USERNAME, config.PASSWORD)
    sql_query = f'''
    SELECT * FROM ospedale.specializzazione WHERE id = {id}
    '''
    try:
        return_list =  db.execute_select(sql_query)
        if return_list is None:
            return "non esiste"
        specializzazione_dict = {
            "id": return_list[0],
            "abbreviazione": return_list[1],
            "nome_completo": return_list[2],
        }
        return Specializzazione(**specializzazione_dict)
    except Exception as e:
        print(e)
        return "errore"