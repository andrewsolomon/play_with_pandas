#!/usr/bin/env python

import csv
from collections import defaultdict

monthly_profit = defaultdict(float)

with open('ledger.csv', 'r') as file:
    rows = csv.DictReader(file)

    for row in rows:
        month = row['date'][:7]
        monthly_profit[month] += (
            int(row['num_sold']) * float(row['retail_price'])
            - int(row['num_purchased']) * float(row['wholesale_price'])
        )

print('Profit per month: ')
for month in sorted(monthly_profit):
    print(f'{month}    ${monthly_profit[month]:,.2f}')

