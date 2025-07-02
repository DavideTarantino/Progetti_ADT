import psycopg2
import config
import json

class Connection():
    def __init__(self):
        pass
    
    def connessione(self):
        conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
        return conn

    def query_db(self, query):
        try:
            conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
            cursor = conn.cursor()
            cursor.execute(query)
            conn.commit()
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Errore durante l'esecuzione della query: {e}")
            
    def get_medici_per_referente(self,matricola_referente):
        try:
            conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
            query = f"""
            SELECT m.nome, m.cognome, m.ruolo, r.mat_referente as referente
        FROM ospedale.medico m
        JOIN ospedale.referente r ON m.matricola = r.mat_medico
        WHERE r.mat_referente = '{matricola_referente}';
            """

            cursor = conn.cursor()
            cursor.execute(query)
            results = cursor.fetchall()

            for row in results:
                print(row)

            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Errore durante l'esecuzione della query: {e}")
            
            
    def conta_reparti_per_specializzazione(self,specializzazione):
        try:
            conn = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
            query = f"""
             SELECT COUNT(*) 
    FROM ospedale.reparto 
    WHERE id_specializzazione_reparto = '{specializzazione}';
            """

            cursor = conn.cursor()
            cursor.execute(query)
            results = cursor.fetchall()[0]

            for row in results:
                print(row)

            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Errore durante l'esecuzione della query: {e}")
            
            
    def medici_raggruppati_per_referente(self):
        query = """
        SELECT r.mat_referente, m.nome, m.cognome, m.matricola, m.ruolo
        FROM ospedale.referente r
        JOIN ospedale.medico m ON r.mat_medico = m.matricola
        ORDER BY r.mat_referente, m.matricola;
        """
        try:
            connection = psycopg2.connect(
                host=config.host,
                database=config.database,
                user=config.username,
                password=config.password,
                port=config.port
            )
            cursor = connection.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()

            risultato = {}

            for row in rows:
                chiave = row[0]
                valore = {
                    "matricola": row[3],
                    "nome": row[1],
                    "cognome": row[2],
                    "ruolo": row[4]
                }
                lista_medici = risultato.get(chiave)
                if lista_medici is None:
                    risultato[chiave] = [valore]
                else:
                    lista_medici.append(valore)

            with open("data.json", "w", encoding="utf-8") as f:
                json.dump(dict(sorted(risultato.items())), f, indent=4)

            print(json.dumps(risultato, indent=4))

            cursor.close()
            connection.close()
        except Exception as e:
            print(f"Errore nella query JSON: {e}")