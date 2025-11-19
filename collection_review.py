#!/usr/bin/env python3
import csv
from datetime import date
from dateutil import parser

INPUT_CSV = 'sample_items.csv'
OUTPUT_CSV = 'collection_review_output.csv'

def review_collection(input_path=INPUT_CSV, output_path=OUTPUT_CSV):
    today = date.today()
    results = []

    with open(input_path, newline='', encoding='utf-8') as f_in:
        reader = csv.DictReader(f_in)
        for row in reader:
            try:
                last_dt = parser.parse(row.get('last_change', '')).date()
            except Exception:
                last_dt = date(1970, 1, 1)

            age_days = (today - last_dt).days
            suggestion = 'review' if age_days >= 365 else 'keep'

            results.append({
                'item_id': row.get('item_id', ''),
                'label': row.get('label', ''),
                'last_change': row.get('last_change', ''),
                'age_days': str(age_days),
                'review_suggestion': suggestion,
            })

    with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
        fieldnames = ['item_id', 'label', 'last_change', 'age_days', 'review_suggestion']
        writer = csv.DictWriter(f_out, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


def main():
    review_collection()
    print(f'Wrote collection review CSV: {OUTPUT_CSV}')


if __name__ == '__main__':
    main()
