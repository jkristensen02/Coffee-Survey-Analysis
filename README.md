# coffee
This project analyzes survey data to explore the relationship between various demographic, behavioral, and preference variables and cafe-going behavior.
It uses chi-square tests to determine whether statistically significant relationships exist between independent variables (e.g., age group, coffee roast preference) and whether a respondent typically drinks coffee at a cafe.

## Dataset
The analysis uses a CSV file named 'cleaner_coffee.csv'

This file contains all survey questions that are necessary to define the target demographic and discover coffee preferences. Certain questions that were skewed or did not represent the population well were removed for clarity. Some questions are split into multiple True/False columns due to some respondents choosing multiple answers. The file also excludes any responses where participants did not answer "Where do you typically drink coffee?", as this is the primary dependent variable for the analysis.

## Libraries
This code requires Python 3.8+ and the following libraries:
- pandas
- numpy
- scipy
- matplotlib
- seaborn

## How to Run 
To print the contingency table and chi-square test result for a specific variable, open the script and remove the '##' before the print(contingency,chi2.pvalue) statement for that variable.

Run the chi-square analysis:

`python coffee_analysis.py`

(Use python3 for MacOS or py for Windows/Linux)

Create and save the favourite drinks graph:

`python favourite_drinks.py`
