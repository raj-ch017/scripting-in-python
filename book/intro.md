# Scripting in Python

In 2022, I took [Introduction to Scripting in Python](https://www.coursera.org/specializations/introduction-scripting-in-python), a four-course series from Rice University on Coursera. Each course had small projects, such as counting the days between two dates or drawing a map of the world. They were made for learning Python, so they stopped once the code worked.

This book starts where the projects stopped. Every chapter takes one of them, adds newer, larger data, and asks the questions I wanted to ask back then.

## The Chapters

1. [GDP Around the World](gdp.ipynb): which countries are rich, how this changed since 1960, and what crises and the Cold War did to them.
2. [Cancer Risk Across the USA](cancer_risk.ipynb): what is in the air of more than 3,000 counties, and a mistake in the official data.
3. [Baseball by the Numbers](baseball.ipynb): 150 years of statistics, the money behind the teams, and why nobody hits .400 anymore.
4. [Dates and the Calendar](dates.ipynb): ten days that never happened, Friday the 13th, and when people are born.
5. [Finding the Differences](file_differences.ipynb): how to compare two texts, and why the same method works for proteins.

The chapters do not depend on each other, so you can start with any of them.

## What I Learned

I started this book to practice Python, but I learned the most from the topics themselves:

- **Always check the data first.** Even an official file can be wrong. In the cancer data, the populations of a few states were exactly twice what they should have been.
- **A fair comparison is harder than the calculation.** Prices change, baseball changes, and even the calendar changes. Two numbers from different times often cannot be compared directly.
- **The same idea can work in very different places.** The method that finds the edits in a text also finds the differences between two proteins.

The biggest discovery came while I was working on the GDP chapter: a field of study called **[Political Economy](https://en.wikipedia.org/wiki/Political_economy)**.

Governments are institutions responsible for leading their countries toward a better future. This is easier said than done, since doing so requires them to be mindful of many things: how to make money from the things produced in the country, and how to spend that money, not only to import materials that are not available in the country, but also with the country's future in mind. This means education, healthcare, technology, automobiles, public transportation, agriculture, and the military. Governments often make policies for these, and then showcase them as elections roll by.

It was fascinating for me to learn that there is a field of study where people look at the policies that were made and how they played out. It is an opportunity to learn how governments work, and whether their ideologies are reflected in the policies they make. And the point that drives it home is that running a country is difficult, and we have often seen governments fail. This field can help us study which decisions led to the unraveling of a country's government, and whether we can learn from them and predict how things will play out in the future.

## How to Read This Book

You do not have to know Python to follow the text and the plots. The code for most plots is hidden; clicking it opens it. Every chapter ends with what stood out to me and with the sources of all the data.

The original projects, the book's code, and the data are in the [GitHub repository](https://github.com/raj-ch017/scripting-in-python).
