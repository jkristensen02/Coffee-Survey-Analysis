import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

def main():
    clean_data = pd.read_csv('with_bools.csv')

    ## Does Gender have any impact on whether or not someone visits a cafe?

    gender = clean_data.dropna(subset=['Gender'])
    ## I want to compare male and female
    gender = gender[(gender['Gender'] == 'Female')|(gender['Gender'] == 'Male')]
    contingency = pd.crosstab(gender['Gender'], gender['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## 0.7286268242031646 meaning there’s no statistically significant relationship between gender and drinking coffee at a cafe in this sample.

    ## What about age?

    age = clean_data.dropna(subset=['What is your age?'])
    age_map = {
        "<18 years old": "Under 25",
        "18-24 years old": "Under 25",
        "25-34 years old": "25-34 years old",
        "35-44 years old": "35-44 years old",
        "45-54 years old": "45+",
        "55-64 years old": "45+",
        ">65 years old": "45+"
    }
    age['Age Group'] = age['What is your age?'].map(age_map)

    contingency = pd.crosstab(age['Age Group'], age['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## 25–34 group is the largest coffee-drinking demographic
    ## 2.3821333476609188e-26 ... the relationship between age and drinking coffee at a cafe is highly significant.
    
    ## Does Education Level or Employment Status play a role

    edu = clean_data.dropna(subset=['Education Level'])
    edu_map = {
        "Bachelor's degree": "Bachelor's degree",
        "Doctorate or professional degree": "Doctorate/Master's",
        "High school graduate": "Less than Bachelor's degree",
        "Less than high school": "Less than Bachelor's degree",
        "Master's degree": "Doctorate/Master's",
        "Some college or associate's degree": "Less than Bachelor's degree"
    }
    edu['Edu Group'] = edu['Education Level'].map(edu_map)
    contingency = pd.crosstab(edu['Edu Group'], edu['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## 0.023716608828603974 means that there is a statistically significant relationship between Education Level and drinking at cafes 

    emp = clean_data.dropna(subset=['Employment Status'])
    emp_map = {
        "Employed full-time": "Employed",
        "Employed part-time": "Employed",
        "Homemaker": "Unemployed",
        "Retired": "Unemployed",
        "Student": "Student",
        "Unemployed": "Unemployed"
    }
    emp['Emp Group'] = emp['Employment Status'].map(emp_map)
    contingency = pd.crosstab(emp['Emp Group'], emp['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## 0.00013789655447743343

    ## What about where you work

    work = clean_data.dropna(subset=['Do you work from home or in person?'])
    contingency = pd.crosstab(work['Do you work from home or in person?'], work['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## 0.012769038725708864

    ## What is the main motivation for cafee-goers and non-cafe-goers
    clean_data = clean_data.dropna(subset=['Why do you drink coffee? (It tastes good)'])
    cafe = clean_data[clean_data['Where do you typically drink coffee? (At a cafe)']]
    non_cafe = clean_data[~(clean_data['Where do you typically drink coffee? (At a cafe)'].astype(bool))]

    taste_cafe = cafe[cafe['Why do you drink coffee? (It tastes good)']].shape[0]
    taste_non_cafe = non_cafe[non_cafe['Why do you drink coffee? (It tastes good)']].shape[0]

    caffeine_cafe = cafe[cafe['Why do you drink coffee? (I need the caffeine)']].shape[0]
    caffeine_non_cafe = non_cafe[non_cafe['Why do you drink coffee? (I need the caffeine)']].shape[0]

    ritual_cafe = cafe[cafe['Why do you drink coffee? (I need the ritual)']].shape[0]
    ritual_non_cafe = non_cafe[non_cafe['Why do you drink coffee? (I need the ritual)']].shape[0]

    bathroom_cafe = cafe[cafe['Why do you drink coffee? (It makes me go to the bathroom)']].shape[0]
    bathroom_non_cafe = non_cafe[non_cafe['Why do you drink coffee? (It makes me go to the bathroom)']].shape[0]

    reasons = {
        "Taste": [taste_cafe, taste_non_cafe],
        "Need caffeine": [caffeine_cafe, caffeine_non_cafe],
        "Need ritual": [ritual_cafe, ritual_non_cafe],
        "Bathroom": [bathroom_cafe, bathroom_non_cafe]
    }
    ## {'Taste': [1022, 2333], 'Need caffeine': [600, 1421], 'Need ritual': [595, 1327], 'Bathroom': [144, 321]}
    ## Taste is number one reason, next is needing caffeine

    ## Well, if it's taste that's the greatest motivator for both cafe and non-cafe goers...
    
    ## What are their preferences?

    ## What is your favorite coffee drink?
    ## Do you usually add anything to your coffee?
    ## What kind of dairy do you add?
    ## Before today's tasting, which of the following best described what kind of coffee you like?
    ## How strong do you like your coffee?
    ## What roast level of coffee do you prefer?

    ## maybe do something with ML and predicting what coffee someone might choose based on diff categories
    ## Are Latte lovers more likely cafe goers (anova)

    ## what price should a cafe offer their coffee to draw in more price-sensitive consumers




if __name__ == '__main__':
    main()