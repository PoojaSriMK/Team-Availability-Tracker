# Team Availability Tracker

A simple web app to track team members' availability status.

## Features
- View all team members with their role and availability status
- Toggle availability with a single click
- Available members show in green cards, unavailable members show in grey cards
- Live count of available members at the top
- Updates only after server confirmation, reverts on failure
- Mobile responsive design

## API Endpoints
- GET /members - Get all team members
- PATCH /members/<id> - Update availability status of a member

## Setup
pip install -r requirements.txt

## Run
python app.py

Open in browser: http://127.0.0.1:5000

## Tech Stack
- Python Flask
- SQLite
- HTML, CSS, JavaScript
