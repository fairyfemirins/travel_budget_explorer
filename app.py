#!/usr/bin/env python3
"""
Travel Budget Explorer
----------------------
A Flask web app to find travel destinations within a budget.

Features:
- Input: Departure city, date range, budget.
- Output: Destinations with flight prices.
- Sorting: Price, continent, climate.

APIs:
- Skyscanner (RapidAPI)
- Kiwi (Tequila API)

Usage:
  python3 app.py
  Open http://localhost:5000
"""

import os
import sqlite3
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Database setup
DATABASE = 'travel.db'

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''
        CREATE TABLE IF NOT EXISTS cache (
            query_key TEXT PRIMARY KEY,
            results_json TEXT,
            timestamp DATETIME
        )
        ''')
        conn.commit()

# Mock API calls (replace with real APIs)
def fetch_flights(departure, date_from, date_to, budget):
    """Fetch flight offers from Skyscanner/Kiwi APIs."""
    # TODO: Replace with real API calls
    mock_data = [
        {"destination": "Paris", "price": 250, "continent": "Europe", "climate": "Temperate"},
        {"destination": "Tokyo", "price": 800, "continent": "Asia", "climate": "Temperate"},
        {"destination": "Bangkok", "price": 450, "continent": "Asia", "climate": "Tropical"},
        {"destination": "New York", "price": 150, "continent": "North America", "climate": "Temperate"},
    ]
    return [dest for dest in mock_data if dest["price"] <= budget]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search():
    departure = request.args.get('departure', '').strip()
    date_from = request.args.get('date_from')
    date_to = request.args.get('date_to')
    budget = float(request.args.get('budget', 1000))
    sort_by = request.args.get('sort_by', 'price')

    if not departure:
        return jsonify({'error': 'Departure city is required'}), 400

    # Query key for caching
    query_key = f"{departure}_{date_from}_{date_to}_{budget}"

    # Check cache
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT results_json FROM cache WHERE query_key = ?', (query_key,))
        cached = cursor.fetchone()
        if cached:
            results = eval(cached[0])
        else:
            results = fetch_flights(departure, date_from, date_to, budget)
            cursor.execute('''
            INSERT OR REPLACE INTO cache (query_key, results_json, timestamp)
            VALUES (?, ?, ?)
            ''', (query_key, str(results), datetime.now()))
            conn.commit()

    # Sort results
    if sort_by == 'continent':
        results.sort(key=lambda x: x['continent'])
    elif sort_by == 'climate':
        results.sort(key=lambda x: x['climate'])
    else:
        results.sort(key=lambda x: x['price'])

    return jsonify(results)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)