import psycopg2 as pg

class DbUtils:
    conn_params : any
    def __init__(self, host, port, dbname, user, password):
        self.conn_params = {
            "host": host,
            "port": port,
            "dbname": dbname,
            "user": user,
            "password": password,
        }
        self.conn = None

    def crea_connessione(self):
        if self.conn is None or self.conn.closed:
            self.conn = pg.connect(**self.conn_params)

    def chiudi_connessione(self):
        if self.conn and not self.conn.closed:
            self.conn.close()

    def execute_query(self, sql: str):
        self.crea_connessione()
        with self.conn.cursor() as cur:
            cur.execute(sql)
        self.conn.commit()

    def execute_query_insert(self, sql: str, params: tuple = ()):
        self.crea_connessione()
        try:
            with self.conn.cursor() as cur:
                cur.execute(sql)
            self.conn.commit()
            new_id = cur.fetchone()[0]
            return new_id
        except Exception as e:
            print(e)
            return None
        finally:
            self.chiudi_connessione()

    def execute_select(self, sql: str, fetch_all=False):
        self.crea_connessione()
        with self.conn.cursor() as cur:
            cur.execute(sql)
            if fetch_all:
                return cur.fetchall()
            else:
                return cur.fetchone()

    def __del__(self):
        self.chiudi_connessione()
