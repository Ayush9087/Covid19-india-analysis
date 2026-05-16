"""
COVID-19 India Data Analysis Project
File 4: db_queries.py
Run 5 analytical SQL queries and display results
"""

import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host     = 'localhost',
    user     = 'root',
    password = 'Ayush@1234',
    database = 'covid_db'
)
print("✅ MySQL connected!\n")

queries = {

    "🏆 Top 5 States by Total Confirmed Cases": """
        SELECT State,
               SUM(Confirmed) AS Total_Confirmed,
               SUM(Deaths)    AS Total_Deaths,
               SUM(Recovered) AS Total_Recovered
        FROM   covid_data
        GROUP  BY State
        ORDER  BY Total_Confirmed DESC
        LIMIT  5;
    """,

    "📅 Month with Highest Deaths Nationwide": """
        SELECT DATE_FORMAT(Date,'%Y-%m') AS Month,
               SUM(Deaths) AS Total_Deaths
        FROM   covid_data
        GROUP  BY Month
        ORDER  BY Total_Deaths DESC
        LIMIT  5;
    """,

    "💚 States with Recovery Rate > 95%": """
        SELECT State,
               ROUND(AVG(Recovery_Rate),2) AS Avg_Recovery_Rate
        FROM   covid_data
        GROUP  BY State
        HAVING Avg_Recovery_Rate > 95
        ORDER  BY Avg_Recovery_Rate DESC;
    """,

    "💉 Vaccination Coverage by State (Latest)": """
        SELECT State,
               ROUND(MAX(Vaccination_Coverage),2) AS Max_Vax_Coverage_Pct
        FROM   covid_data
        GROUP  BY State
        ORDER  BY Max_Vax_Coverage_Pct DESC;
    """,

    "🔬 Testing Rate vs Confirmation Rate": """
        SELECT State,
               ROUND(AVG(Tests_Conducted),0)               AS Avg_Tests,
               ROUND(AVG(Confirmed),0)                     AS Avg_Confirmed,
               ROUND(AVG(Confirmed)/AVG(Tests_Conducted)*100, 2) AS Positivity_Rate_Pct
        FROM   covid_data
        GROUP  BY State
        ORDER  BY Positivity_Rate_Pct DESC;
    """
}

for title, query in queries.items():
    print(f"\n{'='*55}")
    print(f"  {title}")
    print(f"{'='*55}")
    df = pd.read_sql(query, conn)
    print(df.to_string(index=False))

conn.close()
print("\n✅ All queries executed successfully!")
