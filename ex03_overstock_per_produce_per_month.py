#!/usr/bin/env python

import pandas as pd

df = pd.read_csv('ledger.csv')
df['date'] = pd.to_datetime(df['date'])
df['profit'] = (
    df['num_sold'] * df['retail_price']
    - df['num_purchased'] * df['wholesale_price']
)
df['month'] = df['date'].dt.to_period('M')

# totals per produce per month
per_produce_per_month = (
    df.groupby(['produce', 'month'])[
        ['num_purchased', 'num_sold', 'profit']
    ]
    .sum()
)

# percent sold per produce per month
per_produce_per_month['percent_sold'] = (
    per_produce_per_month['num_sold']
    / per_produce_per_month['num_purchased']
    * 100
)

print('Overstock report')

print(per_produce_per_month[per_produce_per_month['profit'] < 0])

# For pretty formatting
from babel.numbers import format_currency
print(per_produce_per_month[per_produce_per_month['profit'] < 0].to_string(
        formatters={
            'percent_sold': lambda value: f'{value:.0f}%',
            'profit': lambda value: format_currency(
                value,
                'AUD',
                locale='en_AU',
            ),
        }
))


