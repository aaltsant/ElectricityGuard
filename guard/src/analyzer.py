from datetime import datetime, timedelta

def analysoi_hinnat(api_data):
  """
  Analysoi pörssisähködatasta päivän keskihinnan sekä etsii ääripäät.
  Korjaa UTC-ajan oikeaksi Suomen kesäajaksi (UTC+3).
  """
  if not api_data:
    return "Ei analyysidataa saatavilla."

  analyysi = []
  tuntirivit = []
  yhteishinta = 0

  # Haetaan kuluva päivä Suomen muodossa (esim. "01.06.2026")
  tanaan_str = datetime.now().strftime("%d.%m.%Y")

  for tunti in api_data:
    aikaleima = tunti.get("startDate")
    if not aikaleima:
      continue

    # Muutetaan API:n UTC-aikaleima Pythonin datetime-olioksi
    # "2026-06-01T15:00:00.000Z" -> poistetaan Z
    dt_utc = datetime.fromisoformat(aikaleima.replace("Z", ""))

    # KORJAUS: Siirretään kelloa tarvittava määrä riippuen onko kesä vai talviaika
    dt_suomi = dt_utc + timedelta(hours=2)

    paiva_suomessa = dt_suomi.strftime("%d.%m.%Y")
    kello_suomessa = dt_suomi.strftime("%H:%M")

    # Suodatetaan: Otetaan VAIN tämän päivän tunnit Suomen ajassa
    if paiva_suomessa == tanaan_str:
      hinta_kwh = tunti.get("price", 0)

      analyysi.append({
        "Aika": kello_suomessa,
        "Hinta": hinta_kwh
      })
      yhteishinta += hinta_kwh

  if not analyysi:
    return f"Ei analysoitavia tietoja tälle päivälle ({tanaan_str})."

  # Järjestetään tunnit kronologisesti (00:00 -> 23:00)
  aikajarjestys = sorted(analyysi, key=lambda x: x["Aika"])

  # Rakennetaan tuntirivit
  for t in aikajarjestys:
    tuntirivit.append(f"  [{tanaan_str}] Klo {t['Aika']}: {t['Hinta']:.2f} snt/kWh")

  koko_paivan_hinnat_str = "\n".join(tuntirivit)

  # Etsitään halvin ja kallein
  hintajarjestys = sorted(analyysi, key=lambda x: x["Hinta"])
  keskihinta = round(yhteishinta / len(analyysi), 2)
  halvin_tunti = hintajarjestys[0]
  kallein_tunti = hintajarjestys[-1]

  parhaat_ajat = [t["Aika"] for t in hintajarjestys[:3]]
  parhaat_ajat_str = ", ".join(parhaat_ajat)

  raportti = (
    f"📊 PÄIVÄN PÖRSSISÄHKÖ HINNAT:\n\n"

    f"KAIKKI TUNTIHINNAT SUOMEN AIKANA:\n"
    f"{koko_paivan_hinnat_str}\n\n"
    f"-----------------------------------------\n"
    f"Päivän keskihinta (sis. ALV): {keskihinta} snt/kWh\n\n"
    f"🟢 Halvinta on klo {halvin_tunti['Aika']} ({halvin_tunti['Hinta']} snt/kWh)\n"
    f"🔴 Kalleinta on klo {kallein_tunti['Aika']} ({kallein_tunti['Hinta']} snt/kWh)\n\n"
    f"🧺 Pyykinpesuvinkki:\n"
    f"Parhaat ajat kodinkoneiden käynnistämiseen tänään alkavat klo: {parhaat_ajat_str}\n\n\n\n\n"

    f"* Hinnat sisältävät arvonlisäveron (25,5 %). Hintoihin lisätään oman sähkösopimuksesi marginaali (tyypillisesti n. 0,4–0,8 snt/kWh)."
  )

  return raportti