import pandas as pd
import matplotlib.pyplot as plt

# Load customer orders data
df = pd.read_csv('customer_orders.csv')

# Plot a bar chart of orders by customer type
plt.bar(df['customer_type'], df['orders'])
plt.title('Customer Order Distribution')
plt.xlabel('Customer Type')
plt.ylabel('Orders')
plt.show()
