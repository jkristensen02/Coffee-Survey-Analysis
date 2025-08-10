import numpy as np
import pandas as pd
from scipy import stats

def main():
    clean_data = pd.read_csv('with_bools.csv')

    ## Question: Does Gender influence cafe-going behavior?
    ## Input (independent variable): Gender (Male/Female)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    gender = clean_data.dropna(subset=['Gender']).copy()
    gender = gender[(gender['Gender'] == 'Female') | (gender['Gender'] == 'Male')]
    contingency = pd.crosstab(gender['Gender'], gender['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## p ≈ 0.7286 -> No statistically significant relationship in this sample.

    # ------------------------------------------------------------

    ## Question: Does Age Group influence cafe-going behavior?
    ## Input: Age Group (<25, 25–34, 35–44, 45+)
    ## Output: Cafe-going status (Yes/No)
    age = clean_data.dropna(subset=['What is your age?']).copy()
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
    ## p ≈ 2.38e-26 -> Strong relationship; 25–34 group is the largest cafe-going demographic.

    # ------------------------------------------------------------

    ## Question: Does Education Level influence cafe-going behavior?
    ## Input: Education category (Bachelor's, Doctorate/Master's, Less than Bachelor's)
    ## Output: Cafe-going status (Yes/No)
    edu = clean_data.dropna(subset=['Education Level']).copy()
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
    ## p ≈ 0.0237 -> Statistically significant relationship.

    # ------------------------------------------------------------

    ## Question: Does Employment Status influence cafe-going behavior?
    ## Input: Employment group (Employed, Unemployed, Student)
    ## Output: Cafe-going status (Yes/No)
    emp = clean_data.dropna(subset=['Employment Status']).copy()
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
    ## p ≈ 0.000138 -> Significant relationship.

    # ------------------------------------------------------------

    ## Question: Does Work Arrangement influence cafe-going behavior?
    ## Input: Work from home / in person
    ## Output: Cafe-going status (Yes/No)
    work = clean_data.dropna(subset=['Do you work from home or in person?']).copy()
    contingency = pd.crosstab(work['Do you work from home or in person?'],
                            work['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## p ≈ 0.0128 -> Significant relationship.

    # ------------------------------------------------------------

    ## Question: Do motivations for drinking coffee differ between cafe-goers and non-cafe-goers?
    ## Input: Reason category (Taste, Need caffeine, Need ritual, Bathroom)
    ## Output: Cafe-going status (Yes/No)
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
    contingency = np.array(list(reasons.values()))
    chi2 = stats.chi2_contingency(contingency)
    ## p ≈ 0.839 -> No significant relationship; taste is top reason for both groups.

if __name__ == '__main__':
    main()