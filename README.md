# 📊 Superstore Mega Dashboard

This project is a visual analytics dashboard built using Streamlit and Plotly, providing a comprehensive look at sales data from a Superstore.

## 🚀 Features

- KPI metrics for quick business insights
- Dynamic filters by region, category, and date range
- Time-series and categorical visualizations
- Interactive geographic and Sankey charts
- Heatmaps, scatter plots, and forecasting
- Clean, modern layout with wide-screen support

## 🗂️ Project Structure

## 🚀 Getting Started

### 1. Install Requirements

```bash
pip install streamlit pandas plotly seaborn matplotlib

### 2. Prepare the Cleaned Dataset
# Run the data preparation script to generate Superstore_CLEANED.csv

python prepare_superstore_data.py

### 3. Run the Dashboard
streamlit run latest_dashboard.py

Then open http://localhost:8501 (or the port shown) in your browser.

### 🧼 Dataset
Superstore.csv: Original raw data
Superstore_CLEANED.csv: Includes:
    Parsed Order Date & Ship Date
    Derived Order Month
    Computed Profit = Sales - (Quantity × Unit Cost)
    Computed Discount (example logic for demo purposes)

### 📌 Features
Filter by Region, Category, and Date Range
KPI Cards: Total Sales, Orders, Cities
Time Series, Category Bar Charts, US State Map
Sankey Chart: Category → Sub-Category
Heatmap of Segments vs Sub-Categories
Scatter Plot (Sales vs Discount or Profit)
Sales Forecasting (Simple Estimation)
Interactive Data Table and Insight Summary

### ✨ Optional Enhancements
Add logo or branding via assets/logo.png
Customize theme or layout with streamlit.config.toml
Connect to a real-time database or data API

### 👨‍💻 Author
Created by 
GitHub: github.com/nivedt