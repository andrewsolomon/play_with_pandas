# Reproducing `ex02_per_month.py` in Google Sheets

This produces the same result as the Python script:

- calculate **profit** for each row
- group by **month**
- sum **profit** for each month

## 1. Import `ledger.csv`

Open Google Sheets and import `ledger.csv`.

Rename the imported sheet to `ledger`.

You should end up with these columns:

| Column | Header |
| --- | --- |
| A | `date` |
| B | `produce` |
| C | `wholesale_price` |
| D | `num_purchased` |
| E | `num_sold` |
| F | `retail_price` |

## 2. Add helper columns on `ledger`

In `G1`, enter:

```gs
month
```

In `H1`, enter:

```gs
profit
```

In `G2`, enter:

```gs
=ARRAYFORMULA(IF(A2:A="",,TEXT(A2:A,"yyyy-mm")))
```

In `H2`, enter:

```gs
=ARRAYFORMULA(IF(A2:A="",,E2:E*F2:F-D2:D*C2:C))
```

This `profit` formula means:

- `E * F` = sales revenue
- `D * C` = purchase cost
- revenue minus cost = profit

`ARRAYFORMULA(...)` applies that calculation to the whole column, and `IF(A2:A="",,...)` keeps blank rows blank.

## 3. Create the pivot table

1. Select the data on the `ledger` sheet
2. Choose **Insert → Pivot table**
3. Put the pivot table on a new sheet
4. In the pivot table editor:
   - set **Rows** to `month`
   - set **Values** to `profit`
   - summarize `profit` by **SUM**

This gives the same monthly totals as:

```python
df.groupby(["month"])["profit"].sum()
```

## 4. Optional formatting

If you want the display to match the Python example more closely, format the `profit` values as currency.
