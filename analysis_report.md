# 📊 Sales Data Analysis Report

**Period:** 2024-01-01 to 2024-04-09 | **Dataset:** `sales_data.csv` (100 clean rows)

## 1. Data Summary & Cleaning
- **Dimensions:** 100 rows x 7 columns
- **Missing Values:** 0 found (0 Qty, 0 Total_Sales, 0 Region handled)
- **Duplicates & Mismatches:** 0 duplicates removed, 0 calculation mismatches

## 2. Key Metrics
| Metric | Value |
| :--- | ---: |
| **Total Revenue** | **₹12,365,048.00** |
| **Average Order Value** | ₹123,650.48 |
| **Highest Single Order** | ₹373,932.00 (`CUST016` — Phone) |
| **Lowest Single Order** | ₹6,540.00 (`CUST054` — Tablet) |
| **Total Units Sold** | 478 |
| **Best-Selling Product (Revenue)** | Laptop (₹3,889,210.00) |
| **Best-Selling Product (Units)** | Laptop (136 units) |

## 3. Product Breakdown
| Product | Orders | Units Sold | Total Revenue | Share |
| :--- | :---: | :---: | ---: | :---: |
| Laptop | 24 | 136 | ₹3,889,210.00 | 31.5% |
| Tablet | 26 | 127 | ₹2,884,340.00 | 23.3% |
| Phone | 20 | 101 | ₹2,859,394.00 | 23.1% |
| Headphones | 15 | 48 | ₹1,384,033.00 | 11.2% |
| Monitor | 15 | 66 | ₹1,348,071.00 | 10.9% |

## 4. Regional & Monthly Breakdown
| Region | Orders | Units Sold | Total Revenue | Share |
| :--- | :---: | :---: | ---: | :---: |
| North | 28 | 147 | ₹3,983,635.00 | 32.2% |
| South | 27 | 143 | ₹3,737,852.00 | 30.2% |
| East | 19 | 94 | ₹2,519,639.00 | 20.4% |
| West | 26 | 94 | ₹2,123,922.00 | 17.2% |

| Month | Orders | Units Sold | Total Revenue |
| :--- | :---: | :---: | ---: |
| 2024-01 | 31 | 147 | ₹4,120,524.00 |
| 2024-02 | 29 | 112 | ₹2,656,050.00 |
| 2024-03 | 31 | 175 | ₹4,485,006.00 |
| 2024-04 | 9 | 44 | ₹1,103,468.00 |

## 5. Key Insights
- **Top Product:** **Laptop** led in both revenue (**₹3,889,210.00**) and volume (**136 units**).
- **Top Region:** **North** led with **₹3,983,635.00**, while **West** trailed at **₹2,123,922.00**.
- **Peak Month:** **2024-03** recorded the highest monthly sales (**₹4,485,006.00** across 31 orders).
- **Order Spread:** Orders ranged from **₹6,540.00** to **₹373,932.00** (mean **₹123,650.48**).
