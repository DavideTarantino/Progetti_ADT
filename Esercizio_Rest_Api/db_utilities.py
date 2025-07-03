import psycopg2
import config
import json

class Connection():
    
    def __init__(self):
        self.conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
        
    def get_conn(self):
        return self.conn
    
    def __del__(self):
        try:
            if self.conn:
                self.conn.close()
        except:
            pass