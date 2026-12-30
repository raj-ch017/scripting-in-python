"""

Course 4, Project: Plotting GDP Data on a World Map - Part 2

Write four functions that draw the GDP of each country on a world map, by
matching country codes instead of country names:

1. build_country_code_converter  - map two-letter codes to three-letter codes
2. reconcile_countries_by_code   - match the Pygal countries with the World Bank data
3. build_map_dict_by_code        - the GDP of each country in one year
4. render_world_map              - save the world map as an SVG image

Pygal uses two-letter codes, such as "vn", and the World Bank uses three-letter
codes, such as "VNM". A separate file lists both codes for each country. Codes
are compared without looking at upper or lower case.

"""

import math
import os

from pygal_maps_world.maps import COUNTRIES, World

from plotting_gdp_data import read_csv_as_nested_dict, format_gdp

def build_country_code_converter(codeinfo):
    """
    
    inputs:
      
      * codeinfo - country code information dictionary

    outputs:
      
      A dictionary that maps plot library country codes to World Bank
      country codes, as they are written in the code file.
      
    """
    code_table = read_csv_as_nested_dict(codeinfo["codefile"], codeinfo["plot_codes"],
                                         codeinfo["separator"], codeinfo["quote"])
    code_converter = {}
    
    for plot_code, row in code_table.items():
        code_converter[plot_code] = row[codeinfo["data_codes"]]
    
    return code_converter

def reconcile_countries_by_code(codeinfo, plot_countries, gdp_countries):
    """
    
    inputs:
      
      * codeinfo       - country code information dictionary
      * plot_countries - dictionary that maps plot library country codes to country names
      * gdp_countries  - dictionary whose keys are the country codes used in the GDP data

    outputs:
      
      A tuple containing a dictionary and a set.
      The dictionary maps country codes from plot_countries to the codes
      of the same countries in gdp_countries.
      The set contains the country codes that were not found.
      All codes keep the case they have in plot_countries and
      gdp_countries.
      
    """
    # upper case versions of the codes, so that case does not matter
    upper_converter = {}
    
    for plot_code, data_code in build_country_code_converter(codeinfo).items():
        upper_converter[plot_code.upper()] = data_code.upper()
    
    upper_gdp_codes = {}
    
    for gdp_code in gdp_countries:
        upper_gdp_codes[gdp_code.upper()] = gdp_code
    
    found_countries = {}
    missing_codes = set()
    
    for plot_code in plot_countries:
        data_code = upper_converter.get(plot_code.upper())
        
        if (data_code in upper_gdp_codes):
            found_countries[plot_code] = upper_gdp_codes[data_code]
            
        else:
            missing_codes.add(plot_code)
    
    return (found_countries, missing_codes)

def build_map_dict_by_code(gdpinfo, codeinfo, plot_countries, year):
    """
    
    inputs:
      
      * gdpinfo        - GDP data information dictionary
      * codeinfo       - country code information dictionary
      * plot_countries - dictionary that maps plot library country codes to country names
      * year           - year to use, as a string

    outputs:
      
      A tuple containing a dictionary and two sets.
      The dictionary maps country codes to the log (base 10) of the
      country's GDP in the given year.
      The first set contains the country codes that were not found in
      the GDP data.
      The second set contains the country codes that were found, but
      have no GDP for the given year.
      
    """
    gdp_table = read_csv_as_nested_dict(gdpinfo["gdpfile"], gdpinfo["country_code"],
                                        gdpinfo["separator"], gdpinfo["quote"])
    found_countries, missing_codes = reconcile_countries_by_code(codeinfo, plot_countries, gdp_table)
    
    map_dict = {}
    no_data_codes = set()
    
    for plot_code, gdp_code in found_countries.items():
        gdp = gdp_table[gdp_code].get(year, "")
        
        if (gdp == ""):
            no_data_codes.add(plot_code)
            
        else:
            map_dict[plot_code] = math.log10(float(gdp))
    
    return (map_dict, missing_codes, no_data_codes)

def render_world_map(gdpinfo, codeinfo, plot_countries, year, map_file):
    """
    
    inputs:
      
      * gdpinfo        - GDP data information dictionary
      * codeinfo       - country code information dictionary
      * plot_countries - dictionary that maps plot library country codes to country names
      * year           - year to use, as a string
      * map_file       - name of the output file

    outputs:
      
      None. A world map of the GDP in the given year is saved to map_file
      as an SVG image.
      
    """
    map_dict, missing_codes, no_data_codes = build_map_dict_by_code(gdpinfo, codeinfo, plot_countries, year)
    
    world_map = World()
    world_map.title = "GDP by country in {} (log scale)".format(year)
    
    # each formatter gets a (code, value) pair, and makes the text shown under the mouse
    world_map.add("GDP for {}".format(year), map_dict,
                  formatter=lambda pair: "{}: {}".format(plot_countries[pair[0]], format_gdp(10 ** pair[1])))
    world_map.add("Not in GDP data", sorted(missing_codes),
                  formatter=lambda pair: plot_countries[pair[0]])
    world_map.add("No GDP for {}".format(year), sorted(no_data_codes),
                  formatter=lambda pair: plot_countries[pair[0]])
    
    world_map.render_to_file(map_file)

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
    
    code_info = {
        "codefile": os.path.join(data_folder, "isp_country_codes.csv"),
        "separator": ",",
        "quote": '"',
        "plot_codes": "ISO3166-1-Alpha-2",
        "data_codes": "ISO3166-1-Alpha-3"
    }
    
    map_name = os.path.join(this_folder, "gdp_world_map_by_code_2010.svg")
    render_world_map(gdp_info, code_info, COUNTRIES, "2010", map_name)
    print("Saved the map to", os.path.basename(map_name))
