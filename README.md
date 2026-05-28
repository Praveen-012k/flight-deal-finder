# Flight Deal Finder ✈️

An automated flight deal finder that monitors prices from London to multiple 
destinations and sends an SMS alert via Twilio when a cheap flight is found.

## How it works
- Fetches destination cities and lowest prices from Google Sheets via Sheety API
- Gets IATA codes for each city using Airlabs API
- Searches for flights using SerpAPI (Google Flights)
- Sends an SMS notification via Twilio when a cheaper flight is found

## Technologies Used
- Python
- SerpAPI (Google Flights)
- Airlabs API (IATA codes)
- Sheety API (Google Sheets)
- Twilio (SMS notifications)
- python-dotenv

## Setup
1. Clone the repo
2. Create a `.env` file with your API keys
3. Run `main.py`
