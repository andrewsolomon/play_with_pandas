#!/usr/bin/env python

import pandas as pd

df = pd.read_csv(
    'ledger.csv',
    parse_dates=['date'],
    date_format={'date': '%Y-%m-%d'},
)

df['profit'] = (
    df['num_sold'] * df['retail_price']
    - df['num_purchased'] * df['wholesale_price']
)

df['month'] = df['date'].dt.to_period('M')
print('Profit per month: ')

print(df.groupby(['month'])['profit'].sum().to_string())

# Or, to add the currency and commas to the output:

print(
    df.groupby(['month'])['profit'].sum().map(
        lambda x: f'${x:,.2f}'
    ).to_string()
)

