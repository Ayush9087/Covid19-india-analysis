"""
COVID-19 India Data Analysis Project
File 5: generate_charts.py
Generate 6 professional visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

os.makedirs('charts', exist_ok=True)

df = pd.read_csv('data/covid_india.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Recovery_Rate'] = (df['Recovered'] / df['Confirmed'].replace(0, np.nan) * 100).fillna(0)
df['Death_Rate']    = (df['Deaths']    / df['Confirmed'].replace(0, np.nan) * 100).fillna(0)

# Palette
PALETTE = ['#e63946','#457b9d','#2a9d8f','#e9c46a','#f4a261',
           '#264653','#a8dadc','#1d3557','#06d6a0','#ffb703']
sns.set_theme(style='darkgrid', font_scale=1.1)

top5 = df.groupby('State')['Confirmed'].sum().nlargest(5).index.tolist()

# ─── Chart 1: Monthly Confirmed Cases — Top 5 States ───────────────────────
fig, ax = plt.subplots(figsize=(13, 6))
for i, state in enumerate(top5):
    s = df[df['State'] == state].sort_values('Date')
    ax.plot(s['Date'], s['Confirmed'], marker='o', markersize=4,
            linewidth=2, label=state, color=PALETTE[i])

ax.set_title('Monthly COVID-19 Confirmed Cases — Top 5 States', fontsize=15, fontweight='bold', pad=14)
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Confirmed Cases', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
ax.legend(fontsize=10)
fig.tight_layout()
fig.savefig('charts/chart1_monthly_trend.png', dpi=150)
plt.close()
print("✅ Chart 1 saved")

# ─── Chart 2: Total Deaths by State (Bar) ──────────────────────────────────
state_deaths = df.groupby('State')['Deaths'].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(state_deaths.index, state_deaths.values, color=PALETTE[:len(state_deaths)], edgecolor='white', linewidth=0.6)
ax.set_title('Total COVID-19 Deaths by State (2021–2022)', fontsize=15, fontweight='bold', pad=14)
ax.set_xlabel('State', fontsize=12)
ax.set_ylabel('Total Deaths', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
plt.xticks(rotation=30, ha='right')
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
            f'{int(bar.get_height()):,}', ha='center', va='bottom', fontsize=8)
fig.tight_layout()
fig.savefig('charts/chart2_deaths_by_state.png', dpi=150)
plt.close()
print("✅ Chart 2 saved")

# ─── Chart 3: Heatmap — State vs Month Confirmed ───────────────────────────
df['Month'] = df['Date'].dt.strftime('%Y-%m')
pivot = df.pivot_table(values='Confirmed', index='State', columns='Month', aggfunc='sum')
fig, ax = plt.subplots(figsize=(18, 7))
sns.heatmap(pivot, cmap='Reds', linewidths=0.3, linecolor='#222',
            fmt='.0f', annot=False, ax=ax, cbar_kws={'label': 'Confirmed Cases'})
ax.set_title('Heatmap: Confirmed Cases — State × Month', fontsize=15, fontweight='bold', pad=14)
ax.set_xlabel('Month', fontsize=11)
ax.set_ylabel('State', fontsize=11)
plt.xticks(rotation=45, ha='right', fontsize=8)
fig.tight_layout()
fig.savefig('charts/chart3_heatmap.png', dpi=150)
plt.close()
print("✅ Chart 3 saved")

# ─── Chart 4: Scatter — Tests vs Confirmed ─────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
for i, state in enumerate(df['State'].unique()):
    s = df[df['State'] == state]
    ax.scatter(s['Tests_Conducted'], s['Confirmed'], alpha=0.6,
               label=state, color=PALETTE[i % len(PALETTE)], s=40)
ax.set_title('Tests Conducted vs Confirmed Cases (Scatter)', fontsize=15, fontweight='bold', pad=14)
ax.set_xlabel('Tests Conducted', fontsize=12)
ax.set_ylabel('Confirmed Cases', fontsize=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x/1e6)}M'))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
ax.legend(fontsize=8, ncol=2, loc='upper left')
fig.tight_layout()
fig.savefig('charts/chart4_scatter_tests_confirmed.png', dpi=150)
plt.close()
print("✅ Chart 4 saved")

# ─── Chart 5: Pie — Recovery vs Death vs Active ────────────────────────────
total_recovered = df['Recovered'].sum()
total_deaths    = df['Deaths'].sum()
total_active    = df['Active'].sum()
fig, ax = plt.subplots(figsize=(8, 8))
sizes  = [total_recovered, total_deaths, total_active]
labels = [f'Recovered\n{total_recovered/1e6:.1f}M',
          f'Deaths\n{total_deaths/1e3:.0f}K',
          f'Active\n{total_active/1e3:.0f}K']
colors  = ['#2a9d8f', '#e63946', '#e9c46a']
explode = (0.03, 0.07, 0.03)
ax.pie(sizes, labels=labels, colors=colors, explode=explode,
       autopct='%1.1f%%', startangle=140,
       textprops={'fontsize': 12}, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
ax.set_title('Overall Case Distribution\n(Recovered / Deaths / Active)', fontsize=14, fontweight='bold')
fig.tight_layout()
fig.savefig('charts/chart5_pie_distribution.png', dpi=150)
plt.close()
print("✅ Chart 5 saved")

# ─── Chart 6: Vaccination Progress Over Time ───────────────────────────────
vax = df.groupby('Date')[['Vaccination_Dose1','Vaccination_Dose2']].sum().reset_index()
fig, ax = plt.subplots(figsize=(12, 6))
ax.fill_between(vax['Date'], vax['Vaccination_Dose1']/1e6, alpha=0.4, color='#457b9d', label='Dose 1')
ax.fill_between(vax['Date'], vax['Vaccination_Dose2']/1e6, alpha=0.6, color='#2a9d8f', label='Dose 2')
ax.plot(vax['Date'], vax['Vaccination_Dose1']/1e6, color='#457b9d', linewidth=2)
ax.plot(vax['Date'], vax['Vaccination_Dose2']/1e6, color='#2a9d8f', linewidth=2)
ax.set_title('Vaccination Progress Over Time (All States Combined)', fontsize=15, fontweight='bold', pad=14)
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Vaccinations (Millions)', fontsize=12)
ax.legend(fontsize=11)
fig.tight_layout()
fig.savefig('charts/chart6_vaccination_progress.png', dpi=150)
plt.close()
print("✅ Chart 6 saved")

print("\n🎉 All 6 charts saved in /charts folder!")
