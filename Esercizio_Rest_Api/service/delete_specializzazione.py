from models.specializzazione import Specializzazione
from db_utilities import Connection
import config
import psycopg2
from fastapi.responses import JSONResponse

def elimina_specializzazione(id):
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f"delete from ospedale.specializzazione where id={id}"
    try:
        c.query_executor(sql)
        return id
    except Exception as e:
        print(e)
        return None