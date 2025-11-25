import json
import pandas as pd
import os
from datetime import datetime

# --- Configuration ---
# IMPORTANT: Replace 'hNqhZ1Rp - work.json' with the exact name of your Trello JSON file
INPUT_FILE_NAME = 'input.json'
# Output file name
OUTPUT_FILE_NAME = 'trello_tasks_all_done_MMYY.csv' 


def convert_trello_json_to_csv(input_json_path, output_csv_path):
    """
    Loads a Trello board JSON export, filters ONLY for non-archived cards 
    across ALL lists and dates, flattens the data, and saves the results 
    to a structured CSV.
    """
    if not os.path.exists(input_json_path):
        print(f"Error: Input file not found at '{input_json_path}'")
        print("Please ensure the JSON file is in the same directory as this script.")
        return

    print(f"Loading data from {input_json_path}...")
    try:
        with open(input_json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
        return

    # 1. Create Lookup Maps for Lists and Members
    list_map = {lst['id']: lst['name'] for lst in data.get('lists', [])}
    member_map = {mem['id']: mem.get('fullName', mem.get('username', 'Unknown Member')) for mem in data.get('members', [])}
    
    cards = data.get('cards', [])
    if not cards:
        print("Warning: No cards found in the JSON file. Output file will be empty.")
        return

    # Print the filter parameters
    print(f"Total cards found: {len(cards)}")
    print("Applying filters:")
    print(f"- Must NOT be archived ('Is Archived' = False)")
    print(f"- NO date filtering applied (full history included)")
    
    # 2. Process and Flatten Card Data
    card_data_list = []
    
    for card in cards:
        is_archived = card.get('closed', False)
        
        # --- ARCHIVE FILTER ---
        if is_archived:
            continue
            
        # Card passes the archive filter, proceed to extract data
        
        # Resolve List Name
        list_name = list_map.get(card.get('idList'), 'Unknown List')

        # Resolve Member Names (Joined by comma)
        member_ids = card.get('idMembers', [])
        member_names = [member_map.get(mid, 'Unknown') for mid in member_ids]
        
        # Resolve Label Names (Joined by comma)
        label_names = [label['name'] for label in card.get('labels', []) if label.get('name')]
        
        # Construct the structured record
        record = {
            'Card ID': card.get('id'),
            'List Name': list_name,
            'Card Name': card.get('name'),
            'Description (Full)': card.get('desc'),
            'Members': ', '.join(member_names),
            'Labels': ', '.join(label_names),
            'Date Last Activity': card.get('dateLastActivity'), 
            'Date Due': card.get('due'),
            'Is Archived': is_archived, # Will be False due to filtering
            'Short URL': card.get('shortUrl'),
        }
        card_data_list.append(record)

    # 3. Create DataFrame and Export to CSV
    df = pd.DataFrame(card_data_list)
    
    # Optional: Convert date strings to datetime objects for sorting/filtering
    df['Date Last Activity'] = pd.to_datetime(df['Date Last Activity'], errors='coerce')
    df['Date Due'] = pd.to_datetime(df['Date Due'], errors='coerce')

    # Sort data by list name and then by date last activity
    df = df.sort_values(by=['List Name', 'Date Last Activity'], ascending=[True, False])

    df.to_csv(output_csv_path, index=False, encoding='utf-8')
    
    print(f"\nSuccess! Filtered data exported to: {output_csv_path}")
    print(f"Total non-archived cards exported: {len(card_data_list)}")


if __name__ == "__main__":
    # Note: Make sure the JSON file name matches the INPUT_FILE_NAME variable above!
    convert_trello_json_to_csv(INPUT_FILE_NAME, OUTPUT_FILE_NAME)