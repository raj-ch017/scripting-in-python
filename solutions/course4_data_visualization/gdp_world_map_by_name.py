"""

Course 4, Project: Plotting GDP Data on a World Map - Part 1

Write three functions that draw the GDP of each country on a world map, by
matching the country names in Pygal with those in the World Bank data:

1. reconcile_countries_by_name  - match the two sets of country names
2. build_map_dict_by_name       - the GDP of each country in one year
3. render_world_map             - save the world map as an SVG image

The names do not always agree, so some countries are left out here. Part 2
fixes this by matching country codes instead.

"""

import math
import os

from pygal_maps_world.maps import COUNTRIES, World

from plotting_gdp_data import read_csv_as_nested_dict, format_gdp

def reconcile_countries_by_name(plot_countries, gdp_countries):
    """
    
    inputs:
      
      * plot_countries - dictionary that maps plot library country codes to country names
      * gdp_countries  - dictionary whose keys are the country names used in the GDP data

    outputs:
      
      A tuple containing a dictionary and a set.
      The dictionary maps country codes from plot_countries to country
      names that are also in gdp_countries.
      The set contains the country codes that were not found.
      
    """
    found_countries = {}
    missing_codes = set()
    
    for code, name in plot_countries.items():
        if (name in gdp_countries):
            found_countries[code] = name
            
        else:
            missing_codes.add(code)
    
    return (found_countries, missing_codes)

def build_map_dict_by_name(gdpinfo, plot_countries, year):
    """
    
    inputs:
      
      * gdpinfo        - GDP data information dictionary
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
    gdp_table = read_csv_as_nested_dict(gdpinfo["gdpfile"], gdpinfo["country_name"],
                                        gdpinfo["separator"], gdpinfo["quote"])
    found_countries, missing_codes = reconcile_countries_by_name(plot_countries, gdp_table)
    
    map_dict = {}
    no_data_codes = set()
    
    for code, name in found_countries.items():
        gdp = gdp_table[name].get(year, "")
        
        if (gdp == ""):
            no_data_codes.add(code)
            
        else:
            map_dict[code] = math.log10(float(gdp))
    
    return (map_dict, missing_codes, no_data_codes)

def render_world_map(gdpinfo, plot_countries, year, map_file):
    """
    
    inputs:
      
      * gdpinfo        - GDP data information dictionary
      * plot_countries - dictionary that maps plot library country codes to country names
      * year           - year to use, as a string
      * map_file       - name of the output file

    outputs:
      
      None. A world map of the GDP in the given year is saved to map_file
      as an SVG image.
      
    """
    map_dict, missing_codes, no_data_codes = build_map_dict_by_name(gdpinfo, plot_countries, year)
    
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
    
    map_name = os.path.join(this_folder, "gdp_world_map_by_name_2010.svg")
    render_world_map(gdp_info, COUNTRIES, "2010", map_name)
    print("Saved the map to", os.path.basename(map_name))
