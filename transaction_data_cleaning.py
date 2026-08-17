import re
import datetime
import pandas as pd
df = pd.read_csv("transactions.csv")
new_df = df.dropna()
drop_ind = []
dic = {}

pattern = r'(?P<year>\d{4})[/-](?P<month>\d{2})[/-](?P<day>\d{2})'
           
for index, row in new_df.iterrows():

    match = re.match(pattern, row['date'])
    if not match:
        drop_ind.append(index)
        continue

    date = match.groupdict()

    if int(date['year']) < 1999 or int(date['year']) > 2025:
        drop_ind.append(index)
        continue
    if int(date['month']) < 1 or int(date['month']) > 12:
        drop_ind.append(index)
        continue
    if int(date['day']) < 1 or int(date['day']) > 31:
        drop_ind.append(index)
        continue
    try:
        if float(row['price']) <= 0 or int(row['qty']) < 0:
            drop_ind.append(index)
            continue
    except:
        drop_ind.append(index)
        continue

new_df = new_df.drop(drop_ind)

rows_before = len(df)
rows_after = len(new_df)

print('\n---------------------------------------')
print(' Cleaning Summary:')
print('---------------------------------------')
print('Rows before:  ', rows_before)
print('Rows after:   ', rows_after)
print('Rows removed: ', rows_before - rows_after)
print('---------------------------------------\n')

new_df.to_csv('transactions_cleaned.csv', index=False)