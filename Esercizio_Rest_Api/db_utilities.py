import psycopg2 as pg


class Connection():
    conn_params : any
    def __init__(self, host, port, dbname,user, password):
        self.conn_params = {
            "host": host,
            "port": port,
            "dbname": dbname,
            "user": user,
            "password": password,
        }
        self.conn = None
    
    def connection_creator(self):
        if self.conn is None or self.conn.closed:
            self.conn = pg.connect(**self.conn_params)

    def connection_destructor(self):
        if self.conn and not self.conn.closed:
            self.conn.close()

    def query_executor(self, sql: str,fetch_all=False ):
        self.connection_creator()
        with self.conn.cursor() as cur:
            cur.execute(sql)
            if fetch_all:
                return cur.fetchall()
            else:
                return cur.fetchone()
    
    def insert_executor(self, sql: str, params: tuple = ()):
        self.connection_creator()
        try:
            with self.conn.cursor() as cur:
                cur.execute(sql)
            self.conn.commit()
            id_creato = cur.fetchone()[0]
            return id_creato
        except Exception as e:
            print(e)
            return None
        finally:
            self.connection_destructor()
        
    
    def __del__(self):
        self.connection_destructor()