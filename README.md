# Logistics Data Analysis and Visualization

## 1. Project Overview
This project focuses on Exploratory Data Analysis (EDA) and visualization of logistics data using the Brazilian E-Commerce Public Dataset by Olist.

The purpose of this project is to analyze order patterns, delivery performance, shipping costs, regional distribution, and product category trends.

## 2. Project Objectives
- Analyze order status and delivery performance.
- Calculate average delivery time and delivery delays.
- Examine shipping costs and product prices.
- Identify high-demand product categories.
- Analyze regional and monthly order trends.
- Create visualizations to understand logistics performance.

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 4. Dataset Information

**Dataset Name:** Brazilian E-Commerce Public Dataset by Olist

**Dataset Source:** [Kaggle – Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains information about customers, orders, products, sellers, payments, reviews, and geolocation.

**Note:** The original dataset CSV files have not been uploaded to this repository because of their large file sizes. They can be downloaded from the Kaggle source mentioned above.

After downloading, place the CSV files inside the `dataset` folder before running the Python script.

## 5. Project Structure

```text
Week_02_Logistics_EDA/
│
├── dataset/
│   └── Original CSV files (not uploaded)
│
├── graphs/
│   └── Generated visualization images
│
├── report/
│   └── Analysis output CSV files
│
├── analysis.py
└── README.md
```

## 6. Key Analysis Performed

- Dataset loading and inspection
- Missing value and duplicate analysis
- Order status analysis
- Delivery time and delivery delay analysis
- Shipping cost analysis
- Product category analysis
- State-wise order distribution
- Monthly order trends
- Correlation analysis

## 7. Key Findings

- The average delivery time was approximately 12.56 days.
- Around 91.9% of analyzed delivered orders arrived before the estimated delivery date.
- São Paulo recorded the highest number of orders.
- Bed, bath and table products were among the most frequently ordered categories.
- The analysis generated 10 visualizations to understand logistics performance.

## 8. How to Run the Project

**Step 1:** Download the dataset from the Kaggle source.

**Step 2:** Place all required CSV files inside the `dataset` folder.

**Step 3:** Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

**Step 4:** Run the Python script:

```bash
python analysis.py
```

## 9. Project Deliverables

- Python source code (`analysis.py`)
- 10 data visualization graphs
- 8 CSV analysis output files
- Detailed project report

## 10. Conclusion

This project helped analyze logistics operations through data exploration and visualization. The findings provide useful insights into delivery performance, shipping costs, regional demand, and order trends.

The project was completed as part of the Week 2 internship assignment on Exploratory Data Analysis and Visualization of Logistics Data.
