import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

n = 10000

regions      = ['West', 'East', 'Central', 'South']
categories   = ['Technology', 'Furniture', 'Office Supplies']
sub_cats = {
    'Technology':      ['Phones', 'Computers', 'Accessories', 'Copiers'],
    'Furniture':       ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
    'Office Supplies': ['Storage', 'Binders', 'Paper', 'Art', 'Labels', 'Fasteners'],
}
segments     = ['Consumer', 'Corporate', 'Home Office']
ship_modes   = ['Standard Class', 'Second Class', 'First Class', 'Same Day']
states_by_region = {
    'West':    ['California', 'Washington', 'Oregon', 'Nevada', 'Arizona', 'Colorado'],
    'East':    ['New York', 'Pennsylvania', 'Ohio', 'Virginia', 'Florida', 'New Jersey'],
    'Central': ['Texas', 'Illinois', 'Michigan', 'Indiana', 'Wisconsin', 'Minnesota'],
    'South':   ['Georgia', 'North Carolina', 'Tennessee', 'Alabama', 'Louisiana', 'Kentucky'],
}

# Base price ranges per category
price_range = {
    'Technology': (50, 2500), 'Furniture': (30, 1500), 'Office Supplies': (5, 200)
}
discount_options = [0, 0, 0, 0.1, 0.1, 0.2, 0.2, 0.3, 0.4, 0.5]

rows = []
start = datetime(2021, 1, 1)
end   = datetime(2024, 12, 31)

for i in range(n):
    region   = random.choice(regions)
    state    = random.choice(states_by_region[region])
    category = random.choice(categories)
    sub_cat  = random.choice(sub_cats[category])
    segment  = random.choice(segments)
    ship     = random.choice(ship_modes)

    order_date = start + timedelta(days=random.randint(0, (end - start).days))
    ship_days  = {'Same Day': 0, 'First Class': 1, 'Second Class': 3, 'Standard Class': 5}
    ship_date  = order_date + timedelta(days=ship_days[ship] + random.randint(0, 2))

    lo, hi   = price_range[category]
    price    = round(random.uniform(lo, hi), 2)
    qty      = random.randint(1, 10)
    discount = random.choice(discount_options)
    sales    = round(price * qty * (1 - discount), 2)

    # profit margin varies by category & discount
    margin_base = {'Technology': 0.18, 'Furniture': 0.10, 'Office Supplies': 0.22}
    profit = round(sales * (margin_base[category] - discount * 0.5) + random.uniform(-5, 5), 2)

    rows.append({
        'Order ID':       f'CA-{order_date.year}-{100000 + i}',
        'Order Date':     order_date.strftime('%Y-%m-%d'),
        'Ship Date':      ship_date.strftime('%Y-%m-%d'),
        'Ship Mode':      ship,
        'Customer ID':    f'CUS-{random.randint(10000, 99999)}',
        'Segment':        segment,
        'Country':        'United States',
        'State':          state,
        'Region':         region,
        'Category':       category,
        'Sub-Category':   sub_cat,
        'Sales':          sales,
        'Quantity':       qty,
        'Discount':       discount,
        'Profit':         profit,
    })

df = pd.DataFrame(rows)
df.to_csv('/home/claude/superstore_project/data/superstore_sales.csv', index=False)
print(f"Dataset created: {len(df)} rows")
print(df.head(3).to_string())
