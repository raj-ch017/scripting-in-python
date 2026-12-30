"""

Course 4, Practice Project: Visualizing Cancer-Risk Data on the USA Map

Write three functions that draw the cancer risk of each county on the USA map:

1. compute_county_circle  - the size of a county's circle, from its population
2. create_riskmap         - a function that turns a cancer risk into a color
3. draw_cancer_risk_map   - draw the counties with the highest risk on the map

Bigger circles have more people. With the jet colormap, red is the highest
risk and blue is the lowest.

"""

import csv
import math
import os

import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import Normalize

# size of the SVG map that the county centers were measured on
MAP_WIDTH = 555

# lowest and highest cancer risk in the joined data
MIN_RISK = 8.6e-06
MAX_RISK = 1.5e-04

# circle area for each person, chosen by eye
AREA_PER_PERSON = 7e-05

# columns of the joined CSV file
POPULATION_COL = 3
RISK_COL = 4
X_COL = 5
Y_COL = 6

def compute_county_circle(county_population):
    """
    
    inputs:
      
      * county_population - population of the county, as a number

    outputs:
      
      The area of the county's circle, for the s option of scatter.
      
    """
    return AREA_PER_PERSON * county_population

def create_riskmap(colormap):
    """
    
    inputs:
      
      * colormap - a colormap from matplotlib.cm

    outputs:
      
      A function that takes a cancer risk and returns its color, as a
      tuple of red, green, blue and opacity values.
      The logarithm of the risk is used, to spread the colors out better.
      
    """
    risk_norm = Normalize(vmin=math.log(MIN_RISK), vmax=math.log(MAX_RISK))
    color_mapper = cm.ScalarMappable(norm=risk_norm, cmap=colormap)
    
    return lambda risk: color_mapper.to_rgba(math.log(risk))

def draw_cancer_risk_map(joined_csv_file_name, map_name, num_counties=None):
    """
    
    inputs:
      
      * joined_csv_file_name - path of the joined cancer-risk CSV file
      * map_name             - path of the PNG map
      * num_counties         - number of counties to draw, starting from the highest risk (all of them if left out)

    outputs:
      
      None. The map is shown in a plot, with a circle for each county.
      
    """
    with open(joined_csv_file_name, newline="") as csv_file:
        risk_table = list(csv.reader(csv_file))
    
    risk_table.sort(key=lambda row: float(row[RISK_COL]), reverse=True)
    
    if (num_counties is not None):
        risk_table = risk_table[:num_counties]
    
    map_image = plt.imread(map_name)
    scale = map_image.shape[1] / MAP_WIDTH
    risk_to_color = create_riskmap(cm.jet)
    
    x_values = []
    y_values = []
    sizes = []
    colors = []
    
    # go from low to high risk, so the highest risks are drawn on top
    for row in reversed(risk_table):
        x_values.append(float(row[X_COL]) * scale)
        y_values.append(float(row[Y_COL]) * scale)
        sizes.append(compute_county_circle(int(row[POPULATION_COL])))
        colors.append(risk_to_color(float(row[RISK_COL])))
    
    plt.figure(figsize=(12, 7.6))
    plt.imshow(map_image)
    plt.scatter(x_values, y_values, s=sizes, c=colors)
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_folder = os.path.join(this_folder, "..", "..", "data")
    joined_file = os.path.join(data_folder, "cancer_risk_joined.csv")
    
    # all counties, then the 20 with the highest risk
    draw_cancer_risk_map(joined_file, os.path.join(data_folder, "USA_Counties_1000x634.png"))
    draw_cancer_risk_map(joined_file, os.path.join(data_folder, "USA_Counties_555x352.png"), 20)
