"""

Course 4, Practice Project: Extracting Data from an SVG File

Write functions that find the center of each county on the USA map:

1. get_county_attributes      - the ID and path data of each shape in the SVG file
2. get_boundary_coordinates   - turn path data into a list of coordinates
3. compute_county_center      - the center of a county, from its boundary
4. process_county_attributes  - save the center of every county to a CSV file

The ID of each county is its five-digit FIPS code. The file also has two
shapes that are not counties, "State_Lines" and "separator".

"""

import csv
import os
from xml.dom import minidom

def get_county_attributes(svg_file_name):
    """
    
    inputs:
      
      * svg_file_name - path of the SVG file

    outputs:
      
      A list of tuples of two strings, the id and d attributes of
      each path in the file.
      
    """
    attribute_list = []
    
    with minidom.parse(svg_file_name) as svg_file:
        for path in svg_file.getElementsByTagName("path"):
            county_id = path.getAttribute("id")
            boundary_data = path.getAttribute("d")
            attribute_list.append((county_id, boundary_data))
    
    return attribute_list

def get_boundary_coordinates(boundary_data):
    """
    
    inputs:
      
      * boundary_data - path data as a string, such as "M 1.5,2 L 3,4 z"

    outputs:
      
      A list of coordinates, where each one is a tuple of two floats.
      The commands M, L and z are ignored.
      
    """
    for character in "MLz,":
        boundary_data = boundary_data.replace(character, " ")
    
    numbers = boundary_data.split()
    coordinates = []
    
    for idx in range(0, len(numbers), 2):
        x_pos = float(numbers[idx])
        y_pos = float(numbers[idx + 1])
        coordinates.append((x_pos, y_pos))
    
    return coordinates

def compute_county_center(boundary_coordinates):
    """
    
    inputs:
      
      * boundary_coordinates - list of coordinates of a closed polygon

    outputs:
      
      A tuple of two floats, the center of the polygon.
      If the polygon has no area, the average of its coordinates is
      returned instead.
      
    """
    num_points = len(boundary_coordinates)
    first_x, first_y = boundary_coordinates[0]
    
    double_area = 0
    x_sum = 0
    y_sum = 0
    
    # measure from the first point, to keep the numbers small and accurate
    for idx in range(num_points):
        x1 = boundary_coordinates[idx][0] - first_x
        y1 = boundary_coordinates[idx][1] - first_y
        x2 = boundary_coordinates[(idx + 1) % num_points][0] - first_x
        y2 = boundary_coordinates[(idx + 1) % num_points][1] - first_y
        
        cross_product = x1 * y2 - x2 * y1
        double_area += cross_product
        x_sum += (x1 + x2) * cross_product
        y_sum += (y1 + y2) * cross_product
    
    if (abs(double_area) < 1e-9):
        x_center = sum(point[0] for point in boundary_coordinates) / num_points
        y_center = sum(point[1] for point in boundary_coordinates) / num_points
        
    else:
        x_center = first_x + x_sum / (3 * double_area)
        y_center = first_y + y_sum / (3 * double_area)
    
    return (x_center, y_center)

def process_county_attributes(svg_file_name, csv_file_name):
    """
    
    inputs:
      
      * svg_file_name - path of the SVG file to read
      * csv_file_name - path of the CSV file to write

    outputs:
      
      None. The CSV file has one row for each shape, with its FIPS code
      and the horizontal and vertical coordinates of its center.
      
    """
    with open(csv_file_name, "w", newline="") as csv_file:
        csv_writer = csv.writer(csv_file)
        
        for county_id, boundary_data in get_county_attributes(svg_file_name):
            coordinates = get_boundary_coordinates(boundary_data)
            x_center, y_center = compute_county_center(coordinates)
            csv_writer.writerow([county_id, x_center, y_center])

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_folder = os.path.join(this_folder, "..", "..", "data")
    svg_map = os.path.join(data_folder, "USA_Counties_2014.svg")
    centers_file = os.path.join(data_folder, "USA_Counties_with_FIPS_and_centers.csv")
    
    process_county_attributes(svg_map, centers_file)
    print("Saved the county centers to", os.path.basename(centers_file))
