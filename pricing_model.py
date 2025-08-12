import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import seaborn
seaborn.set_style(style="white")

def main():
    ## Well, if it's taste that's the greatest motivator for both cafe and non-cafe goers...
    clean_data = pd.read_csv('cleaner_coffee.csv')

    clean_data = clean_data[~((clean_data['Where do you typically drink coffee? (At a cafe)'] == False)&(clean_data['Do you feel like you’re getting good value for your money when you buy coffee at a cafe?'] == 'No'))]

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
    ## I want to continuously graph the revenue:
    category_sums = (contingency['Non-Cafe'] + contingency['Cafe']).astype(int)
    category_sums['$4-$6'] = category_sums['$4-$6'] + category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$6-$8'] = category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$8-$10'] = category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$10-$15'] = category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$15-$20'] = category_sums['$15-$20'] + category_sums['More than $20']

    four = np.round(np.arange(4.00, 6.00, 0.01), 2)
    six = np.round(np.arange(6.00, 8.00, 0.01), 2)
    eight = np.round(np.arange(8.00, 10.00, 0.01), 2)
    ten = np.round(np.arange(10.00, 15.00, 0.01), 2)
    fifteen = np.round(np.arange(15.00, 20.00, 0.01), 2)
    twenty = np.round(np.arange(20.00, 22.01, 0.01), 2)
    
    willing_revenue = {
        'Price': [four,six,eight,ten,fifteen,twenty], 
        'Revenue': [four*category_sums['$4-$6'],
              six*category_sums['$6-$8'],
              eight*category_sums['$8-$10'],
              ten*category_sums['$10-$15'],
              fifteen*category_sums['$15-$20'],
              twenty*category_sums['More than $20']]}
    
    all_prices = np.concatenate(willing_revenue['Price'])
    all_revenues = np.concatenate(willing_revenue['Revenue'])


    price = clean_data.dropna(subset=['What is the most you\'ve ever paid for a cup of coffee?']).copy()
    contingency = pd.crosstab(
        price['What is the most you\'ve ever paid for a cup of coffee?'], 
        price['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]

    sums = contingency['Non-Cafe'] + contingency['Cafe']
    sums['$4-$6'] = sums['$4-$6'] + sums['$6-$8'] + sums['$8-$10'] + sums['$10-$15'] + sums['$15-$20'] + sums['More than $20']
    sums['$6-$8'] = sums['$6-$8'] + sums['$8-$10'] + sums['$10-$15'] + sums['$15-$20'] + sums['More than $20']
    sums['$8-$10'] = sums['$8-$10'] + sums['$10-$15'] + sums['$15-$20'] + sums['More than $20']
    sums['$10-$15'] = sums['$10-$15'] + sums['$15-$20'] + sums['More than $20']
    sums['$15-$20'] = sums['$15-$20'] + sums['More than $20']

    actual_revenue = {
        'Price': [four,six,eight,ten,fifteen,twenty], 
        'Revenue': [four*sums['$4-$6'],
              six*sums['$6-$8'],
              eight*sums['$8-$10'],
              ten*sums['$10-$15'],
              fifteen*sums['$15-$20'],
              twenty*sums['More than $20']]}
    
    all_prices_actual = np.concatenate(actual_revenue['Price'])
    all_revenues_actual = np.concatenate(actual_revenue['Revenue'])


    plt.plot(all_prices,all_revenues,'b-', alpha=0.5)
    plt.plot(all_prices_actual,all_revenues_actual,'r-',alpha=0.5)
    plt.show()
    

if __name__ == '__main__':
    main()