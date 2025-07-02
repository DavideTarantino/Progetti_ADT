from db_utilities import DbUtils
from models.medico import Medico
import config
import json

def read_medico_by_id(id) : 
    db = DbUtils(config.HOST, config.PORT, config.DATABASE, config.USERNAME, config.PASSWORD)
    sql_query = f'''
    SELECT * FROM ospedale.medico WHERE id = {id}
    '''
    try:
        return_list =  db.execute_select(sql_query)
        if return_list is None:
            return "non esiste"
        medico_dict = {
            "id": return_list[0],
            "nome": return_list[1],
            "cognome": return_list[2],
            "matricola": return_list[3],
            "ruolo" : return_list[4],
            "id_specializzazione": return_list[5]
        }
        return Medico(**medico_dict)
    except Exception as e:
        print(e)
        return "errore"