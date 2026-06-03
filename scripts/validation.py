import pandas as pd
import re

df = pd.read_csv('data/customers.csv')

def customers_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, str(email)))

df['valid_email'] = df['email'].apply(customers_email)

print(df)