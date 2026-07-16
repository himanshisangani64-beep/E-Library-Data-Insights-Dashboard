#  E-Library Data Insights Dashboard

A menu-driven Python project that analyzes e-library transaction data using **NumPy**, **Pandas**, **Matplotlib**, and **Seaborn**. The dashboard provides data preprocessing, statistical analysis, filtering, visualizations, and summary reports.

---

##  Project Description

The E-Library Data Insights Dashboard helps analyze book borrowing activities in a digital library. It allows  to load a CSV dataset, clean the data, calculate statistics, filter records, generate visualizations, and create a summary report.
---

##  Features

###  Data Loading
- Load library transaction data from a CSV file
- Validate file format

###  Data Preprocessing
- Handle missing values
- Remove duplicate records
- Convert data types
- Convert date columns
- Convert categorical columns

###  Statistics
- Average borrowing duration
- Standard deviation
- Most borrowed book
- Busiest borrowing day

###  Data Filtering
- Book Genre by User
- Total Borrowings per Book
- Average Borrowing Duration per Book
- Late Returns
- Frequent Borrowers by Month

###  Visualizations
- Bar Chart (Top 5 Most Borrowed Books)
- Line Chart (Borrowing Trends)
- Pie Chart (Genre Distribution)
- Heatmap (Borrowing Activity by Day and Hour)

###  Report Generation
- Total Records
- Total Columns
- Most Popular Book
- Most Popular Genre
- Highest Borrowing Duration
- Peak Borrowing Activity
- Late Return Summary

---

##  Installation

Clone the repository

```bash
git clone https://github.com/your-username/E-Library-Data-Insights.git
```

Move into the project folder

```bash
cd E-Library-Data-Insights
```

Install required libraries

```bash
pip install pandas numpy matplotlib seaborn
```

---

##  How to Run

Run the Python file

```bash
python LibraryDashboard.py
```

Select

```
1. Load Data
```

Enter your CSV file path

```
Library_Data.csv
```

Then choose options from the menu.

---

##  Output

The project generates

- Statistical Analysis
- Data Filtering Results
- Bar Chart
- Line Chart
- Pie Chart
- Heatmap
- Summary Report
