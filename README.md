# Scripting in Python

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

## Folders

- `solutions/`: the code, with one folder for each course
- `notebooks/`: the projects running, with one notebook for each course
- `data/`: the files that the projects use

## How to run it

Install the packages for course 4, then open a notebook from the `notebooks` folder:

```
pip install matplotlib pygal pygal_maps_world
```

## About the code

I took these courses in 2022. The dates and baseball projects are my original code. The others were lost, and I rebuilt them in 2026 with the help of AI.

## Data

- **Cancer risk:** US Environmental Protection Agency, 2005 National Air Toxics Assessment
- **GDP:** World Bank
- **Baseball:** Lahman Baseball Database
- **Map of US counties:** Wikimedia Commons
- **Country codes:** Open Knowledge
