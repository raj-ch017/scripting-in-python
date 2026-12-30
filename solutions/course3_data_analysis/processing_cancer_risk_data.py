"""

Course 3, Practice Project: Processing Cancer-Risk Data

Write two functions that work on a table stored as a nested list:

1. select_columns  - make a new table with only the chosen columns
2. sort_by_column  - sort the rows by a column of numbers, largest first

They are used here to list the counties with the highest lifetime cancer
risk from air toxics. The table is loaded with read_csv_file, from
loading_cancer_risk_data.py.

"""

import os

from loading_cancer_risk_data import read_csv_file, print_table

def select_columns(my_table, col_indices):
    """
    
    inputs:
      
      * my_table    - nested list with one list per row
      * col_indices - list of integers, the columns to keep

    outputs:
      
      A new nested list with only the chosen columns, in the order
      given by col_indices. my_table is not changed.
      
    """
    new_table = []
    
    for row in my_table:
        new_row = []
        
        for col_idx in col_indices:
            new_row.append(row[col_idx])
        
        new_table.append(new_row)
    
    return new_table

def sort_by_column(my_table, col_idx):
    """
    
    inputs:
      
      * my_table - nested list with one list per row
      * col_idx  - integer, the column to sort by

    outputs:
      
      None. The rows of my_table are put in descending order of the
      chosen column, with its entries read as numbers.
      
    """
    my_table.sort(key=lambda row: float(row[col_idx]), reverse=True)

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_file = os.path.join(this_folder, "..", "..", "data", "cancer_risk05_v4_county.csv")
    
    # keep the state, county, FIPS code, population and cancer risk
    risk_table = select_columns(read_csv_file(data_file), [0, 1, 2, 4, 11])
    
    # leave out the rows with national and state totals
    county_table = []
    
    for row in risk_table:
        if (row[1] not in ("Nationwide", "Statewide")):
            county_table.append(row)
    
    sort_by_column(county_table, 4)
    
    print(len(county_table), "counties")
    print_table(county_table[:10])
