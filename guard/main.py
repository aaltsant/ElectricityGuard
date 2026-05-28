import os
from src.api import hae_sahkon_hinnat
from src.analyzer import analysoi_hinnat
from dotenv import load_dotenv

def main():
  # Ladataan .env-tiedoston sisältö
  load_dotenv()

  print("1. Haetaan hintoja Fingridistä...")
  raaka_data = hae_sahkon_hinnat()

  if raaka_data:
    print("2. Data haettu onnistuneesti. Analysoidaan...\n")
    paivan_raportti = analysoi_hinnat(raaka_data)

    # Tulostetaan valmis analyysi konsoliin
    print(paivan_raportti)
  else:
    print("Datan haku epäonnistui.")

if __name__ == "__main__":
  main()