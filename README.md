# Coffee Rating Application

## Project Description
A web-based coffee voting application built using Python Flask and SQLite.

Users can vote for their favourite coffee, and the application updates and stores the vote count in a database.

## Features
- Displays six different coffees.
- Allows users to vote for their favourite coffee.
- Saves votes in an SQLite database.
- Updates vote counts after every click.
- Sorts coffees by vote count.
- Highlights the leading coffee.
- Returns a 404 error for unknown coffee IDs.
- Preserves votes after restarting the server.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure
- app.py
- requirements.txt
- README.md
- templates/index.html
- static/style.css
- coffee.db (created automatically)

## Setup Instructions

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   Windows:
   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Run the application:

   python app.py

7. Open your browser and visit:

   http://127.0.0.1:5000/

## API Endpoints

### GET /items
Returns all coffee items sorted by votes.

### POST /items/<id>/vote
Adds one vote to the selected coffee.

Returns 404 if the coffee item does not exist.

## Database
The application uses SQLite to store coffee names and vote counts.

The database is automatically created when the application starts.

## Author
Coffee Rating Application Project