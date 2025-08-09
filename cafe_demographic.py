import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

def main():
    clean_data = pd.read_csv('with_bools.csv')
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

    ## What are the motivations between cafee goers and non-cafe goers
    


    



if __name__ == '__main__':
    main()