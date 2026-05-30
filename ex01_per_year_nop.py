#!/usr/bin/env python

import csv

with open('ledger.csv', 'r') as file:
    rows = csv.DictReader(file)
    profit = sum(
        int(row['num_sold']) * float(row['retail_price'])
        - int(row['num_purchased']) * float(row['wholesale_price'])
        for row in rows
    )

print(f'Profit: ${profit:,.2f}')


