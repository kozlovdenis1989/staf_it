import argparse
import csv
import sys
from tabulate import tabulate
from reports.average_gdp import AverageGdpReport


REPORTS = {
    "average-gdp": AverageGdpReport
}



def main(args_list=None):
    parser = argparse.ArgumentParser(description="Macroeconomic Data Processor")
    parser.add_argument("--files", nargs="+", required=True, help="Path to CSV files")
    parser.add_argument("--report", required=True, choices=REPORTS.keys(), help="Report type")

    args = parser.parse_args(args_list)
    report_instance = REPORTS[args.report]()

    for file_path in args.files:
        try:
            with open(file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    report_instance.add_data(row)
        except FileNotFoundError:
            print(f"Error: File {file_path} not found.")
            sys.exit(1)

    table_data, headers = report_instance.generate()
    print(tabulate(table_data, headers=headers, tablefmt="psql", showindex="always"))

if __name__ == "__main__":
    main()