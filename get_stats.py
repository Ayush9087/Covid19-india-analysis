"""
get_stats.py — Actual numbers nikaalega CSV se
Dashboard mein update karne ke liye
"""
import pandas as pd
import numpy as np

df = pd.read_csv('data/covid_india.csv')
df['Recovery_Rate'] = (df['Recovered'] / df['Confirmed'].replace(0, np.nan) * 100).fillna(0)

total_confirmed  = df['Confirmed'].sum()
total_recovered  = df['Recovered'].sum()
total_deaths     = df['Deaths'].sum()
total_tests      = df['Tests_Conducted'].sum()
total_dose1      = df['Vaccination_Dose1'].max() * 10  # all states combined approx
recovery_rate    = (total_recovered / total_confirmed * 100).round(1)
death_rate       = (total_deaths / total_confirmed * 100).round(2)

print("="*45)
print("  ACTUAL STATS — Copy these to dashboard!")
print("="*45)
print(f"Total Confirmed  : {total_confirmed:,}  → {total_confirmed/1e6:.1f}M")
print(f"Total Recovered  : {total_recovered:,}  → {total_recovered/1e6:.1f}M")
print(f"Total Deaths     : {total_deaths:,}  → {total_deaths/1e3:.0f}K")
print(f"Tests Conducted  : {total_tests:,}  → {total_tests/1e6:.0f}M")
print(f"Recovery Rate    : {recovery_rate}%")
print(f"Death Rate       : {death_rate}%")
print("="*45)
