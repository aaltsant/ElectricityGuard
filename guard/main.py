import os
from src.api import hae_sahkon_hinnat
from src.analyzer import analysoi_hinnat
from src.mailer import laheta_raportti

def main():

  print("1. Haetaan hintoja...")
  raaka_data = hae_sahkon_hinnat()

  if raaka_data:
    print("2. Data haettu onnistuneesti. Analysoidaan...\n")
    paivan_raportti = analysoi_hinnat(raaka_data)

    # Tulostetaan valmis analyysi konsoliin
    print(paivan_raportti)

    print("\n3. Lähetetään sähköposti...")
    laheta_raportti(paivan_raportti)
  else:
    print("Datan haku epäonnistui.")


if __name__ == "__main__":
  main()