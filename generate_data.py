"""
COVID-19 India Data Analysis Project
File 1: generate_data.py
Generate realistic synthetic COVID-19 dataset for India
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime

# Create data directory
os.makedirs('data', exist_ok=True)

np.random.seed(42)

states = [
    'Maharashtra', 'Delhi', 'Karnataka', 'Kerala', 'Tamil Nadu',
    'Uttar Pradesh', 'West Bengal', 'Rajasthan', 'Gujarat', 'Madhya Pradesh'
]

months = pd.date_range(start='2021-01-01', end='2022-12-01', freq='MS')

data = []

for state in states:
    population_base = np.random.randint(30000000, 100000000)
    cumulative_dose1 = 0
    cumulative_dose2 = 0

    for date in months:
        # Wave simulation
        is_wave2 = (date.year == 2021 and date.month in [4, 5, 6])
        is_wave3 = (date.year == 2022 and date.month in [1, 2])

        if is_wave2:
            multiplier = np.random.uniform(5.0, 10.0)
        elif is_wave3:
            multiplier = np.random.uniform(2.0, 4.0)
        else:
            multiplier = np.random.uniform(0.1, 1.0)

        tests       = int(np.random.randint(200000, 1000000) * multiplier)
        pos_rate    = np.random.uniform(0.10, 0.30) if is_wave2 else np.random.uniform(0.03, 0.12)
        confirmed   = int(tests * pos_rate)
        death_rate  = np.random.uniform(0.010, 0.020) if is_wave2 else np.random.uniform(0.005, 0.012)
        deaths      = int(confirmed * death_rate)
        recovered   = int(confirmed * np.random.uniform(0.92, 0.98)) - deaths
        recovered   = max(recovered, 0)
        active      = confirmed - recovered - deaths

        # Vaccination ramps up over time
        vax_progress = (date.year - 2021) * 12 + date.month
        dose1_new    = int(population_base * np.random.uniform(0.01, 0.04) * (vax_progress / 24))
        dose2_new    = int(dose1_new * np.random.uniform(0.5, 0.8))
        cumulative_dose1 = min(cumulative_dose1 + dose1_new, population_base)
        cumulative_dose2 = min(cumulative_dose2 + dose2_new, cumulative_dose1)

        data.append({
            'Date':               date.strftime('%Y-%m-%d'),
            'State':              state,
            'Confirmed':          confirmed,
            'Recovered':          recovered,
            'Deaths':             deaths,
            'Active':             max(active, 0),
            'Tests_Conducted':    tests,
            'Vaccination_Dose1':  cumulative_dose1,
            'Vaccination_Dose2':  cumulative_dose2,
            'Population':         population_base
        })

df = pd.DataFrame(data)
df.to_csv('data/covid_india.csv', index=False)
print(f"✅ Dataset created! Shape: {df.shape}")
print(df.head())
