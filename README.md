# ElectricityGuard

An automated Python tool that fetches daily Finnish spot electricity prices (Nord Pool, incl. 25.5% VAT), identifies the cheapest and most expensive hours of the day, and sends an automated email digest with optimal appliance timing recommendations.

## Features

- **Real-Time Spot Price Fetching:** Retrieves hourly electricity prices for Finland in local time (`Europe/Helsinki`).
- **Peak & Off-Peak Detection:** Highlights the cheapest and most expensive hours of the day.
- **Smart Appliance Tips:** Recommends the best consecutive hours to run high-consumption appliances (such as washing machines or dishwashers).
- **Automated Email Alerts:** Delivers daily price reports via SMTP to a customizable list of recipients.

## Tech Stack

- **Language:** Python 3.10+
- **Libraries:** `smtplib`, `zoneinfo`, `python-dotenv`, `requests`

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/aaltsant/ElectricityGuard.git
cd ElectricityGuard
```

### 2. Set up a virtual environment and install dependencies

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
