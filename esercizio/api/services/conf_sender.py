import smtplib
import config as c
from email.message import EmailMessage


def conf_sender(destinatario,nome_sala: str,fascia_oraria: str,n_persone: int):
    mes = f"""Subject: Conferma prenotazione
    Grazie per aver prenotato la sala: {nome_sala} per le ore {fascia_oraria} per {n_persone} persone
    """
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(c.sender_id, c.password_smtp)
    s.sendmail(c.sender_id, destinatario, mes)
    print(mes)
    s.quit()