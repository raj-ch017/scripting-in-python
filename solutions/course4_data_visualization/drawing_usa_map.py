"""

Course 4, Practice Project: Drawing a USA Map in matplotlib

Write two functions that work with a PNG map of the counties of the USA:

1. draw_usa_map        - draw the map
2. draw_points_on_map  - draw the map with scatter points on top of it

The map comes in two sizes. The points are given in the coordinates of the
smaller one (555 x 352), and are scaled to fit whichever map is drawn.
The origin (0, 0) is the top left corner, and y increases downwards.

"""

import os

import matplotlib.pyplot as plt

# width of the smaller map, in pixels
BASE_WIDTH = 555

def draw_usa_map(map_file):
    """
    
    inputs:
      
      * map_file - path of the PNG map

    outputs:
      
      None. The map is shown in a plot.
      
    """
    draw_points_on_map(map_file, [])

def draw_points_on_map(map_file, points):
    """
    
    inputs:
      
      * map_file - path of the PNG map
      * points   - list of tuples (x, y, size, color), with x and y in the coordinates of the 555 x 352 map

    outputs:
      
      None. The map is shown in a plot, with the points on top of it.
      
    """
    map_image = plt.imread(map_file)
    map_width = map_image.shape[1]
    scale = map_width / BASE_WIDTH
    
    plt.figure(figsize=(10, 6.5))
    plt.imshow(map_image)
    
    for x_pos, y_pos, size, color in points:
        plt.scatter(x_pos * scale, y_pos * scale, s=size, c=color)
    
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    # the data folder is at the top of the repository
    this_folder = os.path.dirname(os.path.abspath(__file__))
    data_folder = os.path.join(this_folder, "..", "..", "data")
    small_map = os.path.join(data_folder, "USA_Counties_555x352.png")
    large_map = os.path.join(data_folder, "USA_Counties_1000x634.png")
    
    # points with different positions, sizes and colors
    sample_points = [(100, 100, 20, "red"),
                     (277, 176, 80, "blue"),
                     (450, 150, 200, "green")]
    
    draw_usa_map(small_map)
    draw_points_on_map(small_map, sample_points)
    draw_points_on_map(large_map, sample_points)
