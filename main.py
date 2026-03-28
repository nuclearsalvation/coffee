import argparse
import csv
import extract
from tabulate import tabulate

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='*')
    parser.add_argument('--report', nargs='*', choices=['median-coffee'])
    rows = []
    args = parser.parse_args()
    for item in args.files:
        try:
            with open(item, encoding='utf-8') as file:
                spamreader = csv.DictReader(file)
                for row in spamreader:
                    rows.append(row)
        except FileNotFoundError:
            print('no file')
    if 'median-coffee' in args.report and rows != []:
        extracted = extract.extract_median_coffee(rows)
        print(tabulate(extract.median_coffee_list(extracted), headers=['student', 'median_coffee'],tablefmt='grid'))
        
if __name__ == '__main__':
    main()