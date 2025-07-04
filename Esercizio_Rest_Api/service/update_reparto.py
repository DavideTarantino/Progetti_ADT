from models.reparto import Reparto
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse

def modifica_reparto(item: Reparto,id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql1 = f'''select * from ospedale.reparto where id= {id}'''
    ris = c.query_executor(sql1)
    params = (item.id,item.nome,item.posti_letto,item.numero_medici,item.numero_altro_personale,item.id_specializzazione_reparto)
    
    if item.nome != ris[1] or item.posti_letto != ris[2] or item.numero_medici != ris[3] or item.numero_altro_personale != ris[4] or item.id_specializzazione_reparto != ris[5]:
        sql = f"""    
        UPDATE ospedale.reparto
        SET nome = '{item.nome}', posti_letto = {item.posti_letto}, numero_medici = {item.numero_medici}, numero_altro_personale = {item.numero_altro_personale}, id_specializzazione_reparto = {item.id_specializzazione_reparto}
        WHERE id= {id}
        RETURNING id
        """
        c.insert_executor(sql,params)
    elif item.nome != ris[1]:
        sql = f"""    
        UPDATE ospedale.reparto
        SET nome = '{item.nome}'
        WHERE id= {id}
        RETURNING id
        """
        c.insert_executor(sql,params)
    elif item.posti_letto != ris[2]:
        sql = f"""    
        UPDATE ospedale.reparto
        SET posti_letto = {item.posti_letto}
        WHERE id= {id}
        RETURNING id
        """
        c.insert_executor(sql,params)
    elif item.numero_medici != ris[3]:
        sql = f"""    
        UPDATE ospedale.reparto
        SET numero_medici = {item.numero_medici}
        WHERE id= {id}
        RETURNING id
        """
        c.insert_executor(sql,params)
    elif item.numero_altro_personale != ris[4]:
        sql = f"""    
        UPDATE ospedale.reparto
        SET numero_altro_personale = {item.numero_altro_personale}
        WHERE id= {id}
        RETURNING id
        """
        c.insert_executor(sql,params)
    elif item.id_specializzazione_reparto != ris[5]:
        sql = f"""    
        UPDATE ospedale.reparto
        SET id_specializzazione_reparto = {item.id_specializzazione_reparto}
        WHERE id= {id}
        RETURNING id
        """
        c.insert_executor(sql,params)

        
            