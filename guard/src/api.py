import requests

def hae_sahkon_hinnat():
  """
  Hakee pörssisähkön hinnat avoimesta suomalaisesta API-rajapinnasta.
  Palauttaa hinnat snt/kWh yksikössä sisältäen ALV:n (25.5%).
  """
  # Tämä on virallinen ja avoin pörssisähkön hinta-API
  url = "https://api.porssisahko.net/v1/latest-prices.json"
  
  try:
    vastaus = requests.get(url, timeout=10)

    if vastaus.status_code == 200:
      data = vastaus.json()
      # API palauttaa objektin, jonka sisällä on "prices"-lista
      return data.get("prices", [])
    else:
      print(f"Virhe rajapinnassa: Status {vastaus.status_code}")
      return None

  except Exception as e:
    print(f"Yhteysvirhe rajapintaan: {e}")
    return None