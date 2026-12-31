<h1 align="center">Scripting in Python</h1>

Projects from [Introduction to Scripting in Python](https://www.coursera.org/specializations/introduction-scripting-in-python), a four-course specialization by Rice University on Coursera.

**Status:** complete

| Course | Projects | Notebook |
|:--|:--|:--|
| 1. Python Programming Essentials | Rock-paper-scissors-lizard-Spock, working with dates | [open](notebooks/course1_programming_essentials.ipynb) |
| 2. Python Data Representations | File differences | [open](notebooks/course2_data_representations.ipynb) |
| 3. Python Data Analysis | Cancer-risk data, CSV files, baseball statistics | [open](notebooks/course3_data_analysis.ipynb) |
| 4. Python Data Visualization | Cancer-risk map of the USA, GDP line plots, GDP world maps | [open](notebooks/course4_data_visualization.ipynb) |

![Map of the USA with a circle for each county, colored by cancer risk](images/cancer_risk_map.png)

*Estimated lifetime cancer risk from air toxics in each US county in 2005, from low (blue) to high (red). Bigger circles have more people.*

<h2 align="center">The Book</h2>

The projects of the course became a book. Every chapter takes one of them further, with newer data and more questions.

| Chapter | What it is about |
|:--|:--|
| [1. GDP Around the World](book/gdp.ipynb) | Rich and poor countries since 1960, two crises, and the Cold War |
| [2. Cancer Risk Across the USA](book/cancer_risk.ipynb) | What is in the air of more than 3,000 counties |
| [3. Baseball by the Numbers](book/baseball.ipynb) | How the game changed, the money, and the managers |
| [4. Dates and the Calendar](book/dates.ipynb) | The missing days of 1582, Friday the 13th, and birthdays |
| [5. Finding the Differences](book/file_differences.ipynb) | Comparing two texts, and two proteins |

To read it on your own computer, install Jupyter Book 2 and start it from the `book` folder:

```
pip install "jupyter-book>=2"
cd book
jupyter-book start
```

<h2 align="center">Folders</h2>

- `solutions/`: the code, with one folder for each course
- `notebooks/`: the projects running, with one notebook for each course
- `book/`: the chapters of the book, its style and its fonts
- `data/`: the files that the projects and the book use

<h2 align="center">How to run it</h2>

Install the packages for course 4, then open a notebook from the `notebooks` folder:

```
pip install matplotlib pygal pygal_maps_world
```

<h2 align="center">About the code</h2>

I took these courses in 2022. The dates and baseball projects are my original code. The others were lost, and I rebuilt them in 2026 with the help of AI.

<h2 align="center">Data</h2>

These are the sources of the course projects. Every chapter of the book ends with a list of its own sources.

- **Cancer risk:** US Environmental Protection Agency, 2005 National Air Toxics Assessment
- **GDP:** World Bank
- **Baseball:** Lahman Baseball Database
- **Map of US counties:** Wikimedia Commons
- **Country codes:** Open Knowledge

<h2 align="center">Credits</h2>

- **Style of the plots in the book:** inspired by [xkcd](https://xkcd.com), the webcomic by Randall Munroe, and made with the [xkcd style of Matplotlib](https://matplotlib.org/stable/gallery/showcase/xkcd.html)
- **Font:** [Comic Neue](https://github.com/crozynski/comicneue), by The Comic Neue Project Authors, under the SIL Open Font License
- **Logo:** I found this picture [on Pinterest](https://in.pinterest.com/pin/588775351322704777/) and do not know who made it. It includes the Python logo, a trademark of the Python Software Foundation. This book is not connected to the foundation.
