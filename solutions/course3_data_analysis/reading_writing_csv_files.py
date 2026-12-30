"""

Course 3, Project: Reading and Writing CSV Files

Write four functions that read and write CSV files with a header row:

1. read_csv_fieldnames       - the field names, as a list
2. read_csv_as_list_dict     - the rows, as a list of dictionaries
3. read_csv_as_nested_dict   - the rows, as a dictionary of dictionaries
4. write_csv_from_list_dict  - write a list of dictionaries to a CSV file

The separator and quote characters are given as inputs, as they can differ
from one CSV file to another.

"""

import csv
import os
import tempfile

def read_csv_fieldnames(filename, separator, quote):
    """
    
    inputs:
      
      * filename  - name of the CSV file
      * separator - character that separates fields
      * quote     - character used to optionally quote fields

    outputs:
      
      A list of strings with the field names in the first row of the file.
      
    """
    with open(filename, newline="") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=separator, quotechar=quote)
        fieldnames = next(csv_reader)
    
    return fieldnames

def read_csv_as_list_dict(filename, separator, quote):
    """
    
    inputs:
      
      * filename  - name of the CSV file
      * separator - character that separates fields
      * quote     - character used to optionally quote fields

    outputs:
      
      A list of dictionaries, one for each row in the file.
      Each dictionary maps the field names to the values in that row.
      
    """
    table = []
    
    with open(filename, newline="") as csv_file:
        csv_reader = csv.DictReader(csv_file, delimiter=separator, quotechar=quote)
        
        for row in csv_reader:
            table.append(row)
    
    return table

def read_csv_as_nested_dict(filename, keyfield, separator, quote):
    """
    
    inputs:
      
      * filename  - name of the CSV file
      * keyfield  - field to use as the key for each row
      * separator - character that separates fields
      * quote     - character used to optionally quote fields

    outputs:
      
      A dictionary of dictionaries. The outer dictionary maps the value
      in keyfield to its row, and each inner dictionary maps the field
      names to the values in that row.
      If a key appears more than once, the last row with it is used.
      
    """
    table = {}
    
    for row in read_csv_as_list_dict(filename, separator, quote):
        row_key = row[keyfield]
        table[row_key] = row
    
    return table

def write_csv_from_list_dict(filename, table, fieldnames, separator, quote):
    """
    
    inputs:
      
      * filename   - name of the CSV file
      * table      - list of dictionaries containing the table to write
      * fieldnames - list of strings with the field names in order
      * separator  - character that separates fields
      * quote      - character used to quote fields

    outputs:
      
      None. The table is written to the file, starting with a header row.
      All non-numeric fields are quoted.
      
    """
    with open(filename, "w", newline="") as csv_file:
        csv_writer = csv.DictWriter(csv_file,
                                    fieldnames=fieldnames,
                                    delimiter=separator,
                                    quotechar=quote,
                                    quoting=csv.QUOTE_NONNUMERIC)
        csv_writer.writeheader()
        
        for row in table:
            csv_writer.writerow(row)

if __name__ == "__main__":
    # a small made-up table
    sample_fields = ["name", "city", "age"]
    sample_table = [{"name": "Asha", "city": "Rome, Italy", "age": 31},
                    {"name": "Ben", "city": "Kolkata", "age": 27}]
    
    # write the table to a temporary file, then read it back in each way
    with tempfile.TemporaryDirectory() as temp_folder:
        sample_file = os.path.join(temp_folder, "sample.csv")
        write_csv_from_list_dict(sample_file, sample_table, sample_fields, ",", '"')
        
        print(read_csv_fieldnames(sample_file, ",", '"'))
        print(read_csv_as_list_dict(sample_file, ",", '"'))
        print(read_csv_as_nested_dict(sample_file, "name", ",", '"'))
