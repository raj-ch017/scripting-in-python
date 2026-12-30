"""

Course 4, Practice Project: Reconciling Cancer-Risk Data with the USA Map

Write two functions that join the cancer risk of each county to its position
on the USA map, using the FIPS code that both files share:

1. make_dict        - turn a table into a dictionary, with one column as the key
2. merge_csv_files  - join the two CSV files, and report the codes that do not match

The joined file has one row per county, with the state, county, FIPS code,
population, cancer risk, and the horizontal and vertical coordinates of the
county center.

"""

import csv
import os

# column of the FIPS code in each file
CANCER_FIPS_COL = 2
CENTER_FIPS_COL = 0

def read_csv_file(file_name):
    """
    
    inputs:
      
      * file_name - path of the CSV file to read

    outputs:
      
      A nested list with one list per row of the file.
      Every entry is a string.
      
    """
    with open(file_name, newline="") as csv_file:
        csv_table = list(csv.reader(csv_file))
    
    return csv_table

def write_csv_file(csv_table, file_name):
    """
    
    inputs:
      
      * csv_table - nested list with one list per row
      * file_name - path of the CSV file to write

    outputs:
      
      None. The table is saved as a comma-separated file.
      
    """
    with open(file_name, "w", newline="") as csv_file:
        csv.writer(csv_file).writerows(csv_table)

def make_dict(table, key_col):
    """
    
    inputs:
      
      * table   - nested list with one list per row
      * key_col - integer, the column to use as the key

    outputs:
      
      A dictionary that maps the entry in key_col to the rest of its row.
      The table is not changed.
      
    """
    table_dict = {}
    
    for row in table:
        row_key = row[key_col]
        table_dict[row_key] = row[:key_col] + row[key_col + 1:]
    
    return table_dict

def merge_csv_files(cancer_csv_file, center_csv_file, joined_csv_file):
    """
    
    inputs:
      
      * cancer_csv_file - path of the trimmed cancer-risk CSV file
      * center_csv_file - path of the county center CSV file
      * joined_csv_file - path of the CSV file to write

    outputs:
      
      None. The rows with a FIPS code in both files are joined and saved.
      The codes that are in only one of the files are printed.
      
    """
    cancer_table = read_csv_file(cancer_csv_file)
    center_dict = make_dict(read_csv_file(center_csv_file), CENTER_FIPS_COL)
    
    joined_table = []
    cancer_codes = set()
    only_in_cancer = []
    only_in_center = []
    
    for row in cancer_table:
        fips_code = row[CANCER_FIPS_COL]
        cancer_codes.add(fips_code)
        
        if (fips_code in center_dict):
            joined_table.append(row + center_dict[fips_code])
            
        else:
            only_in_cancer.append(fips_code)
    
    for fips_code in center_dict:
        if (fips_code not in cancer_codes):
            only_in_center.append(fips_code)
    
    write_csv_file(joined_table, joined_csv_file)
    
    print("Rows joined:", len(joined_table))
    print("Codes only in the cancer-risk file:", len(only_in_cancer))
    print(only_in_cancer)
    print("Codes only in the county center file:", len(only_in_center))
    print(only_in_center)

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_folder = os.path.join(this_folder, "..", "..", "data")
    
    merge_csv_files(os.path.join(data_folder, "cancer_risk_trimmed.csv"),
                    os.path.join(data_folder, "USA_Counties_with_FIPS_and_centers.csv"),
                    os.path.join(data_folder, "cancer_risk_joined.csv"))
