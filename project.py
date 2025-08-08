import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

def main():
    data = pd.read_csv('coffee.csv')
    clean_data = data.dropna(subset=['Where do you typically drink coffee? (At a cafe)'])

    df = clean_data[
        [
            'What is your age?',
            'How many cups of coffee do you typically drink per day?',
            'Where do you typically drink coffee?',
            'How do you brew coffee at home?',
            'On the go, where do you typically purchase coffee?',
            'What is your favorite coffee drink?',
            'Do you usually add anything to your coffee?',
            'What kind of dairy do you add?',
            'What kind of sugar or sweetener do you add?',
            'Before today\'s tasting, which of the following best described what kind of coffee you like?',
            'How strong do you like your coffee?',
            'What roast level of coffee do you prefer?',
            'How much caffeine do you like in your coffee?',
            'Do you work from home or in person?',
            'In total, much money do you typically spend on coffee in a month?',
            'Why do you drink coffee?',
            'What is the most you\'ve ever paid for a cup of coffee?',
            'What is the most you\'d ever be willing to pay for a cup of coffee?',
            'Do you feel like you’re getting good value for your money when you buy coffee at a cafe?',
            'Gender',
            'Education Level',
            'Ethnicity/Race',
            'Employment Status'
        ]
    ]
    cafe = clean_data[clean_data['Where do you typically drink coffee? (At a cafe)']]
    non_cafe = clean_data[~(clean_data['Where do you typically drink coffee? (At a cafe)'].astype(bool))]

    ## Does Gender have any impact on whether or not someone visits a cafe?

    gender = clean_data.dropna(subset=['Gender'])
    ## I want to compare male and female
    gender = gender[(gender['Gender'] == 'Female')|(gender['Gender'] == 'Male')]

    contingency = pd.crosstab(gender['Gender'], gender['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## 0.7286268242031646 meaning there’s no statistically significant relationship between gender and drinking coffee at a cafe in this sample.

    ## What about age?

    age = clean_data.dropna(subset=['What is your age?'])
    contingency = pd.crosstab(age['What is your age?'], age['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    print(contingency)
    ## 7.811359411517362e-25 ... the relationship between age and drinking coffee at a cafe is highly significant.

    



    



if __name__ == '__main__':
    main()