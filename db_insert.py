"""
COVID-19 India Data Analysis Project
File 3: db_insert.py
Clean data and insert into MySQL database
"""

import pandas as pd
import numpy as np
import mysql.connector

# ── MySQL Connection ──────────────────────────────
conn = mysql.connector.connect(
    host     = 'localhost',
    user     = 'root',
    password = 'Ayush@1234',
    database = 'covid_db'
)
cursor = conn.cursor()
print("✅ MySQL connected!")

# ── Load CSV ──────────────────────────────────────
df = pd.read_csv('data/covid_india.csv')
print(f"📂 Loaded dataset: {df.shape}")

# ── Data Cleaning ─────────────────────────────────
df.drop_duplicates(inplace=True)
df.fillna(0, inplace=True)
df['Date'] = pd.to_datetime(df['Date'])

# ── Feature Engineering ───────────────────────────
df['Recovery_Rate']        = ((df['Recovered'] / df['Confirmed'].replace(0, np.nan)) * 100).round(2).fillna(0)
df['Death_Rate']           = ((df['Deaths']    / df['Confirmed'].replace(0, np.nan)) * 100).round(2).fillna(0)
df['Vaccination_Coverage'] = ((df['Vaccination_Dose1'] / df['Population'].replace(0, np.nan)) * 100).round(2).fillna(0)

print("✅ Data cleaned & features engineered!")
print(df[['State','Recovery_Rate','Death_Rate','Vaccination_Coverage']].describe())

# ── Insert into MySQL ─────────────────────────────
insert_query = """
    INSERT INTO covid_data
        (Date, State, Confirmed, Recovered, Deaths, Active,
         Tests_Conducted, Vaccination_Dose1, Vaccination_Dose2,
         Population, Recovery_Rate, Death_Rate, Vaccination_Coverage)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

cursor.execute("DELETE FROM covid_data")   # clear before re-insert

for _, row in df.iterrows():
    cursor.execute(insert_query, (
        row['Date'].date(),
        row['State'],
        int(row['Confirmed']),
        int(row['Recovered']),
        int(row['Deaths']),
        int(row['Active']),
        int(row['Tests_Conducted']),
        int(row['Vaccination_Dose1']),
        int(row['Vaccination_Dose2']),
        int(row['Population']),
        float(row['Recovery_Rate']),
        float(row['Death_Rate']),
        float(row['Vaccination_Coverage'])
    ))

conn.commit()
cursor.close()
conn.close()
print(f"✅ {len(df)} rows inserted into MySQL successfully!")
