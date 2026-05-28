import os
import requests
from datetime import datetime

def hae_sahkon_hinnat():
  """
  Hakee sähkön pörssihinnat Fingridin rajapinnasta kuluvalle päivälle.
  """
  # Haetaan API-avain .env-tiedostosta
  api_key = os.getenv("FINGRID_API_KEY")

  if not api_key:
    raise ValueError("Virhe: FINGRID_API_KEY puuttuu .env-tiedostosta!")

  # Fingridin spot-hinnan dataset ID on 244
  dataset_id = 244
  url = f"https://data.fingrid.fi/api/datasets/{dataset_id}/data"

  # Määritetään aikaväli: tämä päivä klo 00:00 -> klo 23:59
  tanaan = datetime.now().strftime("%Y-%m-%d")
  alku_aika = f"{tanaan}T00:00:00Z"
  loppu_aika = f"{tanaan}T23:59:59Z"

  headers = {
    "x-api-key": api_key,
    "Accept": "application/json"
  }

  params = {
    "startTime": alku_aika,
    "endTime": loppu_aika,
    "pageSize": 100
    }

  try:
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    # Fingrid palauttaa datan 'data'-listassa
    hintoja = response.json().get("data", [])
    return hintoja

  except requests.exceptions.RequestException as e:
    print(f"Virhe haettaessa dataa Fingridistä: {e}")
    return []