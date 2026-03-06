# Customer Demand Analyzer

This project analyzes customer demand by plotting the number of orders from different customer types. It provides a visual representation of which customer segments contribute most to the orders.

## Files
- **customer_orders.csv** – Dataset with customer types and their corresponding orders.
- **customer_demand_analyzer.py** – Python script that:
  - Reads the customer orders data using pandas.
  - Uses matplotlib to create a bar chart showing orders by customer type.
  - Displays the chart.

## How to Run
1. Ensure Python is installed with the `pandas` and `matplotlib` libraries.
2. Keep `customer_orders.csv` and `customer_demand_analyzer.py` in the same directory.
3. Run the script:
   ```bash
   python customer_demand_analyzer.py
   ```
4. A bar chart will appear, illustrating the distribution of orders across different customer types.

This simple visualization helps business owners or pharmacy managers understand which customer segments are most significant in terms of orders.
