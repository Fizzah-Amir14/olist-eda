# 🛒 Olist Brazilian E-Commerce — Exploratory Data Analysis

Exploratory data analysis on 100,000+ real orders from **Olist**, a Brazilian e-commerce platform — investigating delivery performance, revenue distribution, payment behavior, and seller performance across 8 linked datasets.

---

## 📌 Overview

This project analyzes 8 relational datasets from Olist's public order data to answer 5 concrete business questions about what drives customer satisfaction and revenue on the platform. The analysis is done end-to-end in Python, from raw CSV ingestion through cleaning, merging, and visualization.

## 🛠️ Tools & Libraries

| Category | Tools |
|---|---|
| Language | Python |
| Data Manipulation | Pandas |
| Visualization | Matplotlib |

## 📂 Dataset

- **Source:** Kaggle — Brazilian E-Commerce Public Dataset (Olist)
- **Size:** 100,000+ orders across 8 CSV files
- **Coverage:** Orders, customers, products, sellers, payments, and reviews

## ❓ Business Questions Answered

| # | Question |
|---|---|
| Q1 | Does late delivery hurt review scores? |
| Q2 | Which states generate the most revenue & have the longest delivery times? |
| Q3 | Which product categories earn the most & get the worst reviews? |
| Q4 | Which payment methods are most popular? |
| Q5 | Who are the top 10 sellers by revenue, and how are they rated? |

## 🔍 Key Findings

- **Late deliveries score significantly lower** in reviews (~2.5) compared to on-time orders (~4.2)
- **São Paulo (SP) dominates revenue** across all states
- **Credit card is the dominant payment method**, used in ~74% of orders
- **Top revenue categories don't always have the best review scores** — revenue and satisfaction aren't directly correlated

## 📁 Repository Structure

```
├── data/                # Raw Olist CSVs (download from Kaggle; not committed)
├── charts/              # Generated visualizations
├── olist_eda.py         # Main analysis script
└── README.md
```

## 🚀 How to Run

1. Clone the repo and install the libraries: `pip install pandas matplotlib`
2. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle and unzip the 9 CSV files into `data/`
3. Run `python olist_eda.py` to reproduce the cleaning, merging, and visualization steps

---

*Part of independent data analytics practice — see [my portfolio](https://fizzah-amir14.github.io/Portfolio/) for more.*
