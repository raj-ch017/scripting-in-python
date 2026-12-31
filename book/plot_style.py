"""

The style of all the plots in this book. It is based on the xkcd style of matplotlib.

To use another font, put its files into the fonts folder, change the three constants
and run the notebooks again.

"""

import base64
import re
from io import BytesIO

import matplotlib.pyplot as plt
from fontTools import subset
from fontTools.ttLib import TTFont
from matplotlib import font_manager

FONT_NAME = "Comic Neue"
REGULAR_FILE = "fonts/ComicNeue-Regular.ttf"
BOLD_FILE = "fonts/ComicNeue-Bold.ttf"

def use_xkcd_style():
    """
    
    inputs:
      
      None.

    outputs:
      
      None. All the plots after this call look hand-drawn.
      
    """
    for font_file in (REGULAR_FILE, BOLD_FILE):
        font_manager.fontManager.addfont(font_file)
    
    plt.rcParams.update({
        "figure.dpi": 150,
        "figure.facecolor": "white",
        "font.size": 11,
        "font.weight": "bold",
        "axes.labelweight": "bold",
        "axes.linewidth": 1.5,
        # the second font is only for signs that the first one does not have
        "font.family": [FONT_NAME, "DejaVu Sans"],
        # size, length and randomness of the waves in the lines
        "path.sketch": (1, 100, 2)
    })

def use_font_in_svg(filename):
    """
    
    inputs:
      
      * filename - name of an SVG file from pygal

    outputs:
      
      None. Changes the font in the file and saves the letters that
      it needs inside the file, so that every browser can show them.
      
    """
    with open(filename, encoding="utf-8") as svg_file:
        svg = svg_file.read()
    
    font = TTFont(BOLD_FILE)
    subsetter = subset.Subsetter()
    subsetter.populate(text="".join(sorted(set(svg))))
    subsetter.subset(font)
    
    small_font = BytesIO()
    font.save(small_font)
    encoded_font = base64.b64encode(small_font.getvalue()).decode()
    
    font_face = "@font-face {{font-family: BookFont; src: url(data:font/ttf;base64,{});}}".format(encoded_font)
    svg = re.sub(r"font-family:[^;}]+", "font-family: BookFont, sans-serif", svg)
    svg = re.sub(r"(<style[^>]*>)", lambda match: match.group(1) + font_face, svg, count=1)
    
    with open(filename, "w", encoding="utf-8") as svg_file:
        svg_file.write(svg)
