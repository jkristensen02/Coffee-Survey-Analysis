import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import seaborn
seaborn.set_style(style="white")

def main():
    ## Well, if it's taste that's the greatest motivator for both cafe and non-cafe goers...
    clean_data = pd.read_csv('with_bools.csv')

    cafe = clean_data[clean_data['Where do you typically drink coffee? (At a cafe)']]
    non_cafe = clean_data[~(clean_data['Where do you typically drink coffee? (At a cafe)'].astype(bool))]

    ## What is their favorite coffee drink?

    drink = clean_data.dropna(subset=['What is your favorite coffee drink?'])
    contingency = pd.crosstab(drink['What is your favorite coffee drink?'], drink['Where do you typically drink coffee? (At a cafe)'])
    chi2 = stats.chi2_contingency(contingency)
    ## The relationship between favourite drink and being a cafe goer is significant: 3.54688700612294e-09
    contingency.columns = ['Non-Cafe', 'Cafe']
    num_cafe = contingency['Cafe'].sum()
    percent_cafe = (contingency['Cafe']/num_cafe) * 100

    ## We should remove favourite drinks that make up less than 5% of cafe goers

    contingency = contingency.loc[percent_cafe >= 5]

    contingency_pct = contingency.div(contingency.sum(axis=1), axis=0) * 100
    contingency_pct = contingency_pct.sort_values("Cafe", ascending=True)

    fig, ax = plt.subplots(figsize=(8, 6))
    contingency_pct.plot(
        kind="barh",
        stacked=True,
        color=["#271300", "#9c6f44"],
        width=0.95,
        ax=ax
    )

    ax.set_xlabel("")
    ax.set_xlim(0, 100)        
    ax.set_xticks([])
    ax.set_ylabel('')
    ax.set_title("Favorite Coffee Drinks: Cafe-Goers vs Non-Cafe-Goers")

    ax.legend(
        title="Where coffee is usually consumed",
        loc='upper left',
        bbox_to_anchor=(0.5, 0),
        ncol=2,
        frameon=True
    )

    for patch in ax.patches:
        width = patch.get_width()
        if width > 0:
            ax.text(
                patch.get_x() + width / 2,              
                patch.get_y() + patch.get_height() / 2,    
                f"{width:.2f}%",                           
                ha='center', va='center',
                color='white', fontsize=9, fontweight='bold'
            )

    plt.savefig("favourite_drinks.png", dpi=300, bbox_inches='tight')


if __name__ == '__main__':
    main()