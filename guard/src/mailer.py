import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def lue_vastaanottajat(tiedostopolku="emails.txt"):
  """Lukee vastaanottajien osoitteet tekstitiedostosta."""
  if not os.path.exists(tiedostopolku):
    print(f"Tiedostoa {tiedostopolku} ei löydy.")
    return []

  with open(tiedostopolku, "r", encoding="utf-8") as f:
    osoitteet = [rivi.strip() for rivi in f if rivi.strip() and not rivi.startswith("#")]
  return osoitteet

def laheta_raportti(raportti_teksti):
  """Lähettää pörssisähköraportin kaikille listan vastaanottajille."""
  vastaanottajat = lue_vastaanottajat()
  if not vastaanottajat:
    print("Ei vastaanottajia emails.txt-tiedostossa.")
    return False

  smtp_palvelin = os.getenv("EMAIL_HOST")
  smtp_portti = int(os.getenv("EMAIL_PORT", 587))
  lahettaja = os.getenv("EMAIL_USER")
  salasana = os.getenv("EMAIL_PASSWORD")

  if not all([smtp_palvelin, smtp_portti, lahettaja, salasana]):
    print("Sähköpostiasetuksia puuttuu .env-tiedostosta.")
    return False

  viesti = MIMEMultipart()
  viesti["From"] = lahettaja
  viesti["To"] = ", ".join(vastaanottajat)
  viesti["Subject"] = "Päivän pörssisähkökatsaus & vinkit"

  viesti.attach(MIMEText(raportti_teksti, "plain", "utf-8"))

  try:
    with smtplib.SMTP(smtp_palvelin, smtp_portti) as server:
      server.starttls()
      server.login(lahettaja, salasana)
      server.sendmail(lahettaja, vastaanottajat, viesti.as_string())
    print(f"Sähköposti lähetetty onnistuneesti {len(vastaanottajat)} vastaanottajalle!")
    return True
  except Exception as e:
    print(f"Virhe sähköpostin lähetyksessä: {e}")
    return False