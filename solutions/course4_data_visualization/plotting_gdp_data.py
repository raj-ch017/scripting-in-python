"""

Course 4, Project: Creating Line Plots of GDP Data

Write four functions that plot the yearly GDP of chosen countries, using data
from the World Bank:

1. read_csv_as_nested_dict  - the rows of a CSV file, as a dictionary of dictionaries
2. build_plot_values        - one country's GDP, as a list of (year, GDP) tuples
3. build_plot_dict          - the plot values of several countries
4. render_xy_plot           - save the plot as an SVG image

The gdpinfo dictionary holds the file name, the separator and quote characters,
the range of years and the column names, so none of them are written inside
the functions.

"""

import csv
import os

import pygal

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
    
    with open(filename, newline="") as csv_file:
        csv_reader = csv.DictReader(csv_file, delimiter=separator, quotechar=quote)
        
        for row in csv_reader:
            row_key = row[keyfield]
            table[row_key] = row
    
    return table

def build_plot_values(gdpinfo, gdpdata):
    """
    
    inputs:
      
      * gdpinfo - GDP data information dictionary
      * gdpdata - a single country's GDP, as a dictionary that maps years to GDP values, all of them strings

    outputs:
      
      A list of tuples of the form (year, GDP), in order of year, for the
      years between "min_year" and "max_year" in gdpinfo, inclusive.
      Each year is an integer and each GDP is a float.
      Years with no data are left out.
      
    """
    plot_values = []
    
    for year in range(int(gdpinfo["min_year"]), int(gdpinfo["max_year"]) + 1):
        gdp = gdpdata.get(str(year), "")
        
        if (gdp != ""):
            plot_values.append((year, float(gdp)))
    
    return plot_values

def build_plot_dict(gdpinfo, country_list):
    """
    
    inputs:
      
      * gdpinfo      - GDP data information dictionary
      * country_list - list of strings that are country names

    outputs:
      
      A dictionary that maps each country name in country_list to its
      list of plot values.
      Countries that are not in the CSV file get an empty list.
      
    """
    gdp_table = read_csv_as_nested_dict(gdpinfo["gdpfile"], gdpinfo["country_name"],
                                        gdpinfo["separator"], gdpinfo["quote"])
    plot_dict = {}
    
    for country in country_list:
        country_data = gdp_table.get(country, {})
        plot_dict[country] = build_plot_values(gdpinfo, country_data)
    
    return plot_dict

def render_xy_plot(gdpinfo, country_list, plot_file):
    """
    
    inputs:
      
      * gdpinfo      - GDP data information dictionary
      * country_list - list of strings that are country names
      * plot_file    - name of the output plot file

    outputs:
      
      None. An SVG image with a line of yearly GDP for each country in
      country_list is saved to plot_file.
      
    """
    plot_dict = build_plot_dict(gdpinfo, country_list)
    
    xy_plot = pygal.XY(show_dots=False)
    xy_plot.title = "GDP by country, {} to {}".format(gdpinfo["min_year"], gdpinfo["max_year"])
    xy_plot.x_title = "Year"
    xy_plot.y_title = "GDP in current US dollars"
    
    # show years as whole numbers, and GDP in trillions, billions or millions
    xy_plot.x_value_formatter = lambda year: str(round(year))
    xy_plot.value_formatter = format_gdp
    
    for country in country_list:
        xy_plot.add(country, plot_dict[country])
    
    xy_plot.render_to_file(plot_file)

def format_gdp(gdp):
    """
    
    inputs:
      
      * gdp - GDP in US dollars, as a number

    outputs:
      
      A short string for the plot, such as "2.5 trillion".
      
    """
    if (gdp >= 1e12):
        return "{:.1f} trillion".format(gdp / 1e12)
        
    elif (gdp >= 1e9):
        return "{:.1f} billion".format(gdp / 1e9)
        
    else:
        return "{:.1f} million".format(gdp / 1e6)

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_folder = os.path.join(this_folder, "..", "..", "data")
    
    gdp_info = {
        "gdpfile": os.path.join(data_folder, "isp_gdp.csv"),
        "separator": ",",
        "quote": '"',
        "min_year": 1960,
        "max_year": 2015,
        "country_name": "Country Name",
        "country_code": "Country Code"
    }
    
    plot_name = os.path.join(this_folder, "gdp_line_plot.svg")
    render_xy_plot(gdp_info, ["India", "Italy", "United Kingdom"], plot_name)
    print("Saved the plot to", os.path.basename(plot_name))
