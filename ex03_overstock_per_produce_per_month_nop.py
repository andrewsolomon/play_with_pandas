#!/usr/bin/env python

'''
This script was generated using Copilot and GPT 5.4 (medium) using the following > prompts:

> write a script which is functionally equivalent to
ex03_overstock_per_produce_per_month.py called
ex03_overstock_per_produce_per_month_nop.py which does not use
Pandas. Don't write excessive code for the purpose of formatting
the output. The main goal is to ensure the data is the same. Make
it as short and readable as possible.

❯ Modify the output to a TSV format

To make the output readable, pipe it through the column command:

./ex03_overstock_per_produce_per_month_nop.py  | column -t -s $'\t'

'''

import csv
from collections import defaultdict

per_produce_per_month = defaultdict(
    lambda: {'num_purchased': 0, 'num_sold': 0, 'profit': 0.0}
)

with open('ledger.csv', 'r') as file:
    rows = csv.DictReader(file)

    for row in rows:
        key = (row['produce'], row['date'][:7])
        bucket = per_produce_per_month[key]

        num_purchased = int(row['num_purchased'])
        num_sold = int(row['num_sold'])

        bucket['num_purchased'] += num_purchased
        bucket['num_sold'] += num_sold
        bucket['profit'] += (
            num_sold * float(row['retail_price'])
            - num_purchased * float(row['wholesale_price'])
        )

overstock = []

for (produce, month), totals in sorted(per_produce_per_month.items()):
    percent_sold = totals['num_sold'] / totals['num_purchased'] * 100

    if totals['profit'] < 0:
        overstock.append(
            {
                'produce': produce,
                'month': month,
                'num_purchased': totals['num_purchased'],
                'num_sold': totals['num_sold'],
                'profit': round(totals['profit'], 2),
                'percent_sold': percent_sold,
            }
        )

print('produce\tmonth\tnum_purchased\tnum_sold\tprofit\tpercent_sold')

for row in overstock:
    print(
        f'{row["produce"]}\t'
        f'{row["month"]}\t'
        f'{row["num_purchased"]}\t'
        f'{row["num_sold"]}\t'
        f'-${abs(row["profit"])}\t'
        f'%{row["percent_sold"]:,.2f}'
    )
