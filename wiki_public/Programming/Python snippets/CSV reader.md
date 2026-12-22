---
type: snippet
level: 1-foundation
subject: Python snippets
source: programming_cookbook/handy_snippets/csv_reader.py
tags: [programming/handy-snippets, level/1-foundation]
---
# CSV reader

Map: [[Python snippets (map)]] · Source: `programming_cookbook/handy_snippets/csv_reader.py`

> [!abstract] Overview *(added)*
> A CSV file stores a table as plain text, one row per line, with values separated by commas. Python's built-in `csv` module reads it safely (it handles quoted values that contain commas). `csv.DictReader` turns each row into a dictionary keyed by the header line, so you can write `row['name']` instead of `row[0]`.
>
> For larger tables or analysis, [[Pandas library|pandas]] `pd.read_csv` is usually more convenient.

## Code

```python
import csv

# Suppose we have a file 'data.csv' with:
# name,age,city
# Alice,25,Paris
# Bob,30,London

with open('data.csv', mode='r') as file:
    reader = csv.DictReader(file)  # read as dictionary
    for row in reader:
       print(row['name'], row['age'])
```
