import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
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
    ## I want to continuously graph the revenue:
    category_sums = (contingency['Non-Cafe'] + contingency['Cafe']).astype(int)
    category_sums['$4-$6'] = category_sums['$4-$6'] + category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$6-$8'] = category_sums['$6-$8'] + category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$8-$10'] = category_sums['$8-$10'] + category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$10-$15'] = category_sums['$10-$15'] + category_sums['$15-$20'] + category_sums['More than $20']
    category_sums['$15-$20'] = category_sums['$15-$20'] + category_sums['More than $20']

    ## I'm just plotting the mean and max for each price range
    ## The minimum revenue from each price range wouldn't be an accurate visualization
    ## For example, it signicantly dips between $7.99 and $8.00 but in reality, the difference shouldn't be that drastic
    cafe_willing = {
        'Number of People': [contingency['Cafe']['$4-$6'], 
                             contingency['Cafe']['$6-$8'], 
                             contingency['Cafe']['$8-$10'], 
                             contingency['Cafe']['$10-$15'], 
                             contingency['Cafe']['$15-$20'], 
                             contingency['Cafe']['More than $20']
                             ], 
        'Price Range': ['$4-$6','$6-$8','$8-$10','$10-$15','$15-$20','More than 20']}
    
    non_cafe_willing = {
        'Number of People': [contingency['Non-Cafe']['$4-$6'], 
                             contingency['Non-Cafe']['$6-$8'], 
                             contingency['Non-Cafe']['$8-$10'], 
                             contingency['Non-Cafe']['$10-$15'], 
                             contingency['Non-Cafe']['$15-$20'], 
                             contingency['Non-Cafe']['More than $20']
                             ], 
        'Price Range': ['$4-$6','$6-$8','$8-$10','$10-$15','$15-$20','More than 20']}

    price = clean_data.dropna(subset=['What is the most you\'ve ever paid for a cup of coffee?']).copy()
    contingency = pd.crosstab(
        price['What is the most you\'ve ever paid for a cup of coffee?'], 
        price['Where do you typically drink coffee? (At a cafe)']
        )
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100
    contingency = contingency.loc[percent_cafe >= 5]

    cafe_actual = {
        'Number of People': [contingency['Cafe']['$4-$6'], 
                             contingency['Cafe']['$6-$8'], 
                             contingency['Cafe']['$8-$10'], 
                             contingency['Cafe']['$10-$15'], 
                             contingency['Cafe']['$15-$20'], 
                             contingency['Cafe']['More than $20']
                             ], 
        'Price Range': ['$4-$6','$6-$8','$8-$10','$10-$15','$15-$20','More than 20']}
    
    non_cafe_actual = {
        'Number of People': [contingency['Non-Cafe']['$4-$6'], 
                             contingency['Non-Cafe']['$6-$8'], 
                             contingency['Non-Cafe']['$8-$10'], 
                             contingency['Non-Cafe']['$10-$15'], 
                             contingency['Non-Cafe']['$15-$20'], 
                             contingency['Non-Cafe']['More than $20']
                             ], 
        'Price Range': ['$4-$6','$6-$8','$8-$10','$10-$15','$15-$20','More than 20']}
    
    x = np.arange(len(cafe_actual['Price Range']))  # the label locations
    width = 0.35  # the width of the bars

    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    ax[0].bar(x - width/2, cafe_willing['Number of People'], width, label='Cafe',color="#9c6f44")
    ax[0].bar(x + width/2, non_cafe_willing['Number of People'], width, label='Non-Cafe',color="#271300")
    ax[0].set_ylim(0, 450)
    ax[0].set_ylabel('Number of People')
    ax[0].set_xlabel('Price Range ($)')
    ax[0].set_xticks(x)
    ax[0].set_xticklabels(cafe_willing['Price Range'])
    ax[0].legend(title="Where coffee is usually consumed")
    ax[0].set_title('How Much People are Willing to Pay for a Cup of Coffee')

    ax[1].bar(x - width/2, cafe_actual['Number of People'], width, label='Cafe', color="#9c6f44")
    ax[1].bar(x + width/2, non_cafe_actual['Number of People'], width, label='Non-Cafe', color="#271300")
    ax[1].set_ylabel('Number of People')
    ax[1].set_xlabel('Price Range ($)')
    ax[1].set_xticks(x)
    ax[1].set_ylim(0, 450)
    ax[1].set_xticklabels(cafe_actual['Price Range'])
    ax[1].set_title('The Most People have Reported Paying for a Cup of Coffee')
    ax[1].legend(title="Where coffee is usually consumed")

    fig.tight_layout()

    plt.savefig("Willing_vs_Actual.png", dpi=300, bbox_inches='tight')
    
    

if __name__ == '__main__':
    main()