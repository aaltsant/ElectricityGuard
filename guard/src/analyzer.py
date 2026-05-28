from datetime import datetime, timedelta

def analysoi_hinnat(fng_data):
  """
  Analysoi Fingridistä saadun hintadatan ja tekee siitä tiivistelmän.
  Muuttaa UTC-ajan Suomen aikaan (UTC+3) ja hinnan muotoon snt/kWh.
  """
  if not fng_data:
    return "Ei hintadataa saatavilla tälle päivälle."

  analyysi = []
  yhteishinta = 0

  for tunti in fng_data:
    # 1. HINNAN MUUTOS: €/MWh -> snt/kWh (jaetaan hinta 10:llä)
    hinta_mwh = tunti.get("value", 0)
    hinta_kwh = round(hinta_mwh / 10, 2)

    # 2. AIKAVYÖHYKKEEN MUUTOS: UTC -> Suomen aika (UTC+3)
    iso_aika_str = tunti.get("startTime").replace("Z", "")
    utc_aika = datetime.fromisoformat(iso_aika_str)
    suomen_aika = utc_aika + timedelta(hours=3)
    kello_str = suomen_aika.strftime("%H:%M")

    analyysi.append({
      "Aika": kello_str,
      "Hinta": hinta_kwh
    })
    yhteishinta += hinta_kwh

  # Järjestetään hinnat halvimmasta kalleimpaan
  jarjestetty = sorted(analyysi, key=lambda x: x["Hinta"])

  keskihinta = round(yhteishinta / len(analyysi), 2)
  halvin_tunti = jarjestetty[0]
  kallein_tunti = jarjestetty[-1]

  # Etsitään 3 halvinta aikaa pyykinpesuun
  parhaat_ajat = [t["Aika"] for t in jarjestetty[:3]]
  parhaat_ajat_str = ", ".join(parhaat_ajat)

  # Luodaan tekstimuotoinen tiivistelmä sähköpostia varten
  raportti = (
    f"--- Päivän sähkökatsaus (Suomen aikaa) ---\n"
    f"Päivän keskihinta: {keskihinta} snt/kWh\n\n"
    f"🟢 Halvinta on klo {halvin_tunti['Aika']} ({halvin_tunti['Hinta']} snt/kWh)\n"
    f"🔴 Kalleinta on klo {kallein_tunti['Aika']} ({kallein_tunti['Hinta']} snt/kWh)\n\n"
    f"🧺 Pyykinpesuvinkki:\n"
    f"Parhaat ajat kodinkoneiden käynnistämiseen tänään alkavat klo: {parhaat_ajat_str}"
  )

  return raportti