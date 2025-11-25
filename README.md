# Trello JSON to CSV Converter

A Python script that converts Trello board JSON exports into structured CSV files for easy analysis and reporting.

## Features

- Converts Trello board JSON exports to CSV format
- Filters for non-archived cards only
- Includes comprehensive card information:
  - Card ID, Name, and Description
  - List Name
  - Assigned Members
  - Labels
  - Due Dates
  - Last Activity Date
  - Short URL
- Sorted output by List Name and Date Last Activity
- Handles date parsing and formatting

## Requirements

- Python 3.x
- pandas
- dateutil

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd Trello-json-to-csv
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

3. Install dependencies:
```bash
pip install pandas python-dateutil
```

## Usage

1. Export your Trello board as JSON:
   - Open your Trello board
   - Go to Menu → More → Print and Export → Export as JSON
   - Save the JSON file to the project directory

2. Edit `main.py` to configure your input and output files:
```python
INPUT_FILE_NAME = 'your-trello-export.json'
OUTPUT_FILE_NAME = 'output.csv'
```

3. Run the script:
```bash
python main.py
```

4. Find your CSV output in the project directory

## Output Format

The generated CSV includes the following columns:
- **Card ID**: Unique identifier for the card
- **List Name**: Name of the list the card belongs to
- **Card Name**: Title of the card
- **Description (Full)**: Complete card description
- **Members**: Comma-separated list of assigned members
- **Labels**: Comma-separated list of card labels
- **Date Last Activity**: Last modification date
- **Date Due**: Due date (if set)
- **Is Archived**: Archive status (always False in filtered output)
- **Short URL**: Direct link to the card

## Notes

- Only non-archived cards are included in the output
- No date filtering is applied; all non-archived cards from the board's history are included
- Dates are parsed and sorted for easy chronological analysis

## License

This project is open source and available under the MIT License.
