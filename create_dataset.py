import pandas as pd

def main():
    data = pd.read_csv('coffee.csv', na_values="", keep_default_na=False)
    clean_data = data.dropna(subset=['Where do you typically drink coffee?'])

    df = clean_data[
        [
            'What is your age?',
            'How many cups of coffee do you typically drink per day?',
            'Where do you typically drink coffee? (At a cafe)',
            'On the go, where do you typically purchase coffee? (Local cafe)',
            'On the go, where do you typically purchase coffee? (National chain (e.g. Starbucks, Dunkin))',
            'On the go, where do you typically purchase coffee? (Drive-thru)',
            'On the go, where do you typically purchase coffee? (Specialty coffee shop)',
            'On the go, where do you typically purchase coffee? (Deli or supermarket)',
            'What is your favorite coffee drink?',
            'Before today\'s tasting, which of the following best described what kind of coffee you like?',
            'How strong do you like your coffee?',
            'What roast level of coffee do you prefer?',
            'Do you work from home or in person?',
            'In total, much money do you typically spend on coffee in a month?',
            'Why do you drink coffee? (It tastes good)',
            'Why do you drink coffee? (I need the caffeine)',
            'Why do you drink coffee? (I need the ritual)',
            'Why do you drink coffee? (It makes me go to the bathroom)',
            'What is the most you\'ve ever paid for a cup of coffee?',
            'What is the most you\'d ever be willing to pay for a cup of coffee?',
            'Do you feel like you’re getting good value for your money when you buy coffee at a cafe?',
            'Gender',
            'Education Level',
            'Employment Status',
            'Number of Children'
        ]
    ]
    df = df[df.notna().sum(axis=1) > 1]
    df.to_csv('cleaner_coffee.csv')

if __name__ == '__main__':
    main()