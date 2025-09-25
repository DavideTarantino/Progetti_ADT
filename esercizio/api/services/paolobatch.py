import smtplib
import config
import time
from datetime import datetime
from db_utilities import Connection


while True:
    def sender_email(destinatario,mes):
        c = Connection(config.host, config.port, config.database, config.username, config.password)
        sql = f''' select max(a.id_audit),(((split_part(p.fascia_oraria::text,' - ',1))::time)-'00:15') as invio_pre from audit a
                    JOIN prenotazioni p on p.cod_prenotazione = a.cod_prenotazione
                    where operazione = 'PRENOTAZIONE_EFFETTUATA' and p.giorno = now()::date
                    group by a.cod_prenotazione,a.operazione,p.fascia_oraria,p.giorno
                    '''
        try:
            confr_inv = c.fetch_query(sql)[0][1]
            print(confr_inv,datetime.now())
        except IndexError as e:
            return "nessun_invio_da_effettuare"
        except Exception as e:
            return "errore_query"
        if datetime.now().minute%5 == 0 and datetime.now(). == confr_inv:
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            s.login(config.sender_id, config.password_smtp)
            s.sendmail(config.sender_id, destinatario, mes)
            s.quit()
            time.sleep(60)


    sender_email('passerocarmine05@gmail.com','ciao')