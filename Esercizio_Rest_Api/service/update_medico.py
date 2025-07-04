from models.medico import Medico
from db_utilities import Connection
import config

def modifica_medico(item: Medico, id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql1 = f'''select * from ospedale.medico where id= {id}'''
    ris = c.query_executor(sql1)
    params = (item.nome,item.cognome,item.matricola,item.ruolo,item.id_specializzazione)
    if item.nome != ris[1] and item.cognome != ris[2] and item.matricola != ris[3] and item.ruolo != ris[4] and item.id_specializzazione != ris[5]:
        sql = f'''
            update ospedale.medico set nome = '{item.nome}', cognome = '{item.cognome}', matricola = '{item.matricola}', ruolo = '{item.ruolo}', id_specializzazione = '{item.id_specializzazione}' where id = {id} returning id
        '''
        c.insert_executor(sql, params)
    elif item.nome != ris[1]:
        sql = f'''
            update ospedale.medico set nome = '{item.nome}'where id = {id} returning id
        '''
        c.insert_executor(sql, params)
    elif item.cognome != ris[2]:
        sql = f'''
            update ospedale.medico set cognome = '{item.cognome}'where id = {id} returning id
        '''
        c.insert_executor(sql, params)
    elif item.matricola != ris[3]:
        sql = f'''
            update ospedale.medico set matricola = '{item.matricola}'where id = {id} returning id
        '''
        c.insert_executor(sql, params)
    elif item.ruolo != ris[4]:
        sql = f'''
            update ospedale.medico set ruolo = '{item.ruolo}'where id = {id} returning id
        '''
        c.insert_executor(sql, params)
    else:
        sql = f'''
            update ospedale.medico set id_specializzazione = '{item.id_specializzazione}' where id = {id} returning id
        '''
        c.insert_executor(sql, params)       