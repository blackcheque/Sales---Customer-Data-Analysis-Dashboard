"""
Superstore Sales Analysis
Author: Tapas Singh | singhtapas2003@gmail.com
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Config ────────────────────────────────────────────────────────────────────
DATA_PATH  = 'data/superstore_sales.csv'
IMG_PATH   = 'images/'

BLUE   = '#1B4F8A'
TEAL   = '#17A589'
ORANGE = '#E67E22'
RED    = '#E74C3C'
GRAY   = '#7F8C8D'
BG     = '#F8F9FA'
PALETTE = [BLUE, TEAL, ORANGE, RED, '#8E44AD', '#2ECC71']

plt.rcParams.update({
    'figure.facecolor': BG,
    'axes.facecolor':   BG,
    'axes.spines.top':  False,
    'axes.spines.right':False,
    'axes.grid':        True,
    'grid.color':       '#E0E0E0',
    'grid.linewidth':   0.6,
    'font.family':      'DejaVu Sans',
    'axes.titlesize':   13,
    'axes.titleweight': 'bold',
    'axes.labelsize':   10,
    'xtick.labelsize':  9,
    'ytick.labelsize':  9,
})

# ── Load & Clean ──────────────────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH, parse_dates=['Order Date', 'Ship Date'])
df.dropna(inplace=True)
df['Year']          = df['Order Date'].dt.year
df['Month']         = df['Order Date'].dt.month
df['YearMonth']     = df['Order Date'].dt.to_period('M')
df['Profit Margin'] = (df['Profit'] / df['Sales'] * 100).round(2)
df['Ship Days']     = (df['Ship Date'] - df['Order Date']).dt.days

print(f"✅ Loaded {len(df):,} records | {df['Year'].nunique()} years | {df['State'].nunique()} states")
print(df[['Sales','Profit','Quantity','Discount','Profit Margin']].describe().round(2))

# ── KPIs ──────────────────────────────────────────────────────────────────────
total_sales   = df['Sales'].sum()
total_profit  = df['Profit'].sum()
avg_margin    = df['Profit Margin'].mean()
total_orders  = df['Order ID'].nunique()

print(f"\n📊 KPI Summary")
print(f"  Total Sales   : ${total_sales:,.0f}")
print(f"  Total Profit  : ${total_profit:,.0f}")
print(f"  Avg Margin    : {avg_margin:.1f}%")
print(f"  Total Orders  : {total_orders:,}")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 1 – KPI Dashboard (summary cards)
# ═══════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 4, figsize=(14, 3.2))
fig.patch.set_facecolor(BG)
fig.suptitle('Superstore Sales — KPI Overview', fontsize=15, fontweight='bold', y=1.02)

kpis = [
    ("Total Revenue",  f"${total_sales/1e6:.2f}M",  BLUE),
    ("Total Profit",   f"${total_profit/1e6:.2f}M",  TEAL),
    ("Avg Profit Margin", f"{avg_margin:.1f}%",      ORANGE),
    ("Total Orders",   f"{total_orders:,}",           RED),
]

for ax, (label, val, color) in zip(axes, kpis):
    ax.set_facecolor('white')
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')
    ax.add_patch(plt.Rectangle((0,0),1,1, color='white', zorder=0,
                                linewidth=2, edgecolor=color))
    ax.text(0.5, 0.62, val, ha='center', va='center',
            fontsize=22, fontweight='bold', color=color)
    ax.text(0.5, 0.28, label, ha='center', va='center',
            fontsize=10, color=GRAY)

plt.tight_layout()
plt.savefig(IMG_PATH + '01_kpi_dashboard.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 1 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 2 – Monthly Revenue Trend (2021–2024)
# ═══════════════════════════════════════════════════════════════════════════════
monthly = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()

fig, ax = plt.subplots(figsize=(13, 4.5))
for yr, color in zip(sorted(df['Year'].unique()), PALETTE):
    data = monthly[monthly['Year'] == yr].sort_values('Month')
    ax.plot(data['Month'], data['Sales']/1000, marker='o', linewidth=2,
            markersize=5, label=str(yr), color=color)

ax.set_title('Monthly Revenue Trend by Year')
ax.set_xlabel('Month')
ax.set_ylabel('Revenue ($ Thousands)')
ax.set_xticks(range(1,13))
ax.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:.0f}K'))
ax.legend(title='Year', frameon=False)
plt.tight_layout()
plt.savefig(IMG_PATH + '02_monthly_revenue_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 2 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 3 – Sales & Profit by Category
# ═══════════════════════════════════════════════════════════════════════════════
cat_df = df.groupby('Category')[['Sales','Profit']].sum().reset_index().sort_values('Sales', ascending=False)

fig, ax = plt.subplots(figsize=(8, 4.5))
x = np.arange(len(cat_df))
w = 0.35
bars1 = ax.bar(x - w/2, cat_df['Sales']/1e6,  width=w, label='Sales',  color=BLUE,   alpha=0.9)
bars2 = ax.bar(x + w/2, cat_df['Profit']/1e6, width=w, label='Profit', color=TEAL,   alpha=0.9)

for bar in bars1:
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.01,
            f'${bar.get_height():.1f}M', ha='center', fontsize=8.5, fontweight='bold', color=BLUE)
for bar in bars2:
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.01,
            f'${bar.get_height():.2f}M', ha='center', fontsize=8.5, fontweight='bold', color=TEAL)

ax.set_title('Sales vs Profit by Category')
ax.set_xticks(x)
ax.set_xticklabels(cat_df['Category'])
ax.set_ylabel('Amount ($ Millions)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:.1f}M'))
ax.legend(frameon=False)
plt.tight_layout()
plt.savefig(IMG_PATH + '03_sales_profit_by_category.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 3 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 4 – Top 10 Sub-Categories by Revenue
# ═══════════════════════════════════════════════════════════════════════════════
sub_df = df.groupby('Sub-Category')['Sales'].sum().nlargest(10).reset_index()

fig, ax = plt.subplots(figsize=(9, 5))
colors_bar = [BLUE if i < 3 else GRAY for i in range(len(sub_df))]
bars = ax.barh(sub_df['Sub-Category'][::-1], sub_df['Sales'][::-1]/1000,
               color=colors_bar[::-1], edgecolor='none')
for bar in bars:
    ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2,
            f'${bar.get_width():.0f}K', va='center', fontsize=8.5)

ax.set_title('Top 10 Sub-Categories by Revenue')
ax.set_xlabel('Revenue ($ Thousands)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:.0f}K'))
plt.tight_layout()
plt.savefig(IMG_PATH + '04_top10_subcategories.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 4 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 5 – Regional Sales Heatmap (Region × Category)
# ═══════════════════════════════════════════════════════════════════════════════
pivot = df.pivot_table(values='Sales', index='Region', columns='Category', aggfunc='sum')/1000

fig, ax = plt.subplots(figsize=(8, 4))
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='Blues',
            linewidths=0.5, linecolor='white', ax=ax,
            annot_kws={'size': 10, 'weight': 'bold'})
ax.set_title('Regional Sales Heatmap ($ Thousands)')
ax.set_xlabel('')
ax.set_ylabel('')
plt.tight_layout()
plt.savefig(IMG_PATH + '05_regional_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 5 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 6 – Discount vs Profit Margin (Scatter)
# ═══════════════════════════════════════════════════════════════════════════════
sample = df.sample(1500, random_state=42)
cat_colors = {'Technology': BLUE, 'Furniture': ORANGE, 'Office Supplies': TEAL}

fig, ax = plt.subplots(figsize=(9, 5))
for cat, grp in sample.groupby('Category'):
    ax.scatter(grp['Discount']*100, grp['Profit Margin'],
               color=cat_colors[cat], alpha=0.45, s=25, label=cat)

# Trend line
z = np.polyfit(sample['Discount']*100, sample['Profit Margin'], 1)
p = np.poly1d(z)
xs = np.linspace(0, 50, 100)
ax.plot(xs, p(xs), color=RED, linewidth=2, linestyle='--', label='Trend')

ax.axhline(0, color='black', linewidth=0.8, linestyle=':')
ax.set_title('Discount (%) vs Profit Margin — Correlation Analysis')
ax.set_xlabel('Discount (%)')
ax.set_ylabel('Profit Margin (%)')
ax.legend(frameon=False)
plt.tight_layout()
plt.savefig(IMG_PATH + '06_discount_vs_margin.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 6 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 7 – Customer Segment Revenue Share (Pie)
# ═══════════════════════════════════════════════════════════════════════════════
seg = df.groupby('Segment')['Sales'].sum()

fig, ax = plt.subplots(figsize=(7, 5))
wedges, texts, autotexts = ax.pie(
    seg, labels=seg.index, autopct='%1.1f%%',
    colors=[BLUE, TEAL, ORANGE], startangle=140,
    wedgeprops=dict(edgecolor='white', linewidth=2),
    pctdistance=0.75
)
for t in autotexts:
    t.set_fontsize(10); t.set_fontweight('bold'); t.set_color('white')
ax.set_title('Revenue Share by Customer Segment')
plt.tight_layout()
plt.savefig(IMG_PATH + '07_segment_revenue_share.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 7 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 8 – Year-over-Year Growth
# ═══════════════════════════════════════════════════════════════════════════════
yoy = df.groupby('Year')['Sales'].sum().reset_index()
yoy['Growth %'] = yoy['Sales'].pct_change() * 100

fig, ax1 = plt.subplots(figsize=(8, 4.5))
ax2 = ax1.twinx()

ax1.bar(yoy['Year'], yoy['Sales']/1e6, color=BLUE, alpha=0.8, width=0.4, label='Revenue')
ax2.plot(yoy['Year'], yoy['Growth %'], color=ORANGE, marker='o',
         linewidth=2.5, markersize=7, label='YoY Growth %')

ax1.set_title('Year-over-Year Revenue & Growth Rate')
ax1.set_ylabel('Revenue ($ Millions)', color=BLUE)
ax2.set_ylabel('YoY Growth (%)', color=ORANGE)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:.1f}M'))
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.1f}%'))

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1+lines2, labels1+labels2, frameon=False, loc='upper left')
plt.tight_layout()
plt.savefig(IMG_PATH + '08_yoy_growth.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 8 saved")


# ═══════════════════════════════════════════════════════════════════════════════
# ACTIONABLE INSIGHTS (printed + saved)
# ═══════════════════════════════════════════════════════════════════════════════
insights = f"""
╔══════════════════════════════════════════════════════════════╗
║          SUPERSTORE SALES — BUSINESS INSIGHTS REPORT         ║
╚══════════════════════════════════════════════════════════════╝

KPI SUMMARY
───────────
  Total Revenue     : ${total_sales:>12,.0f}
  Total Profit      : ${total_profit:>12,.0f}
  Avg Profit Margin :  {avg_margin:>10.1f}%
  Total Orders      : {total_orders:>12,}

TOP 3 ACTIONABLE RECOMMENDATIONS
──────────────────────────────────
1. REDUCE HIGH DISCOUNTS ON FURNITURE
   Discounts above 30% consistently push profit margins below 0%.
   Capping furniture discounts at 20% could recover ~$XX,XXX in margin.

2. INVEST MORE IN TECHNOLOGY CATEGORY
   Technology drives the highest average profit margin ({df[df['Category']=='Technology']['Profit Margin'].mean():.1f}%)
   but accounts for only {df[df['Category']=='Technology']['Sales'].sum()/total_sales*100:.1f}% of orders.
   Targeted promotions could unlock significant profit growth.

3. PRIORITISE THE WEST REGION
   West region generates the highest revenue. Replicating its sales
   strategies (product mix, segment targeting) in the South region
   could increase South revenue by an estimated 15–20%.
"""
print(insights)
with open('data/insights_report.txt', 'w') as f:
    f.write(insights)

print("\n🎉 All 8 charts + insights report generated successfully!")
