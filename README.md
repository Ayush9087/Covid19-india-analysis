# 🦠 COVID-19 India Data Analysis

Hey! I'm **Ayush Panchal**, a CS student from **Mahakal Institute of Technology, Ujjain**.  
I built this project to practice my data analysis skills using a real-world dataset.

The idea was simple — take COVID-19 data from 10 major Indian states (2021–2022),  
clean it up, find patterns, store it in MySQL, and visualize everything in a dashboard.

---

## 🤔 Why I Built This

I wanted to work on something meaningful where I could apply Python, Pandas, and MySQL  
together — not just theory. COVID data felt like a great choice because everyone  
has lived through it and can relate to the numbers.

---

## 🛠️ What I Used

| Tool | Purpose |
|------|---------|
| Python 3.13 | Core language |
| Pandas & NumPy | Data cleaning, feature engineering |
| Matplotlib & Seaborn | Charts and visualizations |
| MySQL 9.7 | Storing and querying data |
| HTML5 / CSS3 | Final dashboard |
| VS Code | Development environment |

---

## 📁 Project Files

```
COVID 19 PROJECT/
├── generate_data.py       # Creates the dataset (CSV)
├── db_insert.py           # Cleans data & loads into MySQL
├── db_queries.py          # 5 SQL queries for analysis
├── generate_charts.py     # Generates 6 charts (saved as PNG)
├── dashboard.html         # Final visual dashboard
├── data/
│   └── covid_india.csv    # Generated dataset
└── charts/                # All 6 chart images
```

---

## 📊 What I Found (Key Insights)

- **2nd Wave was brutal** — April–May 2021 saw 5–10x spike in cases across all states
- **Maharashtra & Delhi** were consistently the most affected states
- **Testing matters** — strong correlation (r ≈ 0.87) between tests and confirmed cases
- **Recovery stayed high** — national average was 93.5% throughout the study period
- **Death rate dropped** from ~1.8% in mid-2021 to ~0.7% by late 2022 as vaccination increased

---

## 📸 Dashboard Preview

> Open `dashboard.html` in browser after running all scripts

![Dashboard Preview](charts/chart1_monthly_trend.png)

---

## 📬 Contact

**Ayush Panchal**  
Mahakal Institute of Technology, Ujjain  
Dewas, Madhya Pradesh  

---

*This project uses synthetic but statistically realistic data, built for learning and portfolio purposes.*