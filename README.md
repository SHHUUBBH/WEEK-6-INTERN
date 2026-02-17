# Week 6 – Data Visualization Mastery with Seaborn
## Interactive Sales Dashboard


## Project Overview
This project is part of **Week 6** of the internship program and focuses on **advanced data visualization techniques** using **Seaborn, Matplotlib, and Plotly**.

The objective of this project is to transform sales data into a **professional dashboard** that clearly communicates patterns, distributions, correlations, and trends through well-designed visualizations.

Special emphasis is placed on:
- Clear visual storytelling
- Proper chart selection
- Readable and well-structured code
- Meaningful interpretation of each visualization

---

## Project Objectives
- Use Seaborn for statistical data visualization
- Create advanced chart types such as box plots, violin plots, and heatmaps
- Combine multiple charts into a cohesive dashboard layout
- Build interactive visualizations using Plotly
- Explain what each visualization shows and why it is useful
- Present insights in a clear and professional manner

---

## Tech Stack
- **Programming Language:** Python 3
- **Environment:** Jupyter Notebook & Python Script
- **Libraries Used:**
  - Pandas
  - NumPy
  - Matplotlib
  - Seaborn
  - Plotly

---

## Project Structure
```
Week6_Seaborn_Dashboard/
│
├── dashboard.ipynb
├── dashboard.py
├── requirements.txt
│
├── visualizations/
│ ├── boxplot.png
│ ├── violinplot.png
│ ├── heatmap.png
│ └── dashboard_overview.png
│
└── dashboard_demo.gif
```

## Dataset Description
The project uses a sales dataset containing transactional information such as:
- Date of sale
- Product category
- Sales region
- Quantity
- Price
- Total sales value

This dataset enables both statistical and time-based analysis.

---

## Dashboard Visualizations & Explanations

### 1. Box Plot – Sales Distribution by Region
**Purpose:**  
Box plots are used to compare the distribution of sales values across regions.

**What it shows:**  
- Median sales per region  
- Variability and spread of sales  
- Presence of outliers  

**Insight:**  
Regions with higher medians and wider spreads indicate stronger but less consistent sales performance.

---

### 2. Violin Plot – Sales Distribution by Product
**Purpose:**  
Violin plots combine summary statistics with data density.

**What it shows:**  
- Distribution shape of sales values per product  
- Areas of high and low concentration  

**Insight:**  
Some products show tightly clustered sales, while others have more variable demand.

---

### 3. Correlation Heatmap
**Purpose:**  
Heatmaps help identify relationships between numerical variables.

**What it shows:**  
- Correlation between Quantity, Price, and Total Sales  

**Insight:**  
Total sales are strongly influenced by quantity sold, while price has a moderate impact.

---

### 4. Multi-Plot Dashboard (2×2 Layout)
**Purpose:**  
Combining multiple plots provides a quick, high-level overview.

**What it shows:**  
- Regional sales distribution  
- Product sales variability  
- Order value distribution  
- Overall regional performance  

**Insight:**  
This dashboard enables fast comparison across multiple dimensions without switching views.

---

### 5. Interactive Line Chart – Sales Trend Over Time
**Purpose:**  
Interactive charts allow deeper exploration of trends.

**What it shows:**  
- Sales trends over time  
- Region-wise comparison with hover interaction  

**Insight:**  
Seasonal patterns and regional differences become easier to identify through interaction.

---

## dashboard.py – Purpose
The `dashboard.py` file contains a **standalone, production-style dashboard script**.

**Why it exists:**
- Separates final dashboard logic from exploratory notebook analysis
- Demonstrates reusable and clean code structure
- Allows the dashboard to be run without Jupyter Notebook

Run using:
```bash
python dashboard.py
```