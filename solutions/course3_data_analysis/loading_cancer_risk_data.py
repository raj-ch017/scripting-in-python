"""

Course 3, Practice Project: Loading Cancer-Risk Data

Write two functions that read and write CSV files using the csv module:

1. read_csv_file   - load a CSV file into a nested list of strings
2. write_csv_file  - write a nested list to a CSV file

They will be used on a table of the lifetime cancer risk from air toxics in
each county of the United States (Environmental Protection Agency, 2005).
The file has no header row. The columns used in this project are:

    A (0) - state, B (1) - county, C (2) - FIPS county code,
    E (4) - population, L (11) - lifetime cancer risk

"""

import csv
import os
import tempfile

def read_csv_file(file_name):
    """
    
    inputs:
      
      * file_name - path of the CSV file to read

    outputs:
      
      A nested list with one list per row of the file.
      Every entry is a string.
      
    """
    csv_table = []
    
    with open(file_name, newline="") as csv_file:
        csv_reader = csv.reader(csv_file)
        
        for row in csv_reader:
            csv_table.append(row)
    
    return csv_table

def write_csv_file(csv_table, file_name):
    """
    
    inputs:
      
      * csv_table - nested list with one list per row
      * file_name - path of the CSV file to write

    outputs:
      
      None. The table is saved as a comma-separated file.
      If the file already exists, it is replaced.
      
    """
    with open(file_name, "w", newline="") as csv_file:
        csv_writer = csv.writer(csv_file)
        
        for row in csv_table:
            csv_writer.writerow(row)

def print_table(table):
    """
    
    inputs:
      
      * table - nested list with one list per row

    outputs:
      
      None. Each row is printed on its own line.
      
    """
    for row in table:
        print(row)

if __name__ == "__main__":
    # a small made-up table, one entry has a comma in it
    sample_table = [["state", "county", "population"],
                    ["AA", "First County", "1200"],
                    ["BB", "Second, or Other, County", "350"]]
    
    # write the table to a temporary file, then read it back
    with tempfile.TemporaryDirectory() as temp_folder:
        sample_file = os.path.join(temp_folder, "sample.csv")
        write_csv_file(sample_table, sample_file)
        loaded_table = read_csv_file(sample_file)
    
    print_table(loaded_table)
    print(loaded_table == sample_table)
