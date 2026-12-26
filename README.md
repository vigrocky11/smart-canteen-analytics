# Smart Canteen Analytics

A Power BI dashboard and demand forecast that help a canteen
track sales, reduce food waste and plan how much to prepare.

## Tools
Power BI, DAX, Python, Pandas, Scikit-learn

## Features
- Six pages: Overview, Sales, Food Waste, Inventory, Insights, Forecast
- DAX measures such as Food Waste %, Profit Margin % and Sales Growth %
- What-if analysis for food preparation quantity
- Random Forest forecast of next-day demand for each food item

## Key figures (January to March 2026)
| Metric | Value |
|---|---|
| Revenue | ₹22,82,821 |
| Food prepared | 89,950 |
| Food sold | 79,481 |
| Food waste | 11.64% |
| Waste cost | ₹1,20,946.60 |

## Forecast result
Mean absolute error of 3.9 portions per item per day, compared
with 13.4 for a 7-day average (tested on the last 14 days).

Demand is estimated from quantity sold, so sold-out days may
understate it.

## Screenshots
![Overview](1_overview.png)
![Sales](2_sales.png)
![Food Waste](3_food_waste.png)
![Inventory](4_inventory.png)
![Insights](5_insights.png)
![Forecast](6_forecast.png)

## How to run
1. Open `powerbi_project1.pbix` in Power BI Desktop.
2. For the forecast, put the dataset in the same folder and run:
   `pip install pandas scikit-learn matplotlib openpyxl`
   `python demand_forecast.py`
