import pandas as pd
import matplotlib.pyplot as plt
import circlify as circ
import seaborn 
from matplotlib.patches import Circle as MplCircle

seaborn.set_style(style="white")

def plot_circles(circles):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect('equal')
    ax.axis('off')

    for c in circles:
        patch = MplCircle((c.x, c.y), c.r,
                          facecolor='none',    # no fill
                          edgecolor='black',   # outline color
                          linewidth=1)
        ax.add_patch(patch)

        # Optional: label in the center
        if c.ex and 'id' in c.ex:
            ax.text(c.x, c.y, c.ex['id'],
                    ha='center', va='center',
                    fontsize=8)

    # Set limits so all circles are visible
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)

    plt.show()


def main():
    clean_data = pd.read_csv('cleaner_coffee.csv')

    # Filter
    clean_data = clean_data[~(
        (clean_data['Where do you typically drink coffee? (At a cafe)'] == False) &
        (clean_data['Do you feel like you’re getting good value for your money when you buy coffee at a cafe?'] == 'No')
    )]

    # Age mapping
    age_map = {
        "<18 years old": "Under 25",
        "18-24 years old": "Under 25",
        "25-34 years old": "25-34 years old",
        "35-44 years old": "35-44 years old",
        "45-54 years old": "45+",
        "55-64 years old": "45+",
        ">65 years old": "45 and Over"
    }
    age = clean_data.dropna(subset=['What is your age?']).copy()
    age['Age Group'] = age['What is your age?'].map(age_map)

    contingency = pd.crosstab(
        age['Age Group'], 
        age['Where do you typically drink coffee? (At a cafe)']
    )
    
    contingency.columns = ['Non-Cafe', 'Cafe']
    contingency = contingency.div(contingency.sum(axis=1), axis=0)
    print(contingency)
    cafe_sum = contingency['Cafe'].sum()
    non_cafe_sum = contingency['Non-Cafe'].sum()
    total_sum = cafe_sum + non_cafe_sum
    
    data = [
        {
            'id': 'Cafe',
            'datum': cafe_sum / total_sum,
            'children': [
                {'id': ag, 'datum': contingency.loc[ag, 'Cafe']}
                for ag in contingency.index
            ]
        },
        {
            'id': 'Non-Cafe',
            'datum': non_cafe_sum / total_sum,
            'children': [
                {'id': ag, 'datum': contingency.loc[ag, 'Non-Cafe']}
                for ag in contingency.index
            ]
        }
    ]
    circles = circ.circlify(data)

    plot_circles(circles)


if __name__ == '__main__':
    main()
