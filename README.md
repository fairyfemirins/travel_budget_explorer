# Travel Budget Explorer

A Flask web app to find travel destinations within a budget.

## Features
- Input: Departure city, date range, budget.
- Output: Destinations with flight prices.
- Sorting: Price, continent, climate.

## Tech Stack
- **Backend:** Python (Flask), SQLite (caching).
- **Frontend:** Bootstrap 5, vanilla JavaScript.
- **APIs:** Skyscanner (RapidAPI), Kiwi (Tequila API).

## Setup
```bash
cd ~/projects/travel_budget_explorer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # (flask, requests)
python3 app.py
```

## Usage
1. Open `http://localhost:5000`.
2. Enter departure city, date range, and budget.
3. Click **Search** to see destinations.

## Roadmap
- Integrate real flight APIs (Skyscanner/Kiwi).
- Add climate/continent filters.
- Deploy to Fly.io/Heroku.

## License
MIT