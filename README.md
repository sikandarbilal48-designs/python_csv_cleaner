# Python CSV Cleaner

Cleans messy CSV files using pandas.

## What it does
- Removes empty rows and duplicates
- Trims spaces and fixes capitalization of names and cities
- Lowercases emails and removes invalid ones
- Converts ages to numbers (invalid values become empty)

## How to run
pip install pandas
python csv_cleaner.py
Then enter the path to your CSV file. A cleaned copy is saved as filename_clean.csv.
