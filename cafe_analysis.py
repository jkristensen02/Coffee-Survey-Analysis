import numpy as np
import pandas as pd
from scipy import stats

def main():
    clean_data = pd.read_csv('cleaner_coffee.csv', na_values="", keep_default_na=False)

    ## Question: Do you feel like you’re getting good value for your money when you buy coffee at a cafe?
    ## Input (independent variable): Good Value (Yes/No)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    value = clean_data.dropna(subset=['Do you feel like you’re getting good value for your money when you buy coffee at a cafe?']).copy()
    contingency = pd.crosstab(
        value['Do you feel like you’re getting good value for your money when you buy coffee at a cafe?'], 
        value['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 1.7869474293024274e-25 -> Obviously cafe goers will feel like they're getting good value for their money when they buy at a cafe or else they wouldn't be a cafe goer.
    ## 72% of cafe goers believe they are getting good value for their money with cafe coffee
    ## But here's where it gets interesting, 53% of non-cafe goers also believe they are getting good value for their money with cafe coffee
    ## So why aren't they cafe goers?
    ## If cafes could figure out why and capture them... they could increase the amount of cafe goers by at most 225%

    ## Then lets filter out the non-cafe goers who don't feel like they're getting a good valued coffee at cafes and focus on this attainable group and what their demographic is 
    clean_data = clean_data[~((clean_data['Where do you typically drink coffee? (At a cafe)'] == False)&(clean_data['Do you feel like you’re getting good value for your money when you buy coffee at a cafe?'] == 'No'))]
    
    # ------------------------------------------------------------

    ## Question: Does Gender influence cafe-going behavior?
    ## Input (independent variable): Gender (Male/Female)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    gender = clean_data.dropna(subset=['Gender']).copy()
    contingency = pd.crosstab(
        gender['Gender'], 
        gender['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 0.781614289613163 -> No statistically significant relationship in this sample.

    # ------------------------------------------------------------

    ## Question: How many cups of coffee do you typically drink per day?
    ## Input (independent variable): Cups consumed (Less than 1, 1, 2, More than 2)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    cups = clean_data.dropna(subset=['How many cups of coffee do you typically drink per day?']).copy()
    cups_map = {
        "1": "1",
        "2": "2",
        "3": "More than 2",
        "4": "More than 2",
        "Less than 1": "Less than 1",
        "More than 4": "More than 2"
    }
    cups['Cups'] = cups['How many cups of coffee do you typically drink per day?'].map(cups_map)
    contingency = pd.crosstab(
        cups['Cups'], 
        cups['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 9.005189405759613e-08 -> significant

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
    contingency = pd.crosstab(
        age['Age Group'], 
        age['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 1.342965360761186e-22 -> Strong relationship
    ## 25–34 group is the largest cafe-going demographic in the survey
    ## Under 25 group had more cafe-goers than non-cafe goers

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
    edu['Education Level'] = edu['Education Level'].map(edu_map)
    contingency = pd.crosstab(
        edu['Education Level'], 
        edu['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 0.20604628926598748 -> Statistically insignificant relationship.

    # ------------------------------------------------------------

    ## Question: Does Employment Status influence cafe-going behavior?
    ## Input: Employment group (Employed, Unemployed, Student)
    ## Output: Cafe-going status (Yes/No)
    emp = clean_data.dropna(subset=['Employment Status']).copy()
    emp_map = {
        "Employed full-time": "Employed full-time",
        "Employed part-time": "Employed part-time",
        "Homemaker": "Unemployed",
        "Retired": "Unemployed",
        "Student": "Student",
        "Unemployed": "Unemployed"
    }
    emp['Employment Status'] = emp['Employment Status'].map(emp_map)
    contingency = pd.crosstab(
        emp['Employment Status'], 
        emp['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 1.1608059446003046e-05 -> Significant relationship.
    ## 81% of non-cafe goers are employed full-time

    # ------------------------------------------------------------

    ## Question: Does Work Arrangement influence cafe-going behavior?
    ## Input: Work from home / in person / both
    ## Output: Cafe-going status (Yes/No)
    work = clean_data.dropna(subset=['Do you work from home or in person?']).copy()
    contingency = pd.crosstab(
        work['Do you work from home or in person?'],
        work['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 0.03493691185248752 -> insignificant relationship (>0.01)

    # ------------------------------------------------------------

    ## Question: Do motivations for drinking coffee differ between cafe-goers and non-cafe-goers?
    ## Input: Reason category (Taste, Need caffeine, Need ritual, Bathroom)
    ## Output: Cafe-going status (Yes/No)
    motivation = clean_data.dropna(subset=['Why do you drink coffee? (It tastes good)']).copy()
    cafe = motivation[motivation['Where do you typically drink coffee? (At a cafe)']]
    non_cafe = motivation[~(motivation['Where do you typically drink coffee? (At a cafe)'].astype(bool))]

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
    ## print(contingency, chi2.pvalue)
    ## p = 0.8500070577312021 -> No significant relationship
    ## Taste is the top reason for the majority of both groups.

    # ------------------------------------------------------------

    ## Question: Before today's tasting, which of the following best described what kind of coffee you like?
    ## Input (independent variable): Kind (Full bodied, Nutty, Fruity...)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    kind = clean_data.dropna(subset=['Before today\'s tasting, which of the following best described what kind of coffee you like?']).copy()
    contingency = pd.crosstab(
        kind['Before today\'s tasting, which of the following best described what kind of coffee you like?'], 
        kind['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## Note: Took out groups that represented <5% of either group
    ## p = 0.06140112511852657 -> insignificant relationship.

    # ------------------------------------------------------------

    ## Question: How strong do you like your coffee?
    ## Input (independent variable): Strength (Medium, Somewhat light/strong, Very strong)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    strength = clean_data.dropna(subset=['How strong do you like your coffee?']).copy()
    contingency = pd.crosstab(
        strength['How strong do you like your coffee?'], 
        strength['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency) 
    ## print(contingency, chi2.pvalue)
    ## Note: Took out groups that represented <5% of either group
    ## p = 0.28429033689792704 -> Unsignificant relationship

    # ------------------------------------------------------------

    ## Question: What roast level of coffee do you prefer?
    ## Input (independent variable): Roast (Dark/Light/Medium)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    roast = clean_data.dropna(subset=['What roast level of coffee do you prefer?']).copy()
    contingency = pd.crosstab(
        roast['What roast level of coffee do you prefer?'], 
        roast['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## Note: Took out groups that represented <5% of either group
    ## p = 0.000813235238211146 -> significant relationship
    ## Most preferred: Light Roast
    ## Close second: Medium Roast

    # ------------------------------------------------------------

    ## Question: On the go, where do you typically purchase coffee?
    ## Input (independent variable): On the go (National Chain, Local Cafe, Drive-Thru, Specialty Coffee Shop, Deli/supermarket)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    on_the_go = clean_data.dropna(subset=['On the go, where do you typically purchase coffee? (Local cafe)']).copy()
    cafe = on_the_go[on_the_go['Where do you typically drink coffee? (At a cafe)']]
    non_cafe = on_the_go[~(on_the_go['Where do you typically drink coffee? (At a cafe)'].astype(bool))]

    chain_cafe = cafe[cafe['On the go, where do you typically purchase coffee? (National chain (e.g. Starbucks, Dunkin))']].shape[0]
    chain_non_cafe = non_cafe[non_cafe['On the go, where do you typically purchase coffee? (National chain (e.g. Starbucks, Dunkin))']].shape[0]

    local_cafe = cafe[cafe['On the go, where do you typically purchase coffee? (Local cafe)']].shape[0]
    local_non_cafe = non_cafe[non_cafe['On the go, where do you typically purchase coffee? (Local cafe)']].shape[0]

    drive_cafe = cafe[cafe['On the go, where do you typically purchase coffee? (Drive-thru)']].shape[0]
    drive_non_cafe = non_cafe[non_cafe['On the go, where do you typically purchase coffee? (Drive-thru)']].shape[0]

    specialty_cafe = cafe[cafe['On the go, where do you typically purchase coffee? (Specialty coffee shop)']].shape[0]
    specialty_non_cafe = non_cafe[non_cafe['On the go, where do you typically purchase coffee? (Specialty coffee shop)']].shape[0]

    # deli_cafe = cafe[cafe['On the go, where do you typically purchase coffee? (Deli or supermarket)']].shape[0]
    # deli_non_cafe = non_cafe[non_cafe['On the go, where do you typically purchase coffee? (Deli or supermarket)']].shape[0]

    where = {
        "National Chain": [chain_cafe, chain_non_cafe],
        "Local Cafe": [local_cafe, local_non_cafe],
        "Drive-Thru": [drive_cafe, drive_non_cafe],
        "Specialty Shop": [specialty_cafe, specialty_non_cafe]
    }
    contingency = np.array(list(where.values()))
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## Note: took Deli/Supermarket results out of the test because it represented <5% of either group.
    ## p = 0.00036904534186576674 -> significant relationship

    # ------------------------------------------------------------

    ## Question: What's your favourite coffee drink?
    ## Input (independent variable): Favourite Drinks (Latte, Drip-coffee..)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    drink = clean_data.dropna(subset=['What is your favorite coffee drink?'])
    contingency = pd.crosstab(drink['What is your favorite coffee drink?'], drink['Where do you typically drink coffee? (At a cafe)'])
    
    ## We should remove favourite drinks that make up less than 5% of cafe goers
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]

    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## The relationship between favourite drink and being a cafe goer is significant: 1.3468600393705724e-10
    
    # ------------------------------------------------------------

    ## Question: What is the most you'd ever be willing to pay for a cup of coffee?
    ## Input (independent variable): Max spend ($4-$6, $6-$8, $8-$10, $10-$15, $15-$20, More than $20)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    price = clean_data.dropna(subset=['What is the most you\'d ever be willing to pay for a cup of coffee?']).copy()
    contingency = pd.crosstab(
        price['What is the most you\'d ever be willing to pay for a cup of coffee?'], 
        price['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 0.0008013523901962549 -> significant relationship
    ## To optimize profits, let's calculate the revenue with taking the average price of each group and multiply it by how many people would be willing to pay that price
    category_sums = contingency['Non-Cafe'] + contingency['Cafe']
    category_sums['$4-$6'] = category_sums['$4-$6'] + category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$6-$8'] = category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$8-$10'] = category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$10-$15'] = category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$15-$20'] = category_sums['$15-$20'] + category_sums['More than $20']
    avgs = np.array([12.5,17.5,5,7,9,22])
    ## print(category_sums * avgs)
    ## Pricing coffee at just $9 can optimize revenue according to this survey... however, that's just what people say. 
    ## Do their actions really match their willingness?

    # ------------------------------------------------------------

    ## Question: What is the most you've ever paid for a cup of coffee?
    ## Input (independent variable): Most Spent ($4-$6, $6-$8, $8-$10, $10-$15, $15-$20, More than $20)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    price = clean_data.dropna(subset=['What is the most you\'ve ever paid for a cup of coffee?']).copy()
    contingency = pd.crosstab(
        price['What is the most you\'ve ever paid for a cup of coffee?'], 
        price['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 2.73839764279625e-07 -> significant relationship
    ## most cafe goers are willing to and have paid on the higer range whereas the non-cafe goers lie more within the middle range.
    ## Let's add up how many people would actually pay $9:

    category_sums = contingency['Non-Cafe'] + contingency['Cafe']
    category_sums['$4-$6'] = category_sums['$4-$6'] + category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$6-$8'] = category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$8-$10'] = category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$10-$15'] = category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$15-$20'] = category_sums['$15-$20'] + category_sums['More than $20']
    ## print(category_sums * avgs)
    ## Only ~58.59% of these consumers have paid for a $9 coffee.
    ## Although people are willing to pay $8-$10, in reality, pricing a coffee between $6-$8 would produce more revenue based on past consumer tendancies 

    # ------------------------------------------------------------

    ## Question: How many of the people who answered that they were willing to pay more than $20 have actually paid that much
    price = clean_data.dropna(subset=['What is the most you\'d ever be willing to pay for a cup of coffee?']).copy()
    price = price[price['What is the most you\'d ever be willing to pay for a cup of coffee?'] == 'More than $20']
    contingency = pd.crosstab(
        price['What is the most you\'ve ever paid for a cup of coffee?'], 
        price['Where do you typically drink coffee? (At a cafe)']
        )  
    contingency.columns = ['Non-Cafe', 'Cafe']
    ## print(((contingency['Cafe']['More than $20'] + contingency['Non-Cafe']['More than $20']) / price.shape[0])*100)
    ## 19.85% of people who stated they were willing to pay more than $20 have actually paid that much for a cup of coffee in the past.

    # ------------------------------------------------------------

    ## Question: In total, much money do you typically spend on coffee in a month?
    ## Input (independent variable): Monthly spend (<$20, $20-$40, $40-$60, $60-$80, $80-$100, >$100)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    price = clean_data.dropna(subset=['In total, much money do you typically spend on coffee in a month?']).copy()
    contingency = pd.crosstab(
        price['In total, much money do you typically spend on coffee in a month?'], 
        price['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 2.9791336505558776e-05 -> significant relationship

    # ------------------------------------------------------------

    ## Question: Do they have Children?
    ## Input (independent variable): Family status (Yes, No)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    num_children = clean_data.dropna(subset=['Number of Children']).copy()
    kids_map = {
        "1": "Has kids",
        "2": "Has kids",
        "3": "Has kids",
        "More than 3": "Has kids",
        "None": "Doesn't have kids"
    }
    num_children['Number of Children'] = num_children['Number of Children'].map(kids_map)
    contingency = pd.crosstab(
        num_children['Number of Children'], 
        num_children['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 3.2528381195524767e-12 -> significant relationship

    # ------------------------------------------------------------

    ## Question: How old are these parents?
    num_children = num_children.dropna(subset=['What is your age?'])
    contingency = pd.crosstab(
        num_children['What is your age?'], 
        num_children['Number of Children']
        )
    num_kids = contingency['Has kids'].sum()
    percent_cafe = (contingency['Has kids']/num_kids) * 100
    contingency = contingency.loc[percent_cafe >= 5]
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 2.17748029519235e-71 (obviously)

    # ------------------------------------------------------------

    ## Question: How many kids do they have?
    ## Input (independent variable): Number of Children (1,2..)
    ## Output (dependent variable): Cafe-going status (Yes/No)
    num_children = clean_data.dropna(subset=['Number of Children']).copy()
    num_children = num_children[num_children['Number of Children'] != 'None']
    contingency = pd.crosstab(
        num_children['Number of Children'], 
        num_children['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    chi2 = stats.chi2_contingency(contingency)
    ## print(contingency, chi2.pvalue)
    ## p = 0.6566411019435237 -> insignificant relationship
    
    # ------------------------------------------------------------

    ## Variables in Descending order of significance :
    ## Age, Do they have children, Favourite drink, Cups, Most spent, 
    ## Employment status, Monthly spend, On-the-go, Price limit, Roast, Where they work


if __name__ == '__main__':
    main()