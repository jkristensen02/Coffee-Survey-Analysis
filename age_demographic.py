import pandas as pd
import matplotlib.pyplot as plt
import seaborn
seaborn.set_style(style="white")

def main():
    ## Well, if it's taste that's the greatest motivator for both cafe and non-cafe goers...
    clean_data = pd.read_csv('cleaner_coffee.csv')

    clean_data = clean_data[~((clean_data['Where do you typically drink coffee? (At a cafe)'] == False)&(clean_data['Do you feel like you’re getting good value for your money when you buy coffee at a cafe?'] == 'No'))]

    ## What is their favorite coffee drink?

    age_map = {
        "<18 years old": "25>",
        "18-24 years old": "25>",
        "25-34 years old": "25-34",
        "35-44 years old": "35-44",
        "45-54 years old": "45≤",
        "55-64 years old": "45≤",
        ">65 years old": "45≤"
    }
    age = clean_data.dropna(subset=['What is your age?']).copy()
    age['Age Group'] = age['What is your age?'].map(age_map)

    contingency = pd.crosstab(
        age['Age Group'], 
        age['Where do you typically drink coffee? (At a cafe)']
    )
    ## We should remove favourite drinks that make up less than 5% of cafe goers
    contingency.columns = ['Non-Cafe', 'Cafe']
    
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
    ax.set_ylabel('Years of Age')
    ax.set_title("Age Groups: Cafe-Goers vs Non-Cafe-Goers")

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

    plt.savefig("age_vs_lifestyle.png", dpi=300, bbox_inches='tight')


if __name__ == '__main__':
    main()