import smtplib
import config
import time
from datetime import datetime
from db_utilities import Connection

avvisati = []
while True:
    c = Connection(config.host, config.port, config.database, config.username, config.password)
    sql = f''' select max(a.id_audit),(((split_part(p.fascia_oraria::text,' - ',1))::time)-'00:15') as invio_pre, u.email
                from audit a
                JOIN prenotazioni p on p.cod_prenotazione = a.cod_prenotazione
                join utenti u on u.cf = p.cf_utente
                where operazione = 'PRENOTAZIONE_EFFETTUATA' and p.giorno = now()::date
                group by a.cod_prenotazione,a.operazione,p.fascia_oraria,p.giorno, u.email
                '''
    try:
        ba = c.fetch_query(sql)
    except IndexError as e:
        print("naggiamaro")
        break
    except Exception as e:
        print("naggiamaro2")
        break
    for x in ba:
        try:
            confr_inv = str(x[1])[0:4]
            if confr_inv[1] != '0' and confr_inv[1] != '1' and confr_inv[1] != '2':
                confr_inv = f"0{confr_inv}"
            else:
                confr_inv = str(x[1])[0:5]
            print(confr_inv)
            if datetime.now().minute%15 == 0 and (f"{datetime.now().hour}:{datetime.now().minute}") == confr_inv and x[2] not in avvisati:
                avvisati.append(x[2])
                print(avvisati)
                s = smtplib.SMTP('smtp.gmail.com', 587)
                s.starttls()
                s.login(config.sender_id, config.password_smtp)
                s.sendmail(config.sender_id, x[2], 'test')
                s.quit()
                time.sleep(1)
        except IndexError as e:
            print(e)
            break
        except Exception as e:
            print(e)
            break
