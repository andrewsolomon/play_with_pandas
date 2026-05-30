#!/usr/bin/env python

import pandas as pd

df = pd.read_csv('ledger.csv')
df['profit'] = (
    df['num_sold'] * df['retail_price']
    - df['num_purchased'] * df['wholesale_price']
)
print(f'Profit: ${df["profit"].sum():,.2f}')
