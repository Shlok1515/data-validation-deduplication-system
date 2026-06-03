import pandas as pd
import re

df = pd.read_csv('data/customers.csv')

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, str(email)))

# Keep only valid emails
df = df[df['email'].apply(validate_email)]

# Remove duplicates
df = df.drop_duplicates(
    subset=['name', 'email', 'phone']
)

print("Clean Data:")
print(df)